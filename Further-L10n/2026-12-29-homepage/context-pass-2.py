from pathlib import Path
import csv
import json

root = Path(__file__).resolve().parent
path = root / 'proposed/public/locales/sv/common.json'
data = json.loads(path.read_text())
fixes = {
    'common.days': 'd', 'common.hours': 'h', 'common.minutes': 'min',
    'glances.days': ' d,', 'glances.hours': ' h', 'uptimekuma.m': 'min',
    'resources.uptime': 'UPP', 'unifi.up': 'UPP', 'unifi.down': 'NERE',
    'glances.uptime': 'UPP', 'fritzbox.maxDown': 'Max nedladdning',
    'fritzbox.maxUp': 'Max uppladdning', 'fritzbox.connectionStatusConnected': 'Ansluten',
    'caddy.upstreams': 'Uppströmsservrar', 'changedetectionio.diffsDetected': 'Skillnader upptäckta',
    'pihole.queries': 'DNS-förfrågningar', 'adguard.queries': 'DNS-förfrågningar',
    'technitium.totalQueries': 'DNS-förfrågningar', 'prowlarr.numberOfQueries': 'Förfrågningar',
    'prowlarr.numberOfFailQueries': 'Misslyckade förfrågningar',
    'sonarr.wanted': 'Saknade', 'radarr.wanted': 'Saknade', 'lidarr.wanted': 'Saknade',
    'readarr.wanted': 'Saknade', 'medusa.wanted': 'Saknade',
    'mylar.wanted': 'Saknade', 'sportarr.wanted': 'Önskade',
    'tdarr.saved': 'Sparat', 'mikrotik.numberOfLeases': 'DHCP-tilldelningar',
    'peanut.low_battery': 'Låg batterinivå', 'homebridge.available_update': 'System',
    'homeassistant.lights_on': 'Tända lampor', 'homeassistant.switches_on': 'Aktiva strömbrytare',
    'azuredevops.result': 'Resultat', 'booklore.finished': 'Färdiglästa',
    'bookorbit.finished': 'Färdiglästa', 'stash.oCount': 'O-antal',
    'swagdashboard.proxied': 'Via proxy', 'crowdsec.bans': 'Bannlysta',
    'beszel.agent': 'Agent', 'argocd.healthy': 'Fungerar',
    'docker.healthy': 'Fungerar', 'docker.unhealthy': 'Fungerar inte',
    'unifi_drive.healthy': 'Fungerar', 'unifi_drive.degraded': 'Nedsatt funktion',
    'argocd.degraded': 'Nedsatt funktion', 'komodo.unhealthy': 'Fungerar inte',
    'maintainerr.reclaimable': 'Utrymme som kan frigöras',
    'maintainerr.movieReclaimable': 'Filmutrymme som kan frigöras',
    'maintainerr.showReclaimable': 'Serieutrymme som kan frigöras',
    'glances.read': 'Läsning', 'glances.write': 'Skrivning',
    'strelaysrv.dataRelayed': 'Vidarebefordrade data',
    'coinmarketcap.1hour': '1 timme', 'common.months': 'mån',
}
changes = []
for key, value in fixes.items():
    node = data
    parts = key.split('.')
    for part in parts[:-1]:
        node = node[part]
    old = node[parts[-1]]
    if old != value:
        changes.append((key, old, value))
        node[parts[-1]] = value
if changes:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    with (root / 'context-pass-2.tsv').open('w', newline='') as handle:
        writer = csv.writer(handle, delimiter='\t')
        writer.writerow(['key', 'previous', 'revised'])
        writer.writerows(changes)
print(len(changes), 'corrections')
