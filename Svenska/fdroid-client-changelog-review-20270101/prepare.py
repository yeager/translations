from pathlib import Path
import json,zipfile,polib
r=Path(__file__).parent
a=json.loads((r/'english.json').read_text());b=json.loads((r/'swedish.json').read_text())
fix={
'changelogs/1008000.txt':[
('Åtgärda sökfältsinställningen','Åtgärda inställningen med skjutreglage'),
('spara växlingsrepo','spara växlingsförrådet')],
'changelogs/1008001.txt':[
('stoppa meddelanden från okända källor','undvika frågor om installation från okända källor'),
('sökningen är avmarkerad','sökningen rensas')],
'changelogs/1006051.txt':[('Problem med fast knappstorlek','Åtgärdade problem med knapparnas storlek')],
'changelogs/1019051.txt':[('Långtryck för att kopiera länkar, behörigheter och versioner','Långtryck för att kopiera länkar, behörigheter och versioner i appinformationen')],
'changelogs/1022050.txt':[('Experimentell uppackning av arkiverade appar','Experimentellt stöd för att återställa arkiverade appar')],
'changelogs/1000010.txt':[('Installera medier, OTA-, ZIP-filer med mera','Stöd för installation av mediefiler, OTA- och ZIP-filer med mera')],
'changelogs/1000000.txt':[('installation av media, OTA, ZIP-, etc. filer','installation av mediefiler, OTA- och ZIP-filer med mera'),('ett repo','ett förråd')],
}
changes=[];f=polib.POFile();f.metadata={'Project-Id-Version':'F-Droid client changelogs','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','MIME-Version':'1.0','PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review','Language-Team':'Swedish'}
for k,edits in fix.items():
 old=b[k]
 for x,y in edits:
  assert x in b[k],(k,x)
  b[k]=b[k].replace(x,y)
 changes.append(dict(file=k,source=a[k],before=old,after=b[k]))
 f.append(polib.POEntry(msgctxt=k,msgid=a[k],msgstr=b[k]))
(r/'submitted.json').write_text(json.dumps(b,ensure_ascii=False,indent=2)+'\n')
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
with zipfile.ZipFile(r/'submitted.zip','w',zipfile.ZIP_DEFLATED) as z:
 for k,v in b.items():z.writestr(k,v.encode())
f.save(str(r/'focused.po'))
(r/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
