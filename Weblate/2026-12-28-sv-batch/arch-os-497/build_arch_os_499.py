import pathlib,polib,json,re,collections,subprocess,csv
b=pathlib.Path(__file__).parent;o=b/'arch-os-497'
plural={
6:('{n} uppdatering tillgänglig.','{n} uppdateringar tillgängliga.'),
59:('{n} uppdatering','{n} uppdateringar'),
101:('{n} paket som inte behövs: {names}.','{n} paket som inte behövs: {names}.'),
102:('{n} fil, behåller 3 versioner per paket.','{n} filer, behåller 3 versioner per paket.'),
103:('Byggmapp för {n} avinstallerat paket.','Byggmappar för {n} avinstallerade paket.'),
106:('{n} oanvänd avbild: {names}.','{n} oanvända avbilder: {names}.'),
138:('{n} fel','{n} fel'),
243:('Tar även bort {n} paket: {names}.','Tar även bort {n} paket: {names}.'),
247:('{n} paket med ändrade filer: {names}.','{n} paket med ändrade filer: {names}.'),
252:('Installera om {n} paket?','Installera om {n} paket?'),
316:('1 oläst nyhet','{n} olästa nyheter'),
317:('{n} paket utan källa: {names}.','{n} paket utan källa: {names}.')}
rx=re.compile(r'\{\{[^{}]+\}\}|\{[^{}]+\}|%(?:\([^)]+\))?[\d.$+-]*[a-zA-Z]|https?://[^\s<>]+')
report={}
for k in ['system-manager','installer']:
 p=polib.pofile(str(o/(k+'-original.po')))
 d={int(l.split('|',1)[0]):l.split('|',1)[1].replace(r'\n','\n') for l in (o/(k+'-sv.tsv')).read_text().splitlines()}
 assert set(d)==set(range(len(p)))
 p.metadata.update({'Language':'sv','Plural-Forms':'nplurals=2; plural=(n != 1);','Content-Type':'text/plain; charset=UTF-8'})
 issues=[]
 for i,e in enumerate(p):
  if e.msgid_plural:
   e.msgstr_plural=dict(enumerate(plural[i]));ts=list(e.msgstr_plural.values());ss=[e.msgid,e.msgid_plural]
  else:e.msgstr=d[i];ts=[e.msgstr];ss=[e.msgid]
  e.flags=[f for f in e.flags if f!='fuzzy']
  for s,t in zip(ss,ts):
   if collections.Counter(rx.findall(s))!=collections.Counter(rx.findall(t)):issues.append((i,'tokens',s,t))
   if s.count('\n')!=t.count('\n'):issues.append((i,'newlines',s,t))
   if len(s)-len(s.rstrip('\n'))!=len(t)-len(t.rstrip('\n')):issues.append((i,'trailing newlines',s,t))
  if not e.translated():issues.append((i,'untranslated'))
 out=o/(k+'-sv.po');p.save(str(out))
 report[k]={'entries':len(p),'issues':issues}
 print(k,len(p),'issues',len(issues))
 for z in issues[:20]:print(z)
(o/'structural.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
