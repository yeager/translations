import json,re,polib
from pathlib import Path
# Common interface labels reviewed in their LibreGet key contexts below.
allowed={
'About':'Om','Tools':'Verktyg','Search':'Sök','Working…':'Arbetar…',
'Format':'Format','Categories':'Kategorier','Results':'Resultat',
'See all':'Visa alla','Windows':'Windows','macOS':'macOS','Linux':'Linux',
'Runs on':'Körs på','Beta':'Beta','{{count}} tools':'{{count}} verktyg',
'Nothing found':'Inget hittades','YouTube':'YouTube','PDF':'PDF','System':'System',
'Automation':'Automatisering','Documents':'Dokument','Images':'Bilder','Files':'Filer',
'Downloads':'Hämtningar','Audio':'Ljud','Music':'Musik','Bilibili':'Bilibili','Games':'Spel',
'Download video':'Hämta video','Thumbnails':'Miniatyrbilder','Subtitles':'Undertexter',
'Convert':'Konvertera','Auto captions':'Automatiska undertexter','Merge':'Sammanfoga',
'Transcribe':'Transkribera','SponsorBlock':'SponsorBlock','Duplicates':'Dubbletter',
'Keep awake':'Håll vaken','Dictation':'Diktering','Messages':'Meddelanden',
'Install':'Installera','Installing…':'Installerar …','Original':'Original',
'Apply':'Verkställ','Restore':'Återställ','Appearance':'Utseende','Theme':'Tema',
'Installed':'Installerad','Remove':'Ta bort','Advanced':'Avancerat','Done':'Klart',
'Failed':'Misslyckades','Update':'Uppdatera','Download':'Hämta','Downloading…':'Hämtar …',
'Refresh':'Uppdatera','Choose…':'Välj …','file':'fil','Output folder':'Utdatamapp',
'failed':'misslyckades','Show in folder':'Visa i mapp','Open':'Öppna','Play':'Spela',
'Save':'Spara','Copy':'Kopiera','Copied':'Kopierat','Engine':'Motor','Model':'Modell',
'Language':'Språk','Voice':'Röst','Speed':'Hastighet','Text':'Text','Provider':'Leverantör',
'Context':'Sammanhang','Open settings':'Öppna inställningar','Server':'Server',
'Translate':'Översätt','Video':'Video','Service':'Tjänst','By day':'Per dag','Show':'Visa',
'pages':'sidor','Page':'Sida','Size':'Storlek','Folders':'Mappar','Minimum size':'Minsta storlek',
'No duplicates found.':'Inga dubbletter hittades.'
}
rows=json.load(open('libreget-cross-context-candidates.json'))
accepted=[];other=[]
for x in rows:
 s=x['source'];k=x['key']
 # Restrict to standard controls and category names in the tools UI.
 scope=k.startswith(('nav.','command_palette.','tools.'))
 if scope and allowed.get(s)==x['candidate'] and sorted(re.findall(r'\{\{[^{}]+\}\}',s))==sorted(re.findall(r'\{\{[^{}]+\}\}',x['candidate'])):
  accepted.append(x)
 else:other.append(x)
json.dump(accepted,open('libreget-shared-reviewed.json','w'),ensure_ascii=False,indent=2)
json.dump(other,open('libreget-shared-pending.json','w'),ensure_ascii=False,indent=2)
p=polib.POFile();p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for x in accepted:p.append(polib.POEntry(msgctxt=x['key'],msgid=x['source'],msgstr=x['candidate']))
p.save('libreget-shared-reviewed.po')
print('reviewed',len(accepted),'pending',len(other))
