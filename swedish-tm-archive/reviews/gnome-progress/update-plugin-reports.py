import json,re
from pathlib import Path
from urllib.parse import quote
archive=Path('/home/yeager/Dokument/ChatGPT/l10n/github-sync/translations/GNOME-granskning')
source=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/reviews/gnome-progress')
fixes=json.loads((source/'plugin-term-sweep/corrections.json').read_text())
status=json.loads((source/'plugin-term-sweep/status.json').read_text())
fix_by={}
for r in fixes:
 key=(r['path'],r['reviewed'])
 if key not in fix_by:fix_by[key]=r.copy()
 else:
  known={ (c['msgid'],c.get('context')) for c in fix_by[key]['changes'] }
  fix_by[key]['changes'].extend(c for c in r['changes'] if (c['msgid'],c.get('context')) not in known)
  fix_by[key]['changed']=len(fix_by[key]['changes'])
status_by={(s['path'],s['reviewed']):s for s in status}
# README counts + terminology note
for key,fix in fix_by.items():
 path,reviewed=key; st=status_by[key]; directory=archive/path
 readme=directory/'README.md'
 if not readme.exists():continue
 text=readme.read_text(encoding='utf-8')
 n=fix['changed']; total=st.get('changed_total_vs_original','?')
 # Top-level old correction count includes earlier work; add this term sweep once.
 pattern=r'(?m)^(- (?:Korrigerade befintliga översättningar|Korrigerade befintliga strängar|Ändrade befintliga översättningar):\s*)(\d+)'
 m=re.search(pattern,text)
 if m:
  text=text[:m.start(2)]+str(total)+text[m.end(2):]
 # Refresh/create the term note, preserving adjacent sections.
 termword='befintlig översättning' if n==1 else 'befintliga översättningar'
 note=(f'## Terminologirättelse 2026-11-29 — sv\n\n'
       f'- {n} {termword} ändrade till **insticksmodul/insticksmoduler**. Tekniska identifierare, kod, filnamn, platshållare och länkmål är bevarade.\n'
       f'- Sammanlagt {total} katalogposter skiljer sig från arkiverat original. Den här terminologigenomgångens korrigeringar har inte skickats till GNOME.\n')
 if '## Terminologirättelse 2026-11-29 — sv' in text:
  text=re.sub(r'(?ms)^## Terminologirättelse 2026-11-29 — sv\n.*?(?=^## |\Z)',note+'\n',text)
 else:text=text.rstrip()+'\n\n'+note
 readme.write_text(text,encoding='utf-8')
# Update index notes in place, with local-vs-upstream distinction.
index=archive/'index.json'; data=json.loads(index.read_text(encoding='utf-8'))
for r in data['reviews']:
 key=(r.get('path'),r.get('reviewed'))
 if key not in fix_by:continue
 fix=fix_by[key]; st=status_by[key]; n=fix['changed']; total=st.get('changed_total_vs_original','?')
 note=re.sub(r' Terminologirättelse 2026-11-29:.*$','',r.get('note',''))
 add=f'Terminologirättelse 2026-11-29: {n} befintliga översättningar ändrade till insticksmodul/insticksmoduler; totalt {total} ändrade PO-poster mot original. De nya termändringarna är lokala och har inte skickats till GNOME.'
 if r['module']=='gnome-network-displays':add+=' Katalogen hade skickats upp tidigare; den här korrigeringen är ännu inte inskickad.'
 r['note']=(note+' '+add).strip()
 r['date']='2026-11-29'
index.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
# Markdown inventory: adjust per-module change total and add a concise correction note.
md=archive/'gnome-sv-inventory.md'; lines=md.read_text(encoding='utf-8').splitlines()
for i,line in enumerate(lines):
 for key,fix in fix_by.items():
  path,_=key; st=status_by[key]; n=fix['changed']; total=st.get('changed_total_vs_original','?'); url=st.get('activity') or ('https://l10n.gnome.org/vertimus/'+path+'/sv/')
  if url not in line:continue
  cells=line.split('|')
  if len(cells)<12:continue
  cells[10]=f' {total} '
  word='befintlig sträng använder' if n==1 else 'befintliga strängar använder'
  note=f'Terminologirättelse 2026-11-29: {n} {word} nu insticksmodul; den lokala ändringen är inte inskickad.'
  if 'Terminologirättelse 2026-11-29:' not in line:
   # Keep the audit links at the end of the cell.
   j=cells[-2].rfind(' [original]')
   if j>=0:cells[-2]=cells[-2][:j]+' '+note+cells[-2][j:]
   else:cells[-2]+=' '+note
  lines[i]='|'.join(cells)
md.write_text('\n'.join(lines)+'\n',encoding='utf-8')
# HTML inventory: keep markup stable, update the change cell and review note for each matching activity URL.
html=archive/'gnome-sv-inventory.html'; text=html.read_text(encoding='utf-8')
for (path,reviewed),fix in fix_by.items():
 st=status_by[(path,reviewed)]; total=st.get('changed_total_vs_original','?'); url=st.get('activity') or ('https://l10n.gnome.org/vertimus/'+path+'/sv/'); n=fix['changed']
 pattern=re.compile(r'<tr\b[^>]*>.*?'+re.escape(url)+r'.*?</tr>',re.S)
 matches=list(pattern.finditer(text))
 if not matches:continue
 for m in reversed(matches):
  row=m.group(0)
  row2=re.sub(r'(<td data-key="changes" data-sort=")(\d+)(">)(\d+)(</td>)',lambda x:x.group(1)+str(total)+x.group(3)+str(total)+x.group(5),row,count=1)
  word='befintlig sträng använder' if n==1 else 'befintliga strängar använder'
  note=f'Terminologirättelse 2026-11-29: {n} {word} nu insticksmodul; den lokala ändringen är inte inskickad.'
  if 'Terminologirättelse 2026-11-29:' not in row2:
   row2=row2.replace('</td></tr>',f'<br/><small>{note}</small></td></tr>',1)
  text=text[:m.start()]+row2+text[m.end():]
html.write_text(text,encoding='utf-8')
print('Updated',len(fix_by),'module reports; edits',sum(x['changed'] for x in fix_by.values()))
