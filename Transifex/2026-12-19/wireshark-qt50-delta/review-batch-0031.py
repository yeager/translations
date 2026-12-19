import json, requests
from pathlib import Path
D = Path(__file__).parent
rows = json.loads((D / 'batch-0031-current.json').read_text())
fixes = {
1502: {'other': 'Virtuell'},
1507: {'other': 'Externa fångstgränssnitt har inaktiverats.'},
1509: {'other': '<p>Lokala gränssnitt är inte tillgängliga eftersom ingen drivrutin för paketfångst är installerad.</p><p>Du kan åtgärda problemet genom att installera <a href="https://npcap.com/">Npcap</a>.</p>'},
1510: {'other': '<p>Lokala gränssnitt är inte tillgängliga eftersom drivrutinen för paketfångst inte är inläst.</p><p>Du kan åtgärda problemet genom att köra <pre>net start npcap</pre> om du har Npcap installerat. Kommandot måste köras som administratör.</p>'},
1511: {'other': '<p>Du saknar behörighet att fånga paket på lokala gränssnitt.</p><p>Du kan åtgärda problemet genom att <a href="file://%1">installera ChmodBPF</a>.</p>'},
1512: {'other': 'Du saknar behörighet att fånga paket på lokala gränssnitt.'},
1514: {'other': 'Gränssnitten är inte inlästa (på grund av en inställning). Gå till Fångst '},
1515: {'other': 'Starta paketfångst'},
1519: {'other': 'Inga gränssnitt visas. %1 gränssnitt är dolda.'},
1520: {'other': 'Strömmen med gränssnittsstatistik stoppades oväntat.'},
1522: {'other': 'Den här versionen saknar stöd för paketfångst.'},
1532: {'other': 'Den här versionen av Wireshark har byggts utan stöd för paketfångst.'},
1533: {'other': 'Sökväg till lokalt rör'},
1550: {'other': 'En blockkommentar avslutas inte.'},
}
T = next(x.split('=', 1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s = requests.Session(); s.headers.update({'Authorization': 'Bearer ' + T, 'Accept': 'application/vnd.api+json', 'Content-Type': 'application/vnd.api+json'})
base = 'https://rest.api.transifex.com/'; out=[]; writes=0
for row in rows:
 sid, tid = row['resource_string_id'], row['translation_id']
 r=s.get(base+'resource_strings/'+sid,timeout=45);r.raise_for_status()
 src=r.json()['data']['attributes'].get('strings') or {}
 if src != row['source']: raise RuntimeError(f"Source changed at {row['order']}")
 before=row['target']; wanted=fixes.get(row['order'],before)
 if wanted!=before:
  r=s.patch(base+'resource_translations/'+tid,json={'data':{'type':'resource_translations','id':tid,'attributes':{'strings':wanted}}},timeout=60);r.raise_for_status();writes+=1
 r=s.get(base+'resource_translations/'+tid,timeout=45);r.raise_for_status();target=r.json()['data']['attributes'].get('strings') or {}
 if target!=wanted:raise RuntimeError(f"Readback mismatch at {row['order']}: {target!r}")
 out.append({**row,'before':before,'target':target,'changed':before!=target,'reviewed':True,'transifex_reviewed_flag':False})
 print('verified',row['order'],flush=True)
(D/'batch-0031-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(out),'corrected':sum(x['changed'] for x in out),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
