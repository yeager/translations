import json, pathlib, polib
root = pathlib.Path('/home/yeager/Dokument/ChatGPT/l10n/translations-backup/Hosted-Weblate/2026-12-22-turris-foris-js')
source = {
'Timeout error occurred.': 'Begäran tog för lång tid.',
'Increase value. Hint: Hold to increase faster.': 'Öka värdet. Tips: Håll knappen intryckt för att öka snabbare.',
'Decrease value. Hint: Hold to decrease faster.': 'Minska värdet. Tips: Håll knappen intryckt för att minska snabbare.',
'Sort ascending': 'Sortera stigande',
'Sort descending': 'Sortera fallande',
'Pagination navigation bar': 'Sidnavigering',
'Select rows per page': 'Välj antal rader per sida',
'802.11n/ac/ax/be mode': '802.11n/ac/ax/be-läge',
'Disable Management Frame Protection': 'Inaktivera skydd av hanteringsramar',
'In case you have trouble connecting to WiFi Access Point, try disabling Management Frame Protection.': 'Om du har problem att ansluta till en Wi-Fi-åtkomstpunkt kan du prova att inaktivera skyddet av hanteringsramar.',
'Show QR code': 'Visa QR-kod',
'Password must not contain more than 63 symbols': 'Lösenordet får innehålla högst 63 tecken',
'802.11ac - 80+80 MHz wide channel': '802.11ac – kanalbredd 80+80 MHz',
'802.11ax - 20 MHz wide channel': '802.11ax – kanalbredd 20 MHz',
'802.11ax - 40 MHz wide channel': '802.11ax – kanalbredd 40 MHz',
'802.11ax - 80 MHz wide channel': '802.11ax – kanalbredd 80 MHz',
'802.11ax - 80+80 MHz wide channel': '802.11ax – kanalbredd 80+80 MHz',
'802.11ax - 160 MHz wide channel': '802.11ax – kanalbredd 160 MHz',
'802.11be - 20 MHz wide channel': '802.11be – kanalbredd 20 MHz',
'802.11be - 40 MHz wide channel': '802.11be – kanalbredd 40 MHz',
'802.11be - 80 MHz wide channel': '802.11be – kanalbredd 80 MHz',
'802.11be - 160 MHz wide channel': '802.11be – kanalbredd 160 MHz',
'802.11be - 320 MHz wide channel': '802.11be – kanalbredd 320 MHz',
'WPA3 with WPA2 as fallback (default)': 'WPA3 med WPA2 som reserv (standard)',
'WPA2/3 pre-shared key, that is required to connect to the network.': 'WPA2/3-nyckeln som krävs för att ansluta till nätverket.',
'If set, network is not visible when scanning for available networks.': 'När det här är aktiverat visas nätverket inte vid sökning efter tillgängliga nätverk.',
'The 2.4 GHz band is more widely supported by clients, but tends to have more interference. The 5 GHz band is a newer standard and may not be supported by all your devices. It usually has less interference, but the signal does not carry so well indoors. The 6 GHz band is an even newer standard and is currently supported only by a limited set of devices. As it is not widely used now, it has only very little interference.': '2,4 GHz-bandet stöds av fler klienter, men är oftare utsatt för störningar. 5 GHz-bandet är nyare och stöds kanske inte av alla enheter. Det har oftast färre störningar, men signalen når inte lika bra inomhus. 6 GHz-bandet är ännu nyare och stöds för närvarande bara av ett begränsat antal enheter. Eftersom det inte används så mycket ännu förekommer väldigt få störningar.',
"Change this to adjust 802.11n/ac/ax/be mode of operation. Wider channels can yield higher throughput but can cause more interference in the network. If you don't know what to choose, use the default option.": 'Ändra det här för att justera driftläget för 802.11n/ac/ax/be. Bredare kanaler kan ge högre datahastighet men också orsaka mer störningar i nätverket. Välj standardalternativet om du är osäker.',
"Enables Wi-Fi for guests, which is separated from LAN network. Devices connected to this network are allowed to access the internet, but aren't allowed to access other devices and the configuration interface of the router. Parameters of the guest network can be set in the Guest network tab.": 'Aktiverar ett gästnätverk för Wi-Fi, separat från det lokala nätverket (LAN). Enheter som ansluts till gästnätverket kan använda internet, men inte nå andra enheter eller routerns konfigurationsgränssnitt. Du kan ställa in gästnätverket under fliken Gästnätverk.',
'The WPA3 standard is the new most secure encryption method that is suggested to be used with any device that supports it. The older devices without WPA3 support require older WPA2. If you experience issues with connecting older devices, try to enable WPA2. The 6 GHz band supports only WPA3.': 'WPA3 är den nyaste och säkraste krypteringsmetoden och rekommenderas för enheter som stöder den. Äldre enheter som inte stöder WPA3 behöver WPA2. Aktivera WPA2 om det inte går att ansluta äldre enheter. 6 GHz-bandet stöder bara WPA3.',
'Changes you made may not be saved. Are you sure you want to leave?': 'Ändringarna kanske inte har sparats. Vill du lämna sidan ändå?',
'An error occurred while fetching data.': 'Det gick inte att hämta data.',
'This is not a valid IPv4 address.': 'Ogiltig IPv4-adress.',
'This is not a valid IPv6 address.': 'Ogiltig IPv6-adress.',
'This is not a valid IPv6 prefix.': 'Ogiltigt IPv6-prefix.',
'This is not a valid hostname.': 'Ogiltigt värdnamn.',
'This is not a valid DUID.': 'Ogiltig DUID.',
'This is not a valid MAC address.': 'Ogiltig MAC-adress.',
"Doesn't contain a list of emails separated by commas.": 'Ange e-postadresser i en kommaavgränsad lista.',
}
full = polib.pofile(str(root/'foris-js-sv-before.po'))
changed=[]
for e in full:
 if e.obsolete: continue
 if e.msgid in source:
  e.msgstr=source[e.msgid]
  e.flags=[f for f in e.flags if f!='fuzzy']
  changed.append(e)
missing=set(source)-{e.msgid for e in changed}
extra={e.msgid for e in full if not e.obsolete and (not e.msgstr or 'fuzzy' in e.flags)}-set(source)
if missing or extra or len(changed)!=39: raise SystemExit(f'entry mismatch: changed={len(changed)} missing={missing} unresolved_not_mapped={extra}')
full.save(str(root/'foris-js-sv-reviewed.po'))
delta=polib.POFile(); delta.metadata=full.metadata.copy(); delta.header=full.header
for e in changed: delta.append(e)
delta.save(str(root/'foris-js-sv-delta.po'))
(root/'foris-js-sv-reviewed.json').write_text(json.dumps({e.msgid:e.msgstr for e in changed},ensure_ascii=False,indent=2)+'\n')
print('changed',len(changed),'full entries',len(full),'untranslated',sum(1 for e in full if not e.obsolete and not e.msgstr),'fuzzy',sum(1 for e in full if not e.obsolete and 'fuzzy' in e.flags))
