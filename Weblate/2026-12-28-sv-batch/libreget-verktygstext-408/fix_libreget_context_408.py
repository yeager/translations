import json,polib,pathlib
P=pathlib.Path
fix={
 'tools.catalog.img-dupes.desc':'Hitta bilder som sparats flera gånger, även om de har komprimerats om, ändrats i storlek eller beskurits. Sökningen omfattar mer än bara byteidentiska kopior.',
 'tools.catalog.ai-humanize.desc':'Skriv om text som låter AI-genererad så att den låter som om en människa har skrivit den, utan att ändra innehållet. Använder den valda AI:n.',
 'tools.catalog.pdf-repair.desc':'Återskapa en fil som inte går att öppna på grund av en trasig korsreferenstabell, en ofullständig hämtning eller skräp före filhuvudet.',
 'tools.catalog.sys-hosts.desc':'Blockera annons- och telemetridomäner i ett separat block utan att ändra dina befintliga rader.'
}
p=polib.pofile('libreget-current-proposals.po')
d=json.loads(P('libreget-current-proposals.json').read_text())
seen=set()
for e in p:
 if e.msgctxt not in fix:continue
 k=e.msgctxt;v=fix[k];e.msgstr=v;d[k]['sv']=v;seen.add(k)
assert seen==set(fix)
p.save('libreget-current-proposals.po')
P('libreget-current-proposals.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
