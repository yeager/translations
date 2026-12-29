import sys,pathlib,polib,yaml,re,collections
P=pathlib.Path
sys.path.insert(0,'/tmp/helixscreen-source-review-20261229/scripts')
from translations.yaml_manager import canonical_text
p=polib.pofile('helixscreen-current-proposals.po')
data=yaml.safe_load(P('helixscreen-sv-current-draft.yml').read_text())
fix={
 '336':'Den begärda temperaturen {1} °C ligger utanför värmarens tillåtna intervall på {2}–{3} °C. Start-G-koden i skivningsprogrammet för ett varmare filament brukar begära en sådan temperatur.',
 '1542':'Det gick inte att öppna Klippers accelerometerflöde. Kontrollera att Klipper körs och försök sedan igen.',
 '5724':'Börtemperatur',
 '5999':'Värddatorn skickade inte rörelser till styrkortet i tid, vanligen för att den är överbelastad. Orsaken kan vara hög processor- eller växlingsminnesanvändning, ett långsamt SD-kort, instabil strömförsörjning eller en webbkameraström.',
 '6424':'Skrivaren kan inte överföra svepdata löpande till skärmen'
}
rx=re.compile(r'\{[^{}]*\}|%(?:\.\d+)?(?:zu|lu|[a-zA-Z])')
for e in p:
 if e.msgctxt not in fix:continue
 val=fix.pop(e.msgctxt)
 assert collections.Counter(rx.findall(e.msgid))==collections.Counter(rx.findall(val))
 assert e.msgid in data['translations']
 e.msgstr=val;data['translations'][e.msgid]=val
assert not fix
p.save('helixscreen-context-404.po')
P('helixscreen-context-404.yml').write_text(canonical_text(yaml.safe_dump(data,allow_unicode=True,sort_keys=False,width=1000000)))
assert yaml.safe_load(P('helixscreen-context-404.yml').read_text())==data
