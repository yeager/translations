import json,pathlib,collections
b=pathlib.Path(__file__).parent
out=b/'handoff-493';out.mkdir(exist_ok=True)
status=json.loads((b/'status-live-484.json').read_text())
permissions=json.loads((b/'component-permissions-437.json').read_text())
artifacts={
'helixscreen/helixscreen':('helixscreen-reviewed-500.po','Språket kan inte skapas med nuvarande behörighet.'),
'darktable/darktable-ui':('darktable-user-491/darktable-sv-merged.po','Kontakta komponentansvarig. Språkfiltret tillåter endast franska.'),
'abstract-play/gameslib-results':('abstract-language-475/gameslib-results.jsonl','Komponenten var låst vid kontrollen.'),
'libreget/frontend':('libreget-followup-490/libreget-sv.json','Komponenten kräver kontakt med ansvarig.'),
'yumaplayer/yumaplayer':('yumaplayer-language-476/yumaplayer-sv.xml','Komponenten var låst vid kontrollen.'),
'openhangar/openhangar':('openhangar-followup-488/openhangar-sv.po','Komponenten kräver kontakt med ansvarig.'),
'meadowboard/web':('meadow-language-479/meadowboard-sv.json','Komponenten var låst vid kontrollen.'),
'rotorflight/rotorflight-configurator':('rotorflight-ui-483/rotorflight-sv.json','Komponenten var låst vid kontrollen.'),
'pokemon-studio/pokemon-studio':('pokemon-language-477/pokemon-studio-sv.po','Komponenten var låst vid kontrollen.')}
for k,(p,_) in artifacts.items():
 assert (b/p).exists(),(k,p)
 assert status[k]['http']==404
active={k:v for k,v in status.items() if v['http']==200}
summary={'snapshot':'status-live-484.json','active_components':len(active),'inactive_components':len(artifacts),'total_strings':sum(v['total'] for v in active.values()),'translated_strings':sum(v['translated'] for v in active.values()),'fuzzy':sum(v['fuzzy'] for v in active.values()),'failing_checks':sum(v['failing_checks'] for v in active.values()),'active':active,'pending':{k:{'artifact':p,'reason':reason,'last_create_http':403,'latest_read_http':404,'settings_at_437':permissions[k]} for k,(p,reason) in artifacts.items()}}
(out/'status.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
lines=['# Svensk Weblate – överlämning','',
'Status för aktiva komponenter bygger på API-uttaget i status-live-484.json. Senare enskilda rättningar har återlästs separat. Antal strängar visar Weblates status och garanterar inte språklig kvalitet. Kontrollerna omfattade hela tillgängliga underlag där verktygen stödjer formatet. Den manuella granskningen har främst riktats mot riskfall och identifierade avvikelser.',
'',f"{len(active)} aktiva komponenter, {summary['translated_strings']} av {summary['total_strings']} strängar översatta, {summary['fuzzy']} fuzzy och {summary['failing_checks']} kontrollvarningar vid uttaget. Varningarna omfattar även oförändrade facktermer och pluralformer. Sex OmniGet-källvärden var tomma och lämnades tomma efter källkontroll.",
'','## Svenska saknas','',
'Skapande nekades med HTTP 403 vid tidigare försök. Senaste läskontrollen gav 404. Be ansvarig aktivera svenska eller ge behörighet. Kontrollera aktuella källor innan import. Filerna är lokala arbetsunderlag med varierande manuell granskningsgrad. För kataloger behöver även ändringarna i respektive uppföljning beaktas.',
'','| Komponent | Orsak vid kontroll | Lokalt underlag |','|---|---|---|']
for k,(p,reason) in artifacts.items():lines.append(f'| {k} | {reason} | `{p}` |')
lines+=['','## Import efter aktivering','',
'Hämta aktuell fil från Weblate och matcha källtext, kontext och pluralform. Bevara platshållare och tekniska kontrollvärden. Granska arbetskopians ändringar före import. Importera sekventiellt, respektera Retry-After vid HTTP 429 och återläs resultatet. För darktable är den sammanslagna filen baserad på användarens tidigare granskade fil. Den är inte importerad.',
'','Gameplane är undantaget på användarens begäran.']
(out/'README.md').write_text('\n'.join(lines)+'\n')
print(json.dumps({k:v for k,v in summary.items() if k not in ('active','pending')},indent=2))
