import json,re,collections
from pathlib import Path
b=Path(__file__).parent;o=b/'rotorflight-ui-483';o.mkdir(exist_ok=True)
base=Path('/tmp/translations-weblate-20261228/Weblate/2026-12-28-sv-batch/rotorflight-overrides-403/rotorflight-sv-current-draft.json')
native=json.loads(base.read_text())
rows=[json.loads(l) for l in (b/'aligned-candidates-468/rotorflight--rotorflight-configurator.jsonl').open()]
source={r['context']:r['source'][0] for r in rows}
fix={
'checkForConfiguratorUnstableVersions':'Visa uppdateringsmeddelanden för instabila versioner av konfigurationsverktyget',
'configuratorDevelopmentNotice':'Du använder en <b>utvecklingsversion</b> av <b>Rotorflight Configurator</b>.<br>Överväg att använda en stabil version om du saknar ett bra skäl att använda en utvecklingsversion.',
'configuratorUpdateNotice':'Du använder en föråldrad version av <b>Rotorflight Configurator</b>.<br>$t(configuratorUpdateHelp.message)',
'infoVersions':'Körs – OS: <strong>{{operatingSystem}}</strong>, konfigurationsverktyg: <strong>{{configuratorVersion}}</strong>',
'defaultChangelogHead':'Konfigurationsverktyg – ändringslogg',
'defaultDocumentation':'Dokumentation för Rotorflight finns i versionsinformationen och på webbplatsen.<br /><br />',
'defaultDocumentation3':'Versionsinformationen för den fasta programvaran finns på GitHubs <a href="https://github.com/rotorflight/rotorflight-firmware/releases" target="_blank" rel="noopener noreferrer">sida för utgåvor</a>.',
'cliClearOutputHistoryBtn':'Rensa historiken för utdata',
'failsafeChannelFallbackSettingsTitle':'Reservinställningar för kanaler',
'osdTextStatMinLinkQuality':'Lägsta länkkvalitet',
'osdDescStatMinLinkQuality':"Lägsta värdet för den alternativa indikatorn för 'länkkvalitet', baserad på bildrutor som gått förlorade",
'osdWarningTextLinkQuality':'Länkkvalitet',
'osdWarningLinkQuality':'Varnar när länkkvaliteten understiger det inställda larmvärdet',
'receiverButtonBind':'Bind mottagare',
'cordovaWebviewTroubleshootingMsg':'Du måste uppdatera enhetens webbvy för att använda konfigurationsverktyget.',
'cordovaExitAppMessage':'Vill du verkligen stänga konfigurationsverktyget?'
}
pat=re.compile(r'\$t\([^)]+\)|{{[^{}]+}}|\$\d+|</?\w+\b[^>]*>')
changes=[]
for k,t in fix.items():
 old=native[k]['message']
 assert collections.Counter(pat.findall(old))==collections.Counter(pat.findall(t)),(k,pat.findall(old),pat.findall(t))
 if t!=old:
  native[k]['message']=t;changes.append(dict(key=k,source=source[k],before=old,after=t))
for k,old in [(k,v['message']) for k,v in native.items()]:
 if k=='configuratorUpdateHelp':
  t=old.replace('föräldrad','föråldrad').replace('konfiguratören','konfigurationsverktyget')
  if t!=old:
   native[k]['message']=t;changes.append(dict(key=k,source=source[k],before=old,after=t))
(o/'rotorflight-sv.json').write_text(json.dumps(native,ensure_ascii=False,indent=2)+'\n')
(o/'source.json').write_text(json.dumps(source,ensure_ascii=False,indent=2)+'\n')
(o/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print(len(native),len(changes))
