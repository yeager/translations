import json
from pathlib import Path
p=Path(__file__).parent
src={x['id']:x['text'] for x in json.loads((p/'source-rows.json').read_text())}
out=[]
for i in [1546691,1546693,1546695,1546697,1546699,1546701,1546703]:
 s=src[i]
 for a,b in [('Issue Closed','Ärende stängt'),('Issue Opened','Ärende öppnat'),('Issue Reopened','Ärende återöppnat'),('MR Closed','Sammanslagningsbegäran stängd'),('MR Merged','Sammanslagningsbegäran sammanslagen'),('MR Opened','Sammanslagningsbegäran öppnad'),('MR Reopened','Sammanslagningsbegäran återöppnad'),('Issue %{issue_number}','Ärende %{issue_number}'),('Merge request %{mr_number}','Sammanslagningsbegäran %{mr_number}'),(' has been closed by ',' stängdes av '),(' has been opened by ',' öppnades av '),(' has been reopened by ',' återöppnades av '),(' has been merged by ',' slogs samman av '),(' for [',' för [' )]:s=s.replace(a,b)
 out.append(f'{i}|{s}')
for i,label,verb,kind in [(1546705,'Referens i incheckning','hänvisade till detta arbetspaket i en incheckningskommentar','commit'),(1546707,'Kommentar i ärende','kommenterade detta arbetspaket i ärende','issue'),(1546709,'Referens i ärende','hänvisade till detta arbetspaket i ärende','issue'),(1546711,'Kommentar i sammanslagningsbegäran','kommenterade detta arbetspaket i sammanslagningsbegäran','mr'),(1546713,'Referens i sammanslagningsbegäran','hänvisade till detta arbetspaket i sammanslagningsbegäran','mr')]:
 s=src[i];start=s.index('**',2)+2;s=s[start:].lstrip()
 for a,b in [(' referenced this WP in a Commit Note ',' '+verb+' '),(' commented this WP in Issue ',' '+verb+' '),(' referenced this WP in Issue ',' '+verb+' '),(' commented this WP in Merge Request ',' '+verb+' '),(' referenced this WP in Merge Request ',' '+verb+' '),(' on [',' i ['),('):\n','):\n')]:s=s.replace(a,b)
 s='**'+label+':** '+s
 out.append(f'{i}|'+s.replace('\n','\\n'))
s=src[1546717].replace('**Pushed in ','**Inskickat i ').replace(' pushed ',' skickade ').replace(' to [',' till [').replace(' at ',' vid ')
out.append('1546717|'+s.replace('\n','\\n'))
with (p/'translations.txt').open('a') as f:f.write('\n'.join(out)+'\n')
