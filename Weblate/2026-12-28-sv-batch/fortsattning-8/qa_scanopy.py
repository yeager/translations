import pathlib,json,csv,re
D=pathlib.Path(__file__).parent
src=json.loads((D/'scanopy-source-current.json').read_text());v=json.loads((D/'scanopy-reviewed.json').read_text())
tm=json.loads((D/'tm-all-consensus.json').read_text())
(D/'scanopy-tm.json').write_text(json.dumps([{'key':k,'source':src[k],'translation':t,'memory':tm[src[k]].get('sv')} for k,t in v.items() if src[k] in tm],ensure_ascii=False,indent=2))
terms={}
with open('/home/yeager/Dokument/ChatGPT/Ubuntu/gonnect-sv-review/swedish-foss-terminology/termbank-flat.csv') as f:
 for r in csv.DictReader(f):
  try:c=float(r.get('confidence',0))
  except ValueError:continue
  if c>=.99 and r.get('source') and r.get('canonical'):terms.setdefault(r['source'].casefold(),set()).add(r['canonical'])
h=[]
for k,t in v.items():
 s=src[k].casefold()
 for start in re.finditer(r'(?<!\w)\w',s):
  for end in re.finditer(r'\w(?!\w)',s[start.start():start.start()+80]):
   a=s[start.start():start.start()+end.end()]
   for b in terms.get(a,()):
    if len(a)>4 and b.casefold() not in t.casefold():h.append({'key':k,'term':a,'canonical':b,'translation':t})
(D/'scanopy-term-hints.json').write_text(json.dumps(h,ensure_ascii=False,indent=2))
print('TM',len(json.loads((D/'scanopy-tm.json').read_text())),'term hints',len(h))
