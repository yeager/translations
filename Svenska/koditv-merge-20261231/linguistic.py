import re,polib
from pathlib import Path
w=Path(__file__).resolve().parent.parent/'koditv-merge-work-20261231'
p=polib.POFile();p.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for i in [2,3]:
 s=(w/str(i)/'merged').read_text()
 for n,(sv,en) in enumerate(re.findall(r'locale === "sv"\s*\? "([^"]+)"\s*:\s*"([^"]+)"',s)):
  p.append(polib.POEntry(msgctxt=f'{i}:{n}',msgid=en,msgstr=sv))
s=(w/'5/merged').read_text()
for k,en,sv in re.findall(r'(\w+): "([^"]+)",',s.split('sv: {')[0]) if False else []:pass
en=['Language','News','Add-ons','Contribute','About','Store','Help','Download','Donate']
sv=['Språk','Nyheter','Tillägg','Bidra','Om Kodi','Butik','Hjälp','Hämta','Donera']
for a,b in zip(en,sv):p.append(polib.POEntry(msgid=a,msgstr=b))
p.save('catalog.po');Path('text.txt').write_text('\n'.join(e.msgstr for e in p)+'\n')
print(len(p))
