import xml.etree.ElementTree as ET,polib,json
from pathlib import Path
p=Path(__file__).resolve().parent
tree=ET.parse(p/'live.tbx')
root=tree.getroot()
ns='{http://www.w3.org/XML/1998/namespace}'
entries=root.findall('.//termEntry')
sv=[
 'datamängd','dokumentation','binärdistribution','källdistribution','webbgränssnitt','webbgränssnitt',
 'byggt distributionspaket','handledningar','paketering','kravfil','handledning','Donera','Sponsra',
 'underhållare','isolering','modul i ren Python','Python Software Foundation','paketindex','medarbetare',
 '2FA','versionsvillkor','underhållare','betrodda publicerare','organisation','distributionspaket',
 'webbgränssnitt','Handledningar','kravspecifikation','källkodsarkiv','PyPA','användargränssnitt',
 'underhållare','GIL','GitHub Actions','namnrymd','Requires-Python','källdistribution','applikation',
 'pull-förfrågningar','sponsor','webbgränssnitt','klassificerare','diskussion','kasta (ett undantag)','guide','UI',
 'tilläggsmodul','Python Packaging Authority','användarvillkor','betrodd publicerare','|PyPUG|',
 'förråd','Språkinställningen uppdaterad','PKG-INFO','modul','diskussioner','underhållare','återställningskoder',
 'Wheel','byggt distributionspaket','importpaket'
]
assert len(entries)==len(sv)==61
out=polib.POFile();out.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
terms=[]
for i,(e,t) in enumerate(zip(entries,sv)):
 en=e.find(f"./langSet[@{ns}lang='en']/tig/term").text
 flags=e.attrib.get('weblate-flags','')
 locked='read-only' in flags
 terms.append({'index':i,'source':en,'target':t,'context':e.attrib.get('id',''),'source_flags':flags,'source_read_only':locked})
 out.append(polib.POEntry(msgctxt=str(i),msgid=en,msgstr=t))
 if not locked:e.find(f"./langSet[@{ns}lang='sv']/tig/term").text=t
out.save(str(p/'review.po'))
(p/'proposed-terms.json').write_text(json.dumps(terms,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(sv)+'\n')
tree.write(p/'review.tbx',encoding='utf-8',xml_declaration=True)
