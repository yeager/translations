import json,re,polib
from pathlib import Path
b=Path('weblate-sv-batch-20261228');out=b/'pokemon-language-477';out.mkdir(exist_ok=True)
rows=[json.loads(l) for l in (b/'aligned-candidates-468/pokemon-studio--pokemon-studio.jsonl').open()]
po=polib.pofile(str(b/'pokemon-studio-reviewed.po'))
entries={(e.msgctxt,e.msgid):e for e in po}
for r in rows:
 e=entries[(r['context'],r['source'][0])];e.msgstr=r['candidate']
fix={
25:'Medverkande',
505:'Botade statusproblem',
514:'Avdrag för vänskap',
533:'Hälsopoäng (KP)',
548:'Specialattack',
550:'Specialförsvar',
554:'Hälsopoäng (KP)',
638:'Användningspoäng (PP)',
665:'Attack som ändrar stridsvärden',
671:'Attack som ändrar användarens stridsvärden',
710:'Lärs in hos en attacklärare',
782:'Hälsopoäng',
805:'Attacker som lärs in hos en attacklärare',
811:'Du kan importera attacker som lärs in hos en attacklärare från en annan Pokémon.',
819:'Du är på väg att permanent ta bort attackerna som {{pokemon}} lär sig hos en attacklärare.',
860:'Under en viss lojalitetsnivå',
862:'Med minst en viss lojalitet',
914:'Du kan inte längre skapa en form med mega-utveckling.',
1074:'Innan en Pokémon skickas ut',
1075:'Efter att en Pokémon skickats ut',
1453:'Pokémon-pensionat',
1928:'Ett ägg finns tillgängligt på Pokémon-pensionatet',
1929:'Pokémon-pensionatet innehåller Pokémonen',
1930:'Antalet Pokémon på Pokémon-pensionatet',
}
changes=[]
for i,new in sorted(fix.items()):
 r=rows[i];src=r['source'][0];old=r['candidate']
 assert sorted(re.findall(r'{{.*?}}',src))==sorted(re.findall(r'{{.*?}}',new)),i
 e=entries[(r['context'],src)];assert e.msgstr==old,(i,e.msgstr,old)
 if old==new:continue
 e.msgstr=new;r['candidate']=new
 changes.append({'context':r['context'],'source':src,'before':old,'after':new})
po.save(str(out/'pokemon-studio-sv.po'))
(out/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2))
(out/'aligned.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
print(len(rows),len(changes))
