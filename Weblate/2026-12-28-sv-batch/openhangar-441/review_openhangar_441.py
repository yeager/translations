import polib,json
p=polib.pofile('openhangar-weblate-430.po')
fix={
'Encrypted backups of the database and uploaded documents, stored on the host volume.':'Krypterade säkerhetskopior av databasen och uppladdade dokument, lagrade på värdens volym.',
'Custom permission overrides for individual aircraft. Leave at role defaults unless a specific override is needed.':'Anpassade behörigheter för enskilda flygplan. Behåll rollens standardbehörigheter om ingen särskild avvikelse behövs.',
'Choose a new password. Your two-factor authentication will be cleared and you can re-enable it from your profile.':'Välj ett nytt lösenord. Din tvåfaktorautentisering återställs och du kan aktivera den igen i din profil.',
'The link forces a password change and clears any existing two-factor authentication. It can only be used once.':'Länken kräver ett lösenordsbyte och återställer eventuell tvåfaktorautentisering. Den kan bara användas en gång.',
'Remove this EASA source node? Synced documents will also be deleted.':'Ta bort den här källnoden för EASA? Synkroniserade dokument kommer också att raderas.',
'No flight hours logged in the selected period — per-hour figures cannot be computed yet.':'Inga flygtimmar har registrerats under den valda perioden. Värden per timme kan därför inte beräknas ännu.',
'Backup created (%(filename)s). Upgrade triggered — the service will restart shortly.':'Säkerhetskopia skapad (%(filename)s). Uppgraderingen har startats och tjänsten startar snart om.',
'No successful backup yet despite daily scheduling — check the container logs':'Ingen säkerhetskopiering har lyckats ännu trots daglig schemaläggning. Kontrollera containerloggarna.',
'Pilot names are stored as free-text crew entries — they do not need matching user accounts. Counter continuity is checked with per-row warnings, never hard errors.':'Pilotnamn lagras som fritext i besättningsposterna och behöver inte motsvara användarkonton. Räknarnas kontinuitet kontrolleras med varningar per rad och leder aldrig till blockerande fel.',
'Cannot confirm: this renter does not have a valid rental authorization for this aircraft.':'Kan inte bekräfta: hyrestagaren har ingen giltig hyresbehörighet för det här flygplanet.',
"Minimums are never changed on the day of a flight — revise them ahead of time, not as a reaction to today's weather or how you feel.":'Minimivärden ändras aldrig på flygdagen. Se över dem i förväg och undvik att ändra dem som en reaktion på dagens väder eller hur du känner dig.',
'Delete this logbook entry and its aircraft log entry? This cannot be undone.':'Radera den här loggboksposten och dess post i flygplanets loggbok? Åtgärden kan inte ångras.',
'Expenses and flights dated before this are never billed. Defaults to today the first time owners are saved.':'Utgifter och flygningar före det här datumet faktureras aldrig. Första gången ägarna sparas är dagens datum standardvärdet.',
'These fields fill in the %(form)s blocks that cannot be derived from the aircraft, its components, or its maintenance items. Block 4/5 and Appendices B/C are generated automatically from the maintenance items themselves.':'Dessa fält fyller i de delar av %(form)s som inte kan härledas från flygplanet, dess komponenter eller underhållsposter. Block 4/5 och bilagorna B/C skapas automatiskt från underhållsposterna.',
"No saved PDF for revision '%(number)s' — it was never downloaded while current.":"Ingen sparad PDF för revision ”%(number)s”. Den laddades aldrig ned medan revisionen var aktuell.",
}
changes=[]
for e in p:
 if e.msgid in fix:
  changes.append({'source':e.msgid,'before':e.msgstr,'after':fix[e.msgid]}); e.msgstr=fix[e.msgid]
assert len(changes)==len(fix),(len(changes),len(fix))
p.save('openhangar-weblate-441.po')
json.dump(changes,open('openhangar-review-441.json','w'),ensure_ascii=False,indent=2)
open('openhangar-441-text.txt','w').write('\n'.join(c['after'] for c in changes)+'\n')
