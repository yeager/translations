import json,pathlib,polib,shutil,re,collections
P=pathlib.Path
a=json.loads(P('openhangar-terms-466.json').read_text())
texts=[
"Teknisk anmärkning '%(title)s' sparades.",
'Den tekniska anmärkningen är redan stängd.',
"Teknisk anmärkning '%(title)s' stängdes.",
"Teknisk anmärkning '%(title)s' raderades.",
'Lägg till post','Tekniska anmärkningar','Radera den här tekniska anmärkningen?',
'Inga öppna tekniska anmärkningar. Flygplanet är utan anmärkningar.',
'Registrera en teknisk anmärkning','Åtgärda teknisk anmärkning',
'Obligatoriskt. Stängda tekniska anmärkningar arkiveras och kan inte raderas.',
'Stäng teknisk anmärkning','Redigera teknisk anmärkning',
'Vilket alternativ beskriver din konfiguration bäst?',
'🎉 Du har just passerat %(hours)s flygtimmar!',
'Teknisk anmärkning rapporterad',
'Ingen befintlig flygning hittades. Hur vill du skapa en post?',
'Teknisk anmärkning rapporterad: %(title)s — %(reg)s',
'Teknisk anmärkning rapporterad: %(title)s',
'En teknisk anmärkning rapporterades för %(reg)s.',
'reviderad %(date)s utifrån %(hours)s flygtimmar',
'matchar en befintlig post i loggboken (samma datum, flygplan, varaktighet och landningar)',
'Det här är en annan flygning. Importera den som en ny post.',
'Skriv över den här posten med data från filen',
'Den tekniska anmärkningen är redan öppen.',
"Teknisk anmärkning '%(title)s' öppnades igen.",
'Stängda tekniska anmärkningar arkiveras och kan inte raderas.',
'Konfigurationslänk krävs',
'Den här instansen är ännu inte konfigurerad. Öppna konfigurationslänken som innehåller dess token (OPENHANGAR_SETUP_TOKEN).',
'Tidigaste post',
'Varje svar i eftergenomgången måste vara giltig text med högst %(count)s tecken.',
'Spara eftergenomgång','Eftergenomgång för %(date)s',
'Du kan lägga till en eftergenomgång från en flygning i loggboken.',
]
assert len(a)==len(texts)
rx=re.compile(r'%\([^)]+\)[a-zA-Z]|\{[^{}]*\}')
root=P('aligned-candidates-467')
if root.exists():shutil.rmtree(root)
shutil.copytree('aligned-candidates-465',root)
f=root/'openhangar--openhangar.jsonl';rows=[json.loads(l) for l in f.read_text().splitlines()]
p=polib.pofile('openhangar-context-448.po');d=polib.POFile();d.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
log=[]
for x,t in zip(a,texts):
 s=x['source'][0]
 assert collections.Counter(rx.findall(s))==collections.Counter(rx.findall(t)),s
 r=[z for z in rows if z['context']==x['context'] and z['source']==x['source']]
 e=[z for z in p if z.msgid==s]
 assert len(r)==len(e)==1 and r[0]['candidate']==x['candidate'] and e[0].msgstr==x['candidate'],s
 r[0]['candidate']=t;r[0]['status']='locally_reviewed';e[0].msgstr=t
 d.append(polib.POEntry(msgid=s,msgstr=t));log.append({'source':s,'before':x['candidate'],'after':t})
f.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
p.save('openhangar-context-467.po');d.save('openhangar-delta-467.po')
P('openhangar-review-467.json').write_text(json.dumps(log,ensure_ascii=False,indent=2))
P('openhangar-467-text.txt').write_text('\n'.join(x['after'] for x in log)+'\n')
print('rättade',len(log))
