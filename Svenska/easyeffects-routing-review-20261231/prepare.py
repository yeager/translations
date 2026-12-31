import pathlib,polib,json,hashlib
r=pathlib.Path(__file__).resolve().parent
raw=(r/'original.po').read_bytes()
p=polib.pofile(raw.decode())
changes={
 'Maximum history':('Historiklängd','Maximal historiklängd'),
 'Minimum history':('Minsta historik','Minsta historiklängd'),
 'Enable the link delay':('Fördröj sammankopplingen','Aktivera fördröjning före sammankoppling'),
 'Input left':('Ingång till vänster','Vänster ingång'),
 'Input right':('Ingång till höger','Höger ingång'),
 'Output left':('Utgång vänster','Vänster utgång'),
 'Output right':('Utgång höger','Höger utgång'),
}
ledger=[]
for src,(before,after) in changes.items():
 es=[e for e in p if not e.obsolete and e.msgid==src]
 assert len(es)==1 and es[0].msgstr==before and not es[0].fuzzy,src
 es[0].msgstr=after
 ledger.append(dict(source=src,before=before,after=after))
(r/'submitted.po').write_text(str(p))
(r/'baseline.sha256').write_text(hashlib.sha256(raw).hexdigest()+'\n')
(r/'changes.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(x['after'] for x in ledger)+'\n')
