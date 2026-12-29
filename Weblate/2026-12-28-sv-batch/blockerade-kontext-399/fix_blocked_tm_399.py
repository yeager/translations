import polib,pathlib
P=pathlib.Path
fixes={
 'openhangar-upstream-current-draft.po':{'Your full name':'Ditt fullständiga namn','Page Not Found':'Sidan hittades inte','Choose a date':'Välj ett datum'},
 'openhangar-web-actual-context-draft.po':{'Your full name':'Ditt fullständiga namn','Page Not Found':'Sidan hittades inte','Choose a date':'Välj ett datum'},
 'rotorflight-format-checked-fuzzy.po':{'Copy to clipboard':'Kopiera till urklipp'},
 'meadow-format-checked-fuzzy.po':{'Show keyboard shortcuts':'Visa kortkommandon'},
}
for name,changes in fixes.items():
 p=polib.pofile(name);seen=set()
 for e in p:
  if e.msgid in changes:e.msgstr=changes[e.msgid];seen.add(e.msgid)
 assert seen==set(changes),(name,seen)
 p.save(name)
p=P('yumaplayer-manual.tsv');lines=p.read_text().splitlines()
assert any(x.startswith('1971|') for x in lines)
p.write_text('\n'.join('1971|E-postadress eller användarnamn' if x.startswith('1971|') else x for x in lines)+'\n')
