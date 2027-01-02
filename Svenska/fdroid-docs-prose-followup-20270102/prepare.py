from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-docs.sv.po'))
replacements={
162:[('Den här antifunktionen visas därför bara för appar','Den här antifunktionen används därför bara för appar')],
174:[('Vanligast är appar som använder','Vanligast är att appar använder')],
194:[('Exempel på när den inte skulle användas är något av ovanstående','Antifunktionen skulle exempelvis inte användas för något av ovanstående'),('Aktivering bör då också kräva informerat samtycke, med en integritetspolicy liknande den som krävs enligt GDPR, och så långt som möjligt undvika insamling av personuppgifter (PII).','Aktivering bör då också kräva informerat samtycke och en integritetspolicy i likhet med den som krävs enligt GDPR. Insamling av personuppgifter (PII) bör undvikas så långt som möjligt.')],
245:[('Precis som för alla verktygen','Precis som för de andra verktygen')],
265:[('den senaste tillgängliga byggda och signerade versionen av varje paket','den senaste tillgängliga versionen av varje paket som har byggts och signerats')],
268:[('följer en mycket liknande modell','följer en liknande modell'),('Signeringsnyckeln är det avgörande sättet att säkert identifiera ett F-Droid-förråd.','Signeringsnyckeln är avgörande för att säkert identifiera ett F-Droid-förråd.')],
271:[('en enkel persondator','en enkel dator')],
276:[('Ingen fjärråtkomst, till exempel SSH eller VNC, ska vara installerad eller konfigurerad.','Programvara för fjärråtkomst, till exempel SSH eller VNC, ska varken installeras eller konfigureras.')],
279:[('blockera alla kärnmoduler som rör nätverk','spärra alla kärnmoduler som rör nätverk')],
287:[('För en nätansluten dator döljer det datorns fysiska plats för nätverksobservatörer om all nätverkstrafik och fjärråtkomst tvingas gå via Tor.','För en nätansluten dator kan den fysiska platsen döljas för nätverksobservatörer genom att låta all nätverkstrafik och fjärråtkomst gå via Tor.')],
}
changes=[]
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for i,rs in replacements.items():
 e=po[i]; before=e.msgstr
 for a,b in rs:
  assert a in e.msgstr,(i,a)
  e.msgstr=e.msgstr.replace(a,b)
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=before,after=e.msgstr))
 f.append(polib.POEntry(msgid=e.msgid,msgstr=e.msgstr,msgctxt=e.msgctxt))
f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
