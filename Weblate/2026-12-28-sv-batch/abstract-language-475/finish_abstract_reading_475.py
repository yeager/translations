import json,re
from pathlib import Path
b=Path('weblate-sv-batch-20261228');out=b/'abstract-language-475';out.mkdir(exist_ok=True)
rows=[json.loads(l) for l in (b/'abstract-language-474/gameslib-results.jsonl').open()]
fix={
82:'Pjäsen på {{where}} uppgraderades.',
142:'{{player}} tog sammanlagt {{count}} sten från följande gropar i ordning: {{pits}}',
195:'{{player}} flyttade {{count}} dambricka från {{from}} till {{to}}',
214:'{{player}} tog en kub på {{where}}.',
223:'Kammaren släppte ut {{what}} på {{where}}.',
281:'{{player}} drog ett kort med framsidan nedåt från högen.',
331:'{{player}} valde att fylla på draghögen. Spelaren får en ny tur för att göra sitt {{count}} återstående drag.',
332:'{{player}} valde att fylla på draghögen. Spelaren får en ny tur för att göra sina {{count}} återstående drag.',
348:'{{player}} flyttade sin glidare på {{where}} ut över brädets kant.',
399:'{{player}} lade till en markör på sitt ägandekort {{where}}.',
400:'{{player}} lade till {{count}} markörer på sitt ägandekort {{where}}.',
404:'{{player}} slutförde sitt ägandekort {{what}} i distriktet {{where}}.',
408:'{{player}} slutförde sitt ägandekort {{what}} i distriktet {{where}}.',
409:'{{player}} registrerade ägandet av {{what}} i distriktet {{where}}.',
456:'{{player}} uppgraderade en klotkropp till en sfäroid på {{where}}.',
457:'{{player}} uppgraderade en klotkropp till ett klot på {{where}}.',
458:'{{player}} uppgraderade en sfäroid till ett klot på {{where}}.',
737:'Markeringen av döda stenar har avslutats. Inga stenar är markerade som döda och att stå över påverkar inte markeringen under resten av spelet.',
791:'Rotens ägare kunde inte längre bytas ut. {{player}} tog roten.',
}
for i in range(323,331):
 old=rows[i]['candidate']
 fix[i]=old.replace('rensade en rad','tog bort en rad').replace('rensade två rader','tog bort två rader').replace('försköt pjäserna','flyttade pjäserna')
changes=[]
for i,new in sorted(fix.items()):
 r=rows[i];src=r['source'][0]
 assert sorted(re.findall(r'{{.*?}}',src))==sorted(re.findall(r'{{.*?}}',new)),i
 changes.append({'context':r['context'],'source':src,'before':r['candidate'],'after':new})
 r['candidate']=new
(out/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2))
(out/'gameslib-results.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
print('Granskade rader',len(rows),'ändringar',len(changes))
