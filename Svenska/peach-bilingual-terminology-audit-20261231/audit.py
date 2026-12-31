"""Audit English reference against Swedish PO snapshots. Findings require review."""
import collections,csv,json,os,re,unicodedata,xml.etree.ElementTree as ET
from pathlib import Path
import polib
HERE=Path(__file__).resolve().parent
SOURCE=Path('/tmp/peach-source-review-20261231/resources/locales')
def norm(s):
    return ' '.join(unicodedata.normalize('NFKC',s).casefold().split())
def words(s):
    return re.findall(r'[\w+-]+',norm(s))
def flat(d,p=''):
    for k,v in d.items():
        key=f'{p}.{k}' if p else k
        if isinstance(v,dict): yield from flat(v,key)
        elif isinstance(v,str): yield key,v
rows=[];counts={}
for comp in ['catalog','settings','server','navigation','cleanup','cli','follow','manage','onboarding','shell']:
    po=HERE.parent/(f'peach-{comp}-full-qa-20261231/{comp}.po' if comp in ['catalog','settings','server'] else f'peach-remaining-full-qa-20261231/{comp}/catalog.po')
    en=dict(flat(json.loads((SOURCE/'en'/f'{comp}.json').read_text())))
    zh=dict(flat(json.loads((SOURCE/'zh-CN'/f'{comp}.json').read_text())))
    counts[comp]={'matched':0,'unmatched':0}
    for e in polib.pofile(str(po)):
        if not e.msgctxt or not e.msgstr: continue
        key=e.msgctxt
        if key not in en or zh.get(key)!=e.msgid:
            counts[comp]['unmatched']+=1
            continue
        counts[comp]['matched']+=1
        rows.append((comp,key,en[key],e.msgstr))
wanted=collections.defaultdict(list)
for i,(_,_,en,sv) in enumerate(rows):
    tokens=words(en)
    for n in range(1,5):
        for j in range(len(tokens)-n+1):
            term=' '.join(tokens[j:j+n])
            if n>1 or len(term)>=5: wanted[term].append(i)
terms=collections.defaultdict(list)
with open('/usr/share/swedish-foss-terminology/termbank-flat.csv') as f:
    for r in csv.DictReader(f):
        key=' '.join(words(r['source']))
        if key in wanted and float(r['confidence'] or 0)>=.95 and r['canonical'].strip():
            terms[key].append(r['canonical'])
findings=[]
for term,targets in terms.items():
    for i in set(wanted[term]):
        comp,key,en,sv=rows[i]
        # Inflections and compounds make this deliberately a candidate search.
        if not any(norm(t) in norm(sv) for t in targets):
            findings.append({'component':comp,'key':key,'english':en,'swedish':sv,'term':term,'suggestions':sorted(set(targets)),'whole_reference':norm(en).strip(' .:!?')==term})
findings.sort(key=lambda r:(not r['whole_reference'],r['component'],r['key'],r['term']))
with (HERE/'term-candidates.jsonl').open('w') as f:
    for r in findings:f.write(json.dumps(r,ensure_ascii=False)+'\n')
# Exact full-segment TM matches only. Never use as automatic replacements.
wanted_tm=collections.defaultdict(list)
for i,(_,_,en,_) in enumerate(rows):wanted_tm[norm(en)].append(i)
matches=[]
ns='{http://www.w3.org/XML/1998/namespace}lang'
files=sorted(Path(os.environ.get('SWEDISH_TM_DIR','/usr/share/swedish-tm')).glob('*.tmx'))
if not files:raise SystemExit('No translation memories found')
for file in files:
    body=None
    for event,node in ET.iterparse(file,events=('start','end')):
        if event=='start' and node.tag=='body':body=node
        if event!='end' or node.tag!='tu':continue
        variants={}
        for tuv in node.findall('tuv'):
            seg=tuv.find('seg')
            if seg is not None:variants[tuv.get(ns,tuv.get('lang','')).lower().split('-')[0]]=''.join(seg.itertext())
        en,sv=variants.get('en'),variants.get('sv')
        if en and sv and norm(en) in wanted_tm:
            for i in wanted_tm[norm(en)]:
                comp,key,ref,current=rows[i]
                matches.append(dict(component=comp,key=key,english=ref,swedish=current,memory=sv,origin=file.name))
        node.clear()
        if body is not None:body.clear()
with (HERE/'tm-matches.jsonl').open('w') as f:
    for r in matches:f.write(json.dumps(r,ensure_ascii=False)+'\n')
summary=dict(source_revision='945ae9bbcc3f6fb3a98271d8ac22a6a347497041',scope='Local PO snapshots matched to Chinese source at pinned revision; English reference used for term matching',components=counts,matched_entries=len(rows),term_candidates=len(findings),whole_reference_candidates=sum(r['whole_reference'] for r in findings),tm_files=len(files),tm_matches=len(matches),limitations='Term candidates include inflections, compounds, polysemy and English-reference differences. Exact TM matches may have different UI context. Manual review required.')
(HERE/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False))
