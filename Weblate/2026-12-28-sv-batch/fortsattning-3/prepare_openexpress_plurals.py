import pathlib,polib,json,re,collections
D=pathlib.Path(__file__).parent
src=polib.pofile(str(D/'live-sources/openexpress/openexpress/source.po'))
forms={
58:'{count} filerna höll fortfarande på att skrivas av enheten och finns inte i säkerhetskopian. Koppla från och återanslut enheten och gör sedan säkerhetskopian på nytt.',
81:'Skrev {names} till enheten. De installeras när enheten kopplas från.',
82:'Skrev uppdateringarna av {names} till enheten. De installeras när enheten kopplas från.',
87:'Connect IQ-applistan på enheten (OUT.BIN) har {count} poster som inte går att läsa. Inget ändrades, så att ingen app försvinner ur listan.',
131:'Ofullständiga filer kan ha lämnats på enheten: {paths}.',
156:'{count} appar flyttade',
159:'{count} positioner skulle ändras ({kinds}):'}
out=polib.POFile();out.metadata=polib.pofile(str(D/'openexpress-manual.po')).metadata
singles=dict(x.split('|',1) for x in (D/'openexpress-manual.tsv').read_text().splitlines())
for i,plural in forms.items():
 e=src[i];sing=singles[str(i)]
 if i==58:plural=plural.replace('{count} filerna','{count} filer')
 pat=r'\{[^{}]+\}'
 for a,b in [(e.msgid,sing),(e.msgid_plural,plural)]:assert collections.Counter(re.findall(pat,a))==collections.Counter(re.findall(pat,b)),i
 out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgid_plural=e.msgid_plural,msgstr_plural={0:sing,1:plural},flags=[f for f in e.flags if f!='fuzzy']))
out.save(str(D/'openexpress-plurals.po'))
