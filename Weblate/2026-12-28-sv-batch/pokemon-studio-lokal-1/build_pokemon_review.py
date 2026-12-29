import polib,pathlib,re,collections,json,subprocess
P=pathlib.Path
p=polib.pofile('live-sources/pokemon-studio/pokemon-studio/source.po')
d={}
for l in P('pokemon-manual.tsv').read_text().splitlines():
 k,v=l.split('|',1);i=int(k);assert i not in d;d[i]=v.replace(r'\n','\n')
assert set(d)==set(range(len(p)))
d.update({74:'Attackuppsättning',76:'Figur',77:'Figurer',227:'Genomsnittligt antal steg',950:'Medellångsam',951:'Medelsnabb',1004:'Tala med en icke-spelarkaraktär',1414:d[1414].replace(chr(92)+'$','$')})
rx=re.compile(r'\$?\{\{[^{}]+\}\}|\$\{[^{}]+\}|%\d*\$?[sd]')
for i,e in enumerate(p):
 assert collections.Counter(rx.findall(e.msgid))==collections.Counter(rx.findall(d[i])),(i,e.msgid,d[i])
 assert e.msgid.count('\n')==d[i].count('\n'),(i,'newline')
out=polib.POFile();out.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for i,e in enumerate(p):out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=d[i],flags=['fuzzy']))
out.save('pokemon-studio-reviewed.po')
P('pokemon-studio-sv-draft.json').write_text(json.dumps({e.msgctxt:d[i] for i,e in enumerate(p)},ensure_ascii=False,indent=2)+'\n')
assert len(json.loads(P('pokemon-studio-sv-draft.json').read_text()))==len(p)
print('Poster',len(p))
