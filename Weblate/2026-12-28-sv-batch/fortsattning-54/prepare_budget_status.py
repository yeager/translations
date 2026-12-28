import polib
p=polib.pofile('budget-current2.po');n={a:(b,c) for a,b,c in (s.split('|') for s in open('budget-status-nouns.tsv').read().splitlines())}
verbs={'deleted successfully':'har tagits bort','deleted':'har tagits bort','removed':'har tagits bort','updated successfully':'har uppdaterats','updated':'har uppdaterats','created successfully':'har skapats','created':'har skapats','saved successfully':'har sparats','connected successfully':'har anslutits','reordered successfully':'har fått ändrad ordning'}
out=polib.POFile();out.metadata=p.metadata
for e in p:
 if e.translated() or e.msgid_plural:continue
 a,_,v=e.msgid.rpartition(' ')
 t=None
 for suffix,verb in verbs.items():
  if e.msgid.endswith(' '+suffix):
   noun=e.msgid[:-len(suffix)-1]
   if noun in n:t=n[noun][0]+' '+verb
 if e.msgid.endswith(' not found'):
  noun=e.msgid[:-10]
  if noun in n:t=n[noun][0]+' hittades inte'
 if e.msgid.endswith(' is required'):
  noun=e.msgid[:-12]
  if noun in n:t=n[noun][0]+' måste anges'
 if t:out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t));print(e.msgid,'=>',t)
out.save('budget-status.po');print('count',len(out))
