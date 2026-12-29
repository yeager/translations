import pathlib,polib,json,re,collections
b=pathlib.Path(__file__).parent;o=b/'hosty-505'
en=polib.pofile(str(o/'en-source'));p=polib.pofile(str(o/'sv-source'))
key=lambda e:(e.msgctxt,e.msgid,e.msgid_plural)
assert list(map(key,en))==list(map(key,p))
d={int(l.split('|',1)[0]):l.split('|',1)[1].replace(r'\n','\n') for l in (o/'sv.tsv').read_text().splitlines()}
assert set(d)==set(range(len(p)))
plural={
20:('{count} server körs','{count} servrar körs'),
132:('{count} moddfil','{count} moddfiler'),
254:('{count} spelare','{count} spelare'),
366:('{count} objekt','{count} objekt'),
376:('{count} säkerhetskopia','{count} säkerhetskopior'),
438:('{count} uppdatering tillgänglig','{count} uppdateringar tillgängliga'),
456:('{count} uppdatering tillämpades.','{count} uppdateringar tillämpades.'),
457:('{count} misslyckades.','{count} misslyckades.'),
459:('{count} uppdatering hoppades över eftersom beroendena hanteras av ett moddpaket.','{count} uppdateringar hoppades över eftersom beroendena hanteras av ett moddpaket.'),
472:('{count} fristående uppdatering hoppades över eftersom beroendena hanteras av ett moddpaket.','{count} fristående uppdateringar hoppades över eftersom beroendena hanteras av ett moddpaket.'),
771:('Det här kontot kan inte skapa fler än {count} tunnel. Du kan höja gränsen här: {url}','Det här kontot kan inte skapa fler än {count} tunnlar. Du kan höja gränsen här: {url}'),
804:('Tog bort {count} tunnel för port {port}.','Tog bort {count} tunnlar för port {port}.'),
831:('{count} kompatibel fil uppdaterades.','{count} kompatibla filer uppdaterades.'),
832:('{count} inkompatibel fil inaktiverades.','{count} inkompatibla filer inaktiverades.'),
833:('En kompatibel uppdatering misslyckades: {count}.','Kompatibla uppdateringar som misslyckades: {count}.'),
837:('Tog bort {count} inaktiverad fil.','Tog bort {count} inaktiverade filer.')}
rx=re.compile(r'\{[^{}]*\}|%(?:\([^)]+\))?[\d.$+-]*[a-zA-Z]|https?://[^\s]+')
issues=[]
for i,e in enumerate(p):
 t=d[i];t=e.msgid if t=='=' else t
 if e.msgid_plural:
  e.msgstr_plural=dict(enumerate(plural[i]));ts=list(e.msgstr_plural.values());ss=[e.msgid,e.msgid_plural]
 else:e.msgstr=t;ts=[t];ss=[e.msgid]
 e.flags=[f for f in e.flags if f!='fuzzy']
 for s,t in zip(ss,ts):
  if collections.Counter(rx.findall(s))!=collections.Counter(rx.findall(t)):issues.append((i,'tokens',s,t))
  if s.count('\n')!=t.count('\n'):issues.append((i,'newlines',s,t))
  if len(s)-len(s.lstrip())!=len(t)-len(t.lstrip()) or len(s)-len(s.rstrip())!=len(t)-len(t.rstrip()):issues.append((i,'boundary',s,t))
p.metadata.update({'Language':'sv','Plural-Forms':'nplurals=2; plural=(n != 1);','Content-Type':'text/plain; charset=UTF-8'})
p.save(str(o/'sv.po'));(o/'structural.json').write_text(json.dumps(issues,ensure_ascii=False,indent=2))
print('entries',len(p),'issues',len(issues))
for x in issues:print(x)
