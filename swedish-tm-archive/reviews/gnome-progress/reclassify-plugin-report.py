import json,re,html
from pathlib import Path
base=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/reviews/gnome-progress/plugin-term-sweep')
statuses=json.loads((base/'status.json').read_text())
archive=Path('/home/yeager/Dokument/ChatGPT/l10n/github-sync/translations/GNOME-granskning')
fixes=json.loads((base/'corrections.json').read_text())
fix_by={(x['path'],x['reviewed']):x for x in fixes}
url_override={'webkit/main/po':'https://l10n.gnome.org/vertimus/webkit/main/po/sv/'}
def target(s):
 if not s['local_complete']:return 'Behöver arbete'
 if s.get('external_reservation') and s['path']!='accerciser/master/po':return 'Helt klara men blockerade för inskickning'
 return 'Granskade och klara — väntar på inskickning'
def url(s):return s.get('activity') or url_override.get(s['path']) or 'https://l10n.gnome.org/vertimus/'+s['path']+'/sv/'
def note_count(s):return sum(c['changed'] for c in [fix_by[(s['path'],s['reviewed'])]])
# Markdown: extract rows, update, then move them to the corresponding section.
mdp=archive/'gnome-sv-inventory.md'; lines=mdp.read_text().splitlines()
section_titles=['Helt klara och inskickade','Helt klara men utan ändringar','Granskade och klara — väntar på inskickning','Helt klara men blockerade för inskickning','Behöver arbete']
headers={}
for i,l in enumerate(lines):
 if l.startswith('## '):
  name=next((x for x in section_titles if l.startswith('## '+x)),None)
  if name:headers[name]=i
section_of={}
for r in statuses:
 u=url(r)
 for i,l in enumerate(lines):
  if l.startswith('|') and u in l:
   for name,start in headers.items():
    if start<i and (name not in headers or i<min((v for k,v in headers.items() if v>start),default=len(lines))):section_of[r['path']]=name
   break
moves=[]
for s in statuses:
 u=url(s);idx=next((i for i,l in enumerate(lines) if l.startswith('|') and u in l),None)
 if idx is None:continue
 line=lines[idx];cells=line.split('|')
 if len(cells)<12:continue
 goal=target(s);old=section_of.get(s['path'])
 status_cell={'Behöver arbete':'Behöver arbete','Helt klara men blockerade för inskickning':'Externt blockerad','Granskade och klara — väntar på inskickning':'Klar lokalt · väntar på inskickning'}[goal]
 cells[8]=f' {status_cell} ';cells[9]=' X ' if s['local_complete'] else ' '
 cells[10]=f' {s.get("changed_total_vs_original", "—")} '
 if s['external_reservation'] and s['path']!='accerciser/master/po':
  extra=' Extern reservation enligt Damned Lies; inskickning väntar tills den släpper.'
  
  if extra.strip() not in cells[11]:cells[11]=cells[11].rstrip()+extra
 lines[idx]='|'.join(cells)
 if old!=goal:
  moves.append((lines.pop(idx),old,goal))
# Adjust headings by moved row deltas and insert moved rows before each section's next heading.
counts={x:0 for x in section_titles}
for row,old,new in moves:
 if old in counts:counts[old]-=1
 if new in counts:counts[new]+=1
for title,delta in counts.items():
 if not delta:continue
 for i,l in enumerate(lines):
  if l.startswith('## '+title+' ('):
   m=re.search(r'\((\d+)\)',l)
   if m:lines[i]=l[:m.start(1)]+str(int(m.group(1))+delta)+l[m.end(1):]
   break
for row,old,new in moves:
 hi=next(i for i,l in enumerate(lines) if l.startswith('## '+new+' ('))
 end=next((i for i in range(hi+1,len(lines)) if lines[i].startswith('## ')),len(lines))
 # Insert after the existing body rows, before the next heading.
 insert=end
 while insert>hi and not lines[insert-1].startswith('|') and lines[insert-1].strip():insert-=1
 lines.insert(end,row)
mdp.write_text('\n'.join(lines)+'\n')
# HTML: operate on table body rows to preserve the compact generated document.
hp=archive/'gnome-sv-inventory.html';text=hp.read_text()
section_re=re.compile(r'(<h2>)(.*?)(</h2>\s*<div class="table-wrap"><table class="inventory"><thead>.*?<tbody>)(.*?)(</tbody></table></div>)',re.S)
sections=[]
for m in section_re.finditer(text):
 title=m.group(2)
 name=next((x for x in section_titles if title.startswith(x)),None)
 if name:sections.append({'name':name,'prefix':m.group(1)+m.group(2),'tableprefix':m.group(3),'body':m.group(4),'suffix':m.group(5),'span':m.span()})
row_re=re.compile(r'<tr\b[^>]*>.*?</tr>',re.S)
rows=[]
for s in sections:
 s['rows']=row_re.findall(s['body'])
 for row in s['rows']:rows.append((s['name'],row))
for st in statuses:
 u=url(st);which=target(st);fx=fix_by.get((st['path'],st['reviewed']),{});num=st.get('changed_total_vs_original','—')
 matching=None
 for old,row in rows:
  if u in row:matching=(old,row);break
 if not matching:continue
 old,row=matching
 classname={'Behöver arbete':'needs-work','Helt klara men blockerade för inskickning':'locally-ready','Granskade och klara — väntar på inskickning':'locally-queued'}[which]
 row=re.sub(r'<tr\b[^>]*>',f'<tr class="{classname}">',row,count=1)
 statuscell={'Behöver arbete':'Behöver arbete','Helt klara men blockerade för inskickning':'Externt blockerad','Granskade och klara — väntar på inskickning':'Klar lokalt · väntar på inskickning'}[which]
 esc=html.escape(statuscell)
 row=re.sub(r'<td data-key="status"[^>]*>.*?</td>',f'<td data-key="status" data-sort="{esc}">{esc}</td>',row,count=1,flags=re.S)
 complete='X' if st['local_complete'] else ''
 row=re.sub(r'<td data-key="complete"[^>]*>.*?</td>',f'<td data-key="complete" data-sort="{complete}">{complete}</td>',row,count=1,flags=re.S)
 numstr=html.escape(str(num))
 row=re.sub(r'<td data-key="changes"[^>]*>.*?</td>',f'<td data-key="changes" data-sort="{numstr}">{numstr}</td>',row,count=1,flags=re.S)
 if st.get('external_reservation') and st['path']!='accerciser/master/po':
  message='Extern reservation enligt Damned Lies; inskickning väntar tills den släpper.'
  if message not in row:row=row.replace('</td></tr>',f'<br/><small>{message}</small></td></tr>',1)
 # remove from old and append to target table.
 for section in sections:
  if section['name']==old:
   section['rows'].remove(matching[1]);break
 for section in sections:
  if section['name']==which:section['rows'].append(row);break
# Rebuild tables and heading counts based on row numbers.
for section in sections:
 section['body']=''.join(section['rows'])
 section['prefix']=re.sub(r'\((\d+)\)',lambda m: '('+str(len(section['rows']))+')',section['prefix'],count=1)
# Update original page in reverse order to keep offsets stable.
for section in reversed(sections):
 start,end=section['span'];replacement=section['prefix']+'</h2>'+section['tableprefix']+section['body']+section['suffix'];text=text[:start]+replacement+text[end:]
hp.write_text(text)
print('moved rows',len(moves),[(a,b) for _,a,b in moves])
