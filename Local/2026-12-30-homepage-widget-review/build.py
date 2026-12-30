import csv
import json
from pathlib import Path
import sys
import difflib
import polib

root = Path(__file__).resolve().parent
repo = Path(sys.argv[1])
source = json.loads((repo / 'public/locales/en/common.json').read_text())
livefile = repo / 'public/locales/sv/common.json'
prior = root / 'baseline.sv.json'
sv = json.loads(prior.read_text())
changes = {
 'sonarr.wanted': ('Önskade', 'Wanted omfattar även poster som behöver uppgraderas.'),
 'radarr.wanted': ('Önskade', 'Önskade och saknade visas som separata värden.'),
 'scrutiny.passed': ('Godkända', 'Antal enheter med godkänd status.'),
 'scrutiny.failed': ('Underkända', 'Antal enheter med underkänd status.'),
 'scrutiny.unknown': ('Okända', 'Antal enheter med okänd status.'),
 'portainer.stopped': ('Stoppade', 'Antal stoppade containrar.'),
 'qbittorrent.complete': ('Färdiga', 'Antal färdighämtade torrentfiler.'),
 'transmission.leech': ('Ofullständiga', 'Antal torrentfiler som ännu inte hämtats klart.'),
 'transmission.seed': ('Färdiga', 'Widgeten räknar alla färdiga torrentfiler, inte bara aktiva uppladdningar.'),
 'jellyfin.episodes': ('Avsnitt', 'Samma term används för avsnitt i Emby.'),
}
def get(d, key):
    for part in key.split('.'):
        d = d[part]
    return d
catalog = polib.POFile()
catalog.metadata = {'Content-Type':'text/plain; charset=UTF-8','Language':'sv',
                    'Project-Id-Version':'Homepage','PO-Revision-Date':'2026-12-30 00:00+0000',
                    'Last-Translator':'AI-assisted local review','Language-Team':'Swedish',
                    'MIME-Version':'1.0','Content-Transfer-Encoding':'8bit'}
with (root/'changes.tsv').open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t');w.writerow(['key','english','previous','proposed','reason'])
    for key,(value,reason) in changes.items():
        old=get(sv,key); en=get(source,key)
        d=sv
        for part in key.split('.')[:-1]: d=d[part]
        d[key.split('.')[-1]]=value
        w.writerow([key,en,old,value,reason])
        catalog.append(polib.POEntry(msgctxt=key,msgid=en,msgstr=value))
catalog.save(str(root/'delta.po'))
text=json.dumps(sv,ensure_ascii=False,indent=2)+'\n'
(root/'common-sv.json').write_text(text)
(root/'review.patch').write_text(''.join(difflib.unified_diff(livefile.read_text().splitlines(True),text.splitlines(True),fromfile='a/public/locales/sv/common.json',tofile='b/public/locales/sv/common.json')))
print('Reviewed changes:',len(changes))
