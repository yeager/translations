import xml.etree.ElementTree as E,collections,re,json,polib,csv
root=E.parse('musacad-live-fresh.ts');po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
issues=[];lines=[];tm=json.load(open('tm-all-consensus.json'));matches=[];terms={}
with open('/home/yeager/Dokument/ChatGPT/Ubuntu/gonnect-sv-review/swedish-foss-terminology/termbank-flat.csv') as f:
 for row in csv.DictReader(f):
  try:c=float(row.get('confidence',0))
  except ValueError:continue
  if c>=.99 and row.get('source') and row.get('canonical'):terms.setdefault(row['source'].casefold(),set()).add(row['canonical'])
for c in root.findall('.//context'):
 ctx=c.findtext('name')
 for m in c.findall('message'):
  s=m.findtext('source') or '';tr=m.find('translation');t=''.join(tr.itertext()) if tr is not None else ''
  if m.get('numerus')=='yes':
   forms=[x.text or '' for x in tr.findall('numerusform')] if tr is not None else []
  else:forms=[t]
  for i,v in enumerate(forms):
   po.append(polib.POEntry(msgctxt=f'{ctx}:{len(po)}:{i}',msgid=s,msgstr=v))
   lines.append(v.replace('\n',' '))
   if not v.strip():issues.append({'kind':'empty','context':ctx,'source':s});continue
   ph=lambda z:collections.Counter(re.findall(r'%(?:L?\d+|n)',z))
   if ph(s)!=ph(v):issues.append({'kind':'placeholder','context':ctx,'source':s,'target':v})
   tags=lambda z:collections.Counter(re.findall(r'</?([A-Za-z][A-Za-z0-9]*)\b[^>]*>',z))
   if tags(s)!=tags(v):issues.append({'kind':'markup','context':ctx,'source':s,'target':v})
   if s in tm and tm[s]['sv']!=v:matches.append({'source':s,'target':v,'memory':tm[s]['sv']})
po.save('musacad-fresh-audit.po')
open('musacad-fresh-audit-text.txt','w').write('\n'.join(lines))
json.dump({'entries':len(po),'structural_issues':issues,'tm_differences':matches,'terminology_bank_terms':len(terms)},open('musacad-fresh-audit.json','w'),ensure_ascii=False,indent=2)
print('entries',len(po),'structural',len(issues),'TM differences',len(matches),'terms',len(terms))
