"""Compare Babblebird website strings, the upstream PR and the deployed homepage."""
from pathlib import Path
from collections import Counter
import csv, json, re, subprocess, urllib.request
from bs4 import BeautifulSoup
from fluent.syntax import FluentParser, FluentSerializer, ast

root = Path(__file__).resolve().parent
repo = Path('/tmp/luft-source')
pr = 'refs/remotes/origin/luft-sv-review-23'
bot = 'refs/remotes/origin/babblebird-pr-22'
main = 'refs/remotes/origin/main'
parser, serializer = FluentParser(), FluentSerializer()

def git(*args):
    return subprocess.run(['git', '-C', str(repo), *args], capture_output=True, text=True)

def catalog(ref, path):
    result = git('show', f'{ref}:{path}')
    if result.returncode:
        return {}
    entries = {}
    for item in parser.parse(result.stdout).body:
        if isinstance(item, (ast.Message, ast.Term)):
            item.comment = None
            entries[('-' if isinstance(item, ast.Term) else '') + item.id.name] = serializer.serialize_entry(item).strip()
    return entries

def canonical(key, body):
    for item in parser.parse(key + ' ' + body).body:
        if isinstance(item, (ast.Message, ast.Term)):
            item.comment = None
            return serializer.serialize_entry(item).strip()
    return None

def plain(text):
    return ' '.join(text.split())

request = urllib.request.Request('https://luft.computer/sv', headers={'User-Agent':'Luft-localization-review/1.0'})
with urllib.request.urlopen(request, timeout=30) as response:
    status = response.status
    soup = BeautifulSoup(response.read(), 'html.parser')
for element in soup(['script', 'style', 'svg']):
    element.decompose()
rendered = plain(soup.get_text(' ', strip=True))
live = json.loads(Path('/tmp/luft-babblebird-current.json').read_text())['website']
cache, counts = {}, Counter()
rows = []
for row in live:
    file, key, translation = row['file'], row['key'], row['translation']
    enpath = file.replace('{lang}', 'en')
    svpath = file.replace('{lang}', 'sv')
    if file not in cache:
        cache[file] = (catalog(pr, enpath), catalog(pr, svpath), catalog(main, svpath), catalog(bot, svpath))
    en, sv, base, bot_sv = cache[file]
    source_ok = en.get(key) == canonical(key, row['body'])
    target = canonical(key, translation['body']) if translation else None
    pr_ok = bool(target and sv.get(key) == target)
    main_ok = bool(target and base.get(key) == target)
    # Restrict rendered-text matching to simple homepage messages without Fluent expressions or markup.
    sample = 'not_checked'
    if key.startswith('home-') and target and re.fullmatch(r'= [^{}<>\n]+', translation['body']):
        sample = 'present' if plain(translation['body'][2:]) in rendered else 'absent'
    counts[(source_ok, pr_ok, main_ok, sample)] += 1
    rows.append([file,key,source_ok,pr_ok,main_ok,sample,translation['body'] if translation else '',
                 sv.get(key, ''),bot_sv.get(key, '')])
out = root / 'qa/website-delivery.tsv'
with out.open('w', newline='') as f:
    writer = csv.writer(f, delimiter='\t', lineterminator='\n', quoting=csv.QUOTE_ALL)
    writer.writerow(['file','key','source_matches_pr','babblebird_matches_pr','babblebird_matches_main','homepage_literal','babblebird_swedish','pr23_swedish','pr22_swedish'])
    writer.writerows(rows)
summary = {'http_status':status, 'html_lang':soup.html.get('lang') if soup.html else None,
           'pr_head':git('rev-parse', pr).stdout.strip(), 'bot_head':git('rev-parse', bot).stdout.strip(), 'main_head':git('rev-parse', main).stdout.strip(),
           'strings':len(rows), 'counts':[{'source_matches_pr':a,'babblebird_matches_pr':b,'babblebird_matches_main':c,'homepage_literal':d,'count':n} for (a,b,c,d),n in sorted(counts.items())],
           'note':'Homepage literal matching excludes markup and Fluent expressions. Absent strings may be on other routes or conditionally rendered.'}
(root/'qa/website-delivery.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,indent=2))
