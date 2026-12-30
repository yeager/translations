from pathlib import Path
import polib
r=Path(__file__).parent
base=r.parent
en=(base/'main-readme.md').read_text().splitlines()
sv=(base/'README.sv.proposed.md').read_text().splitlines()
pairs=[
('NLP and AI-powered subtitle segmentation','Segmentering av undertexter med NLP och AI'),
('Subtitle segmentation with configurable length limits','Segmentering av undertexter med inställbara längdgränser'),
('Detailed logging with progress resumption','Detaljerad loggning och möjlighet att återuppta arbetet'),
("Model searchbox with API auto-fetch — search and filter from your provider's full model list","Sök och filtrera bland leverantörens modeller, som hämtas automatiskt via API"),
]
p=polib.POFile();p.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for a,b in pairs:
 assert any(a in l for l in en) and any(b in l for l in sv)
 p.append(polib.POEntry(msgid=a,msgstr=b))
p.save(str(r/'delta.po'))
(r/'text.txt').write_text('\n'.join(e.msgstr for e in p))
