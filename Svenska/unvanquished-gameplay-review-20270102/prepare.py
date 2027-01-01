from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p/'original.po'))
fixes={
'Spawn structures (':'Spawnbyggnader ([egg] ägg och [telenode] telenoder), gruvstrukturer (leech och borr) och unika strukturer ([overmind] överintelligensen och [reactor] reaktorn) påverkas INTE av brist på byggpoäng.',
'Anti spawn-block':'Förhindra blockering av spawnpunkter',
'Push slow people away from spawns.':'Knuffa undan långsamma spelare från spawnpunkter.',
'Alien spawning structure.':'Utomjordingarnas spawnbyggnad.\nFler ägg förkortar spawnkön.\nOm alla förstörs kan inga nya utomjordingar spawna.',
'Human spawning structure.':'Människornas spawnbyggnad.\nFler telenoder förkortar spawnkön.\nOm alla förstörs kan inga nya människor spawna.',
'You are at the front of the spawn queue':'Du står först i spawnkön',
'You are at position %d in the spawn queue':'Du står på plats %d i spawnkön',
'There are no spawns remaining':'Inga spawnpunkter återstår',
'This action would remove your team\'s last spawn point':'Det här skulle ta bort lagets sista spawnpunkt, vilket ofta snabbt leder till förlust. Försök bygga fler spawnpunkter.',
'You may not deconstruct the last spawn':'Du får inte demontera den sista spawnpunkten',
'You cannot spawn as a %s':'Du kan inte spawna som %s',
'Press %s to leave spawn queue.':'Tryck på %s för att lämna spawnkön.',
'Press %s to spawn.':'Tryck på %s för att spawna.',
}
focus=polib.POFile();focus.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
changes=[];matched=set()
for e in po:
 keys=[k for k in fixes if e.msgid.startswith(k)]
 if e.obsolete or e.fuzzy or not keys:continue
 assert len(keys)==1
 k=keys[0];matched.add(k);v=fixes[k]
 changes.append(dict(context=e.msgctxt,source=e.msgid,before=e.msgstr,after=v))
 e.msgstr=v;focus.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=v))
assert matched==fixes.keys(),set(fixes)-matched
po.save(str(p/'submitted.po'));focus.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(e.msgstr for e in focus)+'\n')
print('Prepared',len(changes))
