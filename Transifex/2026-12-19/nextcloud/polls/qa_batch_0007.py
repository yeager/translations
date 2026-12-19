import collections, json, re, subprocess
from pathlib import Path
import xml.etree.ElementTree as ET

root = Path('.work/transifex-audit/nextcloud-polls')
review = json.loads((root/'review-batch-0007.json').read_text(encoding='utf-8'))
rows = review['rows']
# Naturalness is analyzed separately per row; the two plural forms are considered together.
natural=[]
for row in rows:
    text='\n'.join(row['target'][k] for k in ('one','other') if k in row['target']) or row['target']['other']
    p=subprocess.run(['svlang','--json','natural','--text',text],text=True,capture_output=True,check=True)
    natural.append({'position':row['position'],'translation_id':row['translation_id'],'source':row['source'],'target':row['target'],'analysis':json.loads(p.stdout)})
(root/'natural-rows-0007.json').write_text(json.dumps(natural,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
scores=[x['analysis']['score'] for x in natural]
issues=[{'position':x['position'],'issues':x['analysis']['issues'],'score':x['analysis']['score']} for x in natural if x['analysis']['issues']]
(root/'natural-0007.txt').write_text(f"svlang natural, separately per row with plural forms together: average {sum(scores)/len(scores):.2f}/10; range {min(scores):.1f}–{max(scores):.1f}; {len(issues)} rows with findings.\n"+json.dumps(issues,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
# Placeholder checks and ending punctuation parity.
ph_re=re.compile(r'\{[^{}]+\}|%n')
punct=set('.?!…:;')
checks=[]
for row in rows:
    for form,source in row['source'].items():
        target=row['target'][form]
        srcp=collections.Counter(ph_re.findall(source));tgtp=collections.Counter(ph_re.findall(target))
        end_s=source.rstrip()[-1:] if source.rstrip() else ''
        end_t=target.rstrip()[-1:] if target.rstrip() else ''
        src_end=end_s if end_s in punct else ''
        tgt_end=end_t if end_t in punct else ''
        checks.append({'position':row['position'],'form':form,'placeholder_source':srcp,'placeholder_target':tgtp,'placeholder_match':srcp==tgtp,'source_terminal':src_end,'target_terminal':tgt_end,'terminal_match':src_end==tgt_end})
(root/'placeholders-punctuation-0007.json').write_text(json.dumps({'forms_checked':len(checks),'issues':[x for x in checks if not x['placeholder_match'] or not x['terminal_match']]},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
# Hunspell-SV checked with repository dictionary and empty personal dictionary.
def scrub(s):
    s=re.sub(r'\{[^{}]+\}|%n',' ',s)
    s=re.sub(r'<[^>]*>',' ',s)
    s=re.sub(r'https?://\S+',' ',s)
    s=re.sub(r'\b(?:Doodle|DuD-Poll)\b',' ',s,flags=re.I)
    return s
words='\n'.join(scrub(t) for r in rows for t in r['target'].values())
p=subprocess.run(['hunspell','-p','/dev/null','-d','granskning-1216/hunspell-sv/sv_SE','-l'],input=words,text=True,capture_output=True,check=True)
unknown=sorted(set(x.casefold() for x in p.stdout.splitlines() if x.strip()))
(root/'hunspell-0007.txt').write_text(f"Dictionary: granskning-1216/hunspell-sv/sv_SE\nDistinct flagged words: {len(unknown)}\n"+'\n'.join(unknown)+'\n',encoding='utf-8')
# Stable-ID and exact-source memory audit.
prior=[]
for f in sorted(Path('.work/keycloak-translations-main/Transifex/2026-12-19/nextcloud/polls').glob('review-batch-*.json')):
    if f.name == 'review-batch-0007.json':
        continue
    prior.extend(json.loads(f.read_text(encoding='utf-8'))['rows'])
prior_ids={r['string_id']:r for r in prior}
# Use the committed TMX as the before-review baseline, even when QA is rerun after applying this batch.
prior_tmx=subprocess.run(['git','-C','.work/keycloak-swedish-tm-main','show','HEAD:projekt/sv-nextcloud.tmx'],capture_output=True,check=True).stdout
tmx=ET.fromstring(prior_tmx)
tmx_source=collections.defaultdict(list)
tmx_ids={u.get('tuid') for u in tmx.iter('tu')}
xml_lang='{http://www.w3.org/XML/1998/namespace}lang'
for tu in tmx.iter('tu'):
    vals={t.get(xml_lang):t.findtext('seg','') for t in tu.findall('tuv')}
    if 'en' in vals and 'sv' in vals:tmx_source[vals['en']].append({'tuid':tu.get('tuid'),'target':vals['sv']})

matches=[]
for row in rows:
    sid=row['string_id']
    for form,source in row['source'].items():
        tm_exact=tmx_source.get(source,[])
        matches.append({'position':row['position'],'form':form,'string_id':sid,'stable_id_in_previous_review':sid in prior_ids,'stable_id_in_tmx':row['translation_id']+':'+form in tmx_ids,'exact_source_tmx_matches':tm_exact,'has_matching_exact_source_target':any(m['target']==row['target'][form] for m in tm_exact),'exact_source_alternatives':sorted({m['target'] for m in tm_exact})})
(root/'tm-audit-0007.json').write_text(json.dumps({'forms_checked':len(matches),'stable_id_hits_in_previous_reviews':sum(x['stable_id_in_previous_review'] for x in matches),'stable_id_hits_in_tmx':sum(x['stable_id_in_tmx'] for x in matches),'exact_source_hits':sum(bool(x['exact_source_tmx_matches']) for x in matches),'exact_source_without_matching_target':[x for x in matches if x['exact_source_tmx_matches'] and not x['has_matching_exact_source_target']],'matches':matches},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print((root/'natural-0007.txt').read_text(encoding='utf-8'))
print((root/'hunspell-0007.txt').read_text(encoding='utf-8'))
print((root/'placeholders-punctuation-0007.json').read_text(encoding='utf-8'))
print((root/'tm-audit-0007.json').read_text(encoding='utf-8')[:1500])
