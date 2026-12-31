import pathlib,polib,json,hashlib
r=pathlib.Path(__file__).parent
raw=(r/'original.po').read_bytes()
p=polib.pofile(raw.decode())
fix={
'Spectate':'Bli åskådare',
'Tap key instead of hold key to activate.':'Aktivera genom att trycka kort på tangenten i stället för att hålla den nedtryckt.',
'You are at position %d in the spawn queue':'Du står på plats %d i kön för återkomst',
'Press %s to leave spawn queue.':'Tryck på %s för att lämna kön för återkomst.',
'Press %s to spawn.':'Tryck på %s för att träda in i spelet.',
'Press %s to return to first-person spectator mode.':'Tryck på %s för att återgå till åskådarläget i första person.',
'Move player \'%s\' to spectators':'Flytta spelaren ”%s” till åskådarna',
}
changes=[]
for s,t in fix.items():
 es=[e for e in p if not e.obsolete and e.msgid==s]
 assert len(es)==1,(s,len(es))
 e=es[0]
 if e.msgstr==t: continue
 assert 'fuzzy' not in e.flags
 changes.append(dict(source=s,before=e.msgstr,after=t))
 e.msgstr=t
p.save(str(r/'submitted.po'))
(r/'baseline.sha256').write_text(hashlib.sha256(raw).hexdigest()+'\n')
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(x['after'] for x in changes)+'\n')
print(len(changes))
