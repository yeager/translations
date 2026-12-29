import polib,json
p=polib.pofile('libreget-weblate-live-421.po')
fix={
'mascot.idle':'Klistra in en länk eller sök för att börja!|Vad ska vi hämta i dag?|Redo när du är!',
'mascot.detecting':'Hmm, låt mig kontrollera det här...|Analyserar länken...|Ett ögonblick...',
'mascot.detected':'Hittat! Redo när du är!|Jag hittade den! Kör vi?|Allt klart!',
'mascot.preparing':'Ordnar allt...|Snart klart...|Förbereder hämtningen...',
'mascot.search':'Det här hittade jag!|Ta en titt!|Kolla in det här!',
'mascot.error':'Hoppsan, något gick fel. Försöka igen?|Det fungerade inte. Ska vi försöka igen?|Hmm, något gick sönder...',
'mascot.complete':'Allt klart!|Hämtningen är klar!|Jag ordnade det åt dig!',
'mascot.amazed':'Wow, din första hämtning! 🎉|Där är den, din första!|Sparat! Välkommen ombord!',
'mascot.downloading':'Hämtar nu...|Jobbar på det!|Hämtar dina filer...',
'mascot.stalled':'Hmm, det tar en stund...|Håll ut, jag jobbar fortfarande...|Anslutningen verkar långsam...',
'mascot.queue':'Väntar i kön...|Ha tålamod, snart så...|Snart är det din tur!',
'tools.pinterest.unsave_confirm':'Ta bort dessa nålar från dina sparade objekt? Det går inte att ångra.',
'tools.pdfwrite.no_open_pw':'Lämna lösenordet för att öppna filen tomt om du bara vill begränsa behörigheterna.',
'tools.shred.ssd_warning':'Vid överskrivning på SSD eller med APFS/Btrfs kan gamla block finnas kvar. Använd fullständig diskkryptering.',
}
changes=[]; d=polib.POFile();d.metadata=p.metadata
for e in p:
 if e.msgctxt not in fix:continue
 new=fix[e.msgctxt]
 assert e.msgid.count('|')==new.count('|')
 changes.append({'context':e.msgctxt,'source':e.msgid,'before':e.msgstr,'after':new})
 e.msgstr=new;d.append(e)
assert len(changes)==len(fix)
p.save('libreget-weblate-443.po');d.save('libreget-delta-443.po')
json.dump(changes,open('libreget-review-443.json','w'),ensure_ascii=False,indent=2)
open('libreget-443-text.txt','w').write('\n'.join(c['after'] for c in changes)+'\n')
