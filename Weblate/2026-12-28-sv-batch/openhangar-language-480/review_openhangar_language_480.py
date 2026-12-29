import json,re,polib
from pathlib import Path
b=Path(__file__).parent;o=b/'openhangar-language-480';o.mkdir(exist_ok=True)
rows=[json.loads(l) for l in (b/'aligned-candidates-468/openhangar--openhangar.jsonl').open()]
po=polib.pofile(str(b/'openhangar-context-468.po'))
assert len(po)==len(rows)
for e,r in zip(po,rows):
 assert e.msgid==r['source'][0],(e.msgid,r['source'])
 if isinstance(r['candidate'],dict):e.msgstr_plural={int(k):v for k,v in r['candidate'].items()}
 else:e.msgstr=r['candidate']
fix={
37:'Avgångsflygplats krävs.',
39:'Namnet på piloten (besättningsmedlem 1) krävs.',
40:'Avgångstiden måste vara en giltig UTC-tid (HH:MM).',
41:'Ankomsttiden måste vara en giltig UTC-tid (HH:MM).',
42:'Antalet passagerare måste vara ett icke-negativt heltal.',
43:'Återstående bränslemängd måste vara ett icke-negativt tal.',
47:'Förfallodatum krävs för kalenderbaserade påminnelser.',
50:'Motortimmar vid förfall krävs för timbaserade påminnelser.',
51:'Motortimmar vid förfall måste vara ett positivt tal.',
53:"Underhållsposten '%(name)s' sparades.",
71:'En åtgärdsanteckning krävs.',
86:'Din hangar i överblick.',
123:'OpenHangar är ett självhostat verktyg med öppen källkod för piloter, flygplansägare som driver verksamhet och flygklubbar. Här samlas loggböcker, underhållspåminnelser och översikter.',
131:'Utformat för flygplansägares och flygklubbars arbetsflöden, utan funktioner du aldrig använder.',
143:'Uppskattad tid till nästa underhållsåtgärd',
145:'Kostnadsuppföljning med omvandling mellan liter och gallon',
147:'100-timmarstillsyn om 2 dagar',
150:'Redo att lyfta?',
152:'Ännu inte implementerat',
155:'Din hangar är klar. Logga in för att kontrollera flygplanets status, granska underhållsposter och registrera din nästa flygning.',
157:'Färgkodad översikt över varje flygplan.',
160:'Alla flygningar, timmar och kostnader på ett ställe.',
162:'Körs på din egen utrustning. Dina data förblir dina.',
170:'Har tidräknare för flygning',
171:'Lufthastighetsaktiverad Hobbs-mätare',
172:'Förskjutning för flygtidsräknaren',
185:'Tid vid installation',187:'Datum för demontering',
190:'Visa listan över tekniska anmärkningar',
198:'Propellrar',199:'Demonterad',214:'förfaller snart',
227:'Delningslänkar',239:'Välj åtkomstnivå för den här länken. Alla med webbadressen kan se sidan utan att logga in.',
242:'lägger till förfallodatum, Hobbs-värden, senaste flygningar och dokument',
244:'Välj ett flygplan för att registrera en flygning.',
249:'Ange den sexsiffriga koden från autentiseringsappen för att fortsätta.',
255:'Första konfigurationen',257:'Det här är ägarens eller administratörens konto för OpenHangar-installationen.',
261:'och ange sedan den sexsiffriga koden för att bekräfta.',
264:'Hoppa över tills vidare',265:'Säkerhetskopiering',266:'Skapa en säkerhetskopia nu?',
267:'Säkerhetskopiera nu',275:'Skapa första säkerhetskopian',
309:'Dra och släpp en fil här',311:'Döljs som standard och visas endast för ägare. Använd för försäkringsbevis, värderingsrapporter med mera.',
320:'Kostnad per flygtimme',328:'Hela perioden',329:'Ta bort den här utgiften?',
333:'Lägg till första utgiften',335:'Flygsträcka',337:'Flygtidsräknare',
342:'Besättning',343:'Befälhavare (PIC)',345:'Andra besättningsmedlemmen',346:'Avgång',
357:'Flygningstyp och passagerare',358:'Flygningstyp',373:'Typ',
382:'Komponenttimmar',389:'Rapporterad av',390:'Rapporterad',
394:'Post',395:'Förfaller',401:'Förfallodatum / rapporterad',
405:'aktuella motortimmar',413:'Motortimmar vid service',
414:'Verkstad, reservdelsnummer, tekniker etc.',
415:'Spara servicepost',416:'Redigera underhållspost',417:'Lägg till underhållspost',
424:'Avgång UTC',429:'Enpilot S/E',430:'Enpilot M/E',432:'Driftförhållanden (timmar)',
436:'Dubbelkommando',441:'Äldst först',443:'Personlig flyglogg, endast synlig för dig',
447:'Enpilot',457:'Ta bort den här loggboksposten?',464:'Skrivskyddad vy',
471:'Delad skrivskyddad vy',473:'Lista över tekniska anmärkningar',
480:'Åtgärdsanteckning',482:'Beskriv vad som gjordes för att åtgärda anmärkningen, vem som gjorde det och när.',
486:'Ytterligare uppgifter, förhållanden när felet observerades etc.',
494:'Konfigurera först gränserna för vikt och balans.',
495:'Ett giltigt datum krävs.',499:'Beräkningen av vikt och balans har sparats.',500:'Beräkningen av vikt och balans har tagits bort.',
504:'Lösenordet har uppdaterats.',524:'Flottkalender',531:'Fre',534:'Väntande',
538:'Behörighet och medicinskt intyg',541:'Väntande bokningar',542:'Start',543:'Slut',546:'Inga väntande bokningar.',
548:'Vikt och balans',549:'Konfigurera gränsområde',553:'Ta bort den här beräkningen av vikt och balans?',
556:'Gränsområdet för vikt och balans är ännu inte konfigurerat.',558:'Inga kommande bokningar.',
559:'Välj ett flygplan för att beräkna vikt och balans.',560:'Välj ett flygplan för att göra en bokning.',
561:'Inga flygplan har ännu konfigurerats för vikt och balans.',562:'Tillbaka till flottan',
565:'Gränser för tillåten vikt och balans',567:'Tomviktens momentarm',569:'Främre tyngdpunktsgräns',570:'Bakre tyngdpunktsgräns',
571:'Enhet för bränslemängd',575:'t.ex. brandvägg, vingens framkant',
577:'Polygon för tillåtet område',579:'Momentarm',582:'Laststationer',
608:'Tillåtet tyngdpunktsområde',611:'Beräkningar av vikt och balans',
616:'Inga beräkningar av vikt och balans har registrerats ännu.',618:'Min profil',620:'Visningsnamn',624:'Nytt lösenord',
640:'Öppna inbjudningar',642:'Lägg till bokning',644:'Väntande godkännanden',647:'Redigera bokning',
651:'Flygningens syfte, kommentarer etc.',665:'Du har bjudits in att gå med som',
673:'Åtkomst till flygplan',682:'Inga väntande inbjudningar.',684:'lämna tomt för ingen',
702:'Funktionsbehörigheter',707:'Användaren har ingen åtkomst till flygplan konfigurerad. Ge åtkomst i användarlistan först.',
713:'Du kan inte ändra dina egna funktionsbehörigheter.',
734:'Välj ett alternativ.',737:'Ogiltig driftmodell.',753:'Delat ägande',755:'Flygklubb',
762:'Ange 0 om du bara vill ha pilotens loggbok tills vidare.',
763:'Jag planerar att hyra ut flygplanet till andra.',764:'Vad heter din flygklubb?',
771:'Bjud in dina medägare',
772:'Lägg till dina medägare här. Vi skapar en säker länk för varje person så att de kan skapa ett konto. Du kan lägga till fler senare.',
776:'Du är snart klar!',782:'Uthyrning',783:'Uthyrningsflygningar aktiverade',787:'Planerat antal flygplan',
788:'Uthyrning eller utlåning till andra',
792:'Inbjudningslänkar är giltiga i 7 dagar. Om en e-postadress anges och SMTP är konfigurerat skickas länken automatiskt.',
797:'Logga dina egna flygningar utan funktioner för flygplans- eller flottahantering.',
798:'Äg och hantera ett eller flera flygplan. Uthyrning till andra är frivilligt.',
799:'Äg flygplan tillsammans med andra. Varje medägare får ett eget konto med delad åtkomst.',
800:'Medlemsbaserad flygklubb med delad flotta och klubbens namn som profilering.',
801:'Utbildningsorganisation med delad flotta och skolans namn som profilering.',
805:'Ingen krypteringsnyckel har angetts – säkerhetskopiorna är okrypterade.',
808:'Aktuell',812:'Försäkringen löper ut',817:'Lagringsutrymme för uppladdningar',826:'Löper ut %(date)s',
831:'Formatet stöds inte. Ladda upp en .csv- eller .xlsx-fil.',
834:'Den tillfälliga filen hittades inte. Ladda upp filen igen.',
836:'Överhoppade rader: %(detail)s',841:'Överhoppad',842:'Ingående saldo',
856:'Om loggboksfilen inte täcker hela historiken anger du sammanlagda flygtimmar före filens början. Lämna tomt om filen innehåller hela historiken.',
859:'Tid med flera piloter',864:'Mottagen dubbelkommando-tid',
865:'Ange timmar som decimaltal (t.ex. 1.5) eller HH:MM (t.ex. 1:30).',
873:'I nästa steg granskar du hur varje kolumn i filen kopplas till loggbokens fält. Kopplingen sparas så att framtida importer i samma format känns igen automatiskt.',
880:'Lösenordet har återställts. Du kan nu logga in.',
883:"Klientorganisationen '%(name)s' har skapats. Dela den här inbjudningslänken med ägaren: %(url)s",
894:'Det här är en installation för en enda klientorganisation. Du kan lägga till en andra för att köra flera oberoende användare eller organisationer på samma instans.',
915:'Länken visas bara en gång. Kopiera och dela den med klientorganisationens ägare utanför systemet, till exempel via telefon eller ett säkert meddelande.',
920:'Välj minst en GPS-loggfil.',921:'%(fn)s: filen är för stor (gränsen är 20 MB).',
930:'Spår',931:'Blocktidens början (UTC)',932:'Blocktidens slut (UTC)',
937:'Flygspår',938:'Inga GPS-spår har sparats för det här flygplanet ännu.',
951:'Endast på marken',970:'Fyll i flygplanstypens ICAO-beteckningar i efterhand',
972:'Fyll i uppgifterna i efterhand nu? Alla matchande loggboksposter uppdateras.',
973:'Fyll i i efterhand',984:'Flygplanets fabrikat / modell',
1000:'Pilotroll krävs för flygningar med andra flygplan.',
1048:'Kontot är tillfälligt låst efter för många misslyckade försök. Försök igen om %(minutes)s minuter.',
1056:'✈️ Första distansflygningen registrerad – gratulerar!',
1060:'Avmarkera för flygplan med enbart varvräknare. Flygtiden beräknas från motortiden minus en fast förskjutning.',
1061:'Dras från motortiden för att beräkna flygtiden.',
1064:'UL91 (blyfri flygbensin)',
1069:'Behörighet, medicinskt intyg och personliga milstolpar',1070:'Personliga milstolpar',
1072:'Första ensamflygningen',1083:'Dokumentsynkronisering',1086:'små bokstäver, siffror, bindestreck',
1088:'Stäm av dokument',1090:'Stäm av',1097:'Format för standardsökväg:',
1118:'Aktuell landningserfarenhet',1119:'Landningar (90 d)',
1121:'Passagerarbehörighetens aktualitet löper ut',
1127:'Installerat STC har lagts till.',1128:'Installerat STC har tagits bort.',
1140:'Uppfyllt',1141:'Ej tillämpligt',1150:'Typcertifikatinnehavare / Typ / Modell',
1155:'Installerade STC',1158:'Typcertifikatinnehavare',1170:'Typnamn',
1175:'Ej tillämpligt',1178:'Datum för kravuppfyllelse',1179:'Ange när status är ”Uppfyllt”.',
1184:'Kan inte spara eftersom ingen klientorganisation är kopplad.',
1185:'Aviseringsinställningarna har sparats.',1190:'Bokning bekräftad',1191:'Bokning avbruten',
1192:'Ny bokningsförfrågan',1193:'Underhåll förfaller snart',1197:'SEP-behörigheten löper ut',
1226:'E-postleveransstatus',
}
def placeholders(s):return sorted(re.findall(r'%\([^)]+\)[#0 +\-\d.]*[a-zA-Z]|(?<!%)%(?:\d+\$)?[sdif]',s))
changes=[]
for i,new in sorted(fix.items()):
 e=po[i];old=e.msgstr
 assert not e.msgid_plural,(i,e.msgid_plural)
 assert placeholders(old)==placeholders(new),(i,old,new)
 if old!=new:
  e.msgstr=new;changes.append(dict(index=i,source=e.msgid,before=old,after=new))
# Normalize the unambiguous noun for aircraft, preserving case.
forms={'flygmaskinernas':'flygplanens','flygmaskinens':'flygplanets','flygmaskinens':'flygplanets','flygmaskinerna':'flygplanen','flygmaskiner':'flygplan','flygmaskins':'flygplans','flygmaskin':'flygplan'}
rx=re.compile('|'.join(sorted(forms,key=len,reverse=True)),re.I)
def norm(s):
 return rx.sub(lambda m:forms[m.group().lower()].capitalize() if m.group()[0].isupper() else forms[m.group().lower()],s)
for i,e in enumerate(po):
 if e.msgid_plural:
  before=dict(e.msgstr_plural);after={k:norm(v) for k,v in before.items()}
  if before!=after:e.msgstr_plural=after;changes.append(dict(index=i,source=e.msgid,before=before,after=after))
 else:
  old=e.msgstr;new=norm(old)
  if old!=new:e.msgstr=new;changes.append(dict(index=i,source=e.msgid,before=old,after=new))
po.save(str(o/'openhangar-sv.po'))
(o/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print(len(po),len(changes))
