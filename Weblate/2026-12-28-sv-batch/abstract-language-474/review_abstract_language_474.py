import json,re
from pathlib import Path
b=Path('weblate-sv-batch-20261228');out=b/'abstract-language-474';out.mkdir(exist_ok=True)
rows=[json.loads(l) for l in (b/'aligned-candidates-468/abstract-play--gameslib-results.jsonl').open()]
fix={
25:'{{player}} tog {{where}}.',
236:'{{player}} tog rutan ({{where}}).',
239:'{{player}} uppgraderade {{where}} till {{what}}.',
249:'{{player}} höjde tärningen på {{where}} från {{from}} till {{to}}.',
306:'{{player}} tog kantfältet på {{where}}.',
727:'Spelet avslutades eftersom spelaren som stod på tur saknade tillåtna drag.',
756:'Spelet avslutades eftersom en spelare höjde en tärning till det vinnande värdet.',
757:'Spelet avslutades eftersom spelaren som stod på tur saknade tillåtna handlingar.',
765:'Spelet avslutades eftersom spelaren som stod på tur saknade en tillåten placering.',
783:'Spelet avslutades eftersom alla spelbara brickor användes utan att någon vann. Den som gjorde sista draget förlorar.',
797:'{{player}} tvingades stå över så att den som tog pjäsen fick spela igen.',
}
changes=[]
for i,new in fix.items():
 r=rows[i];src=r['source'][0]
 assert sorted(re.findall(r'{{.*?}}',src))==sorted(re.findall(r'{{.*?}}',new)),i
 changes.append({'context':r['context'],'source':src,'before':r['candidate'],'after':new})
 r['candidate']=new
(out/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2))
(out/'gameslib-results.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
print(len(changes))
