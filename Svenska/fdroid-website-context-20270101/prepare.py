from pathlib import Path
import json,polib
r=Path(__file__).parent
a=json.loads((r/'english.json').read_text());b=json.loads((r/'original.json').read_text())
fix={
('permissions','permdesc_bindCarrierMessagingService'):'Tillåter att innehavaren ansluter till gränssnittet på högsta nivån i en operatörs meddelandetjänst. Vanliga appar bör aldrig behöva detta.',
('permissions','permdesc_bindCarrierServices'):'Tillåter att innehavaren ansluter till operatörstjänster. Vanliga appar bör aldrig behöva detta.',
('permissions','permdesc_bindConditionProviderService'):'Tillåter att innehavaren ansluter till gränssnittet på högsta nivån i en villkorsleverantörstjänst. Vanliga appar bör aldrig behöva detta.',
('permissions','permdesc_bindDreamService'):'Tillåter att innehavaren ansluter till gränssnittet på högsta nivån i en skärmsläckartjänst. Vanliga appar bör aldrig behöva detta.',
('permissions','permdesc_bindNotificationListenerService'):'Tillåter att innehavaren ansluter till gränssnittet på högsta nivån i en tjänst som lyssnar efter aviseringar. Vanliga appar bör aldrig behöva detta.',
('permissions','permlab_bindCarrierMessagingService'):'ansluta till en operatörs meddelandetjänst',
('permissions','permlab_bindCarrierServices'):'ansluta till operatörstjänster',
('permissions','permlab_bindDreamService'):'ansluta till en skärmsläckartjänst',
('permissions','permlab_bindNotificationListenerService'):'ansluta till en tjänst som lyssnar efter aviseringar',
}
k=('package','version_info')
fix[k]=b[k[0]][k[1]].replace('{{ package_version}}','{{ package_version }}')
changes=[];p=polib.POFile();p.metadata={'Project-Id-Version':'F-Droid website','Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for (sec,k),v in fix.items():
 old=b[sec][k];assert old!=v and k in a[sec]
 changes.append(dict(section=sec,key=k,source=a[sec][k],before=old,after=v))
 b[sec][k]=v
 p.append(polib.POEntry(msgctxt=sec+'.'+k,msgid=a[sec][k],msgstr=v))
(r/'submitted.json').write_text(json.dumps(b,ensure_ascii=False,indent=4)+'\n')
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
p.save(str(r/'focused.po'))
(r/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
