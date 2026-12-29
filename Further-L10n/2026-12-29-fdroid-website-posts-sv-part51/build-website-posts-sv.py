import polib
from pathlib import Path
p=polib.pofile('website-posts-en.po')
v={}
for f in sorted(Path('.').glob('website-posts-sv-part*.tsv')):
 for line in f.read_text().splitlines():
  i,s=line.split('|',1)
  assert int(i) not in v
  v[int(i)]=s.replace('§',chr(96)).replace('↵',chr(10))
for i,s in v.items():p[i].msgstr=s
for i in [15,16,31,57,73,75,91]:
 if i not in v:p[i].msgstr=p[i].msgid
p[39].msgstr=p[39].msgid.replace('"Latest" screen','Vyn ”Senaste”').replace('"Categories" screen','Vyn ”Kategorier”').replace('"Nearby" screen','Vyn ”I närheten”').replace('"Updates" screen','Vyn ”Uppdateringar”').replace('App details screen (with screenshots)','Appdetaljer med skärmbilder').replace('App details screen (without screenshots)','Appdetaljer utan skärmbilder')
for i,caption in [(59,'Mobilbutik som erbjuder appar och uppdateringar'),(63,'DroidT:s F-Droid-förråd'),(65,'Wifi-antenn utanför butiken'),(67,'Ett kubanskt barn tittar igenom en utskrift av tillgängliga appar'),(70,'En skärmbild av DroidT:s appkategorier'),(78,'En kuban delar appar med Zapya')]:
 import re
 p[i].msgstr=re.sub(r'\*[^*\n]+\*',lambda m:'*'+caption+'*',p[i].msgid)
p[99].msgstr=p[99].msgid
for a,b in [('Tibetan','Tibetanska'),('Spanish','Spanska'),('Persian','Persiska'),('Ukrainian','Ukrainska'),('Japanese','Japanska'),('Chinese','Kinesiska')]:
 p[99].msgstr=p[99].msgstr.replace('!['+a+']','!['+b+']')
# Preserve markup and command output, and translate their human-readable labels.
p[101].msgstr=p[101].msgid
for a,b in {
 'optional arguments:':'valfria argument:',
 '比一般情况输出更多的信息':'visa mer information än vanligt',
 '仅输出警告和出错信息':'visa endast varningar och fel',
 '在密钥存储中创建资源库签名密钥':'skapa en signeringsnyckel för förrådet i nyckellagret',
 '创建缺少的主干元数据文件':'skapa metadatafiler som saknas',
 '从资源库中删除没有元数据的 APK 和 OBB':'ta bort APK- och OBB-filer utan metadata från förrådet',
 '报告编译数据状态':'rapportera status för byggdata',
 '需更新事项的互动提示。':'fråga interaktivt om uppdateringar',
 '对超过像素大小上限的全部图标进行尺寸调整，然后退出':'ändra storlek på alla ikoner som överskrider den maximala pixelstorleken och avsluta'
}.items():p[101].msgstr=p[101].msgstr.replace(a,b)
for i in [57,73,75,91,122,171,175,176,181,191,1223]:
 p[i].msgstr=p[i].msgid
for e in p:
 if e.msgstr:
  import re
  lead=re.match(r"^ +",e.msgid)
  if lead: e.msgstr=lead.group()+e.msgstr.lstrip(" ")
  e.msgstr=e.msgstr.rstrip(chr(10))+chr(10)*(len(e.msgid)-len(e.msgid.rstrip(chr(10))))
p.save('website-posts-sv.po')
q=polib.POFile();q.metadata=p.metadata
q.extend(e for e in p if e.msgstr)
q.save('website-posts-sv-qa.po')
print(len(p.translated_entries()),'/',len(p))
