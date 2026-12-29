import json,re,collections
from pathlib import Path
base=Path(__file__).parent
src=base/'rotorflight-current-alignment'
out=base/'rotorflight-safety-review-20261229'
out.mkdir(exist_ok=True)
q={r['key']:r for r in json.loads((src/'current-review-queue.json').read_text())}
fix={
'SetupDummy':'',
'CipherDummy':''
}
fix={
'EepromFailed':'Flygkontrollern kunde inte spara inställningarna (skrivningen till EEPROM misslyckades, till exempel för att motoraktiveringen är på). Inställningarna gäller fram till nästa omstart men är inte sparade. Avaktivera motorn och tryck på Spara igen.',
'BusServos':'Bussservon (F.BUS / S.BUS ut) är aktiverade. Guiden ställer bara in PWM-servoutgångarna. Ställ in bussservona på fliken Servon.',
'GovIntro':'Här väljer du hur flygkontrollern driver motorn. Välj varvtalsregulatorns läge, hur gasbrytaren ska fungera med det och sedan rotorvarvtalet för varje PID-profil. Ramper och förstärkningar ställs in senare på flikarna Governor och Profiles.',
'GovRpmOk':'Varvtalssignalen är inställd med en varvtalssensor eller dubbelriktad DShot.',
'GovRpmMissing':'Den här varvtalsregulatorn behöver en snabb varvtalssignal från en varvtalssensor eller dubbelriktad DShot-telemetri. Seriell ESC-telemetri är för långsam. Utan signalen går det inte att aktivera motorn. Välj DShot 300 i steget Motor & ESC (DShot 150 saknar dubbelriktad DShot) och slå på telemetrin på fliken Motors, installera en varvtalssensor eller välj ett läge utan reglering av rotorvarvtalet.',
'SensorsIntro':'Ange först hur flygkontrollern är monterad, så att gyrot vet åt vilket håll framåt är. Ta av rotorbladen och låt dem vara av tills du kommer till steget Finish. Låt servona vara urkopplade tills guiden säger att de ska anslutas.',
'SensorsNoAcc':'Den här flygkontrollern saknar accelerometer och kan därför inte själv hitta sin orientering. Ställ i stället in kortets orientering på fliken Configuration.',
'SensorsAccText':'Ställ helikoptern på landställen på ett plant underlag och håll den stilla.',
'SensorsAlignTitle':'Hitta kortets orientering',
'SensorsAlignText':'Ställ helikoptern vågrätt, tryck på knappen och lyft sedan stjärten minst 20°. Flygkontrollern räknar ut hur den är monterad.',
'SensorsAlignValues':'Nu: roll $1°, nick $2°, gir $3°',
'ReceiverIntro':'Ange var mottagaren är ansluten och vilket protokoll den använder. Kontrollera sedan att varje spak och brytare ger rätt signal. Slå på radiosändaren. På en helikopter styr kollektivspaken inte gasen. Motorn slås på och av med en gasbrytare (med gasstopp) på en egen kanal.',
'ThrottleRangeTitle':'Gasbrytare',
'ThrottleRangeText':'På en helikopter styrs gasen med en brytare, inte med kollektivspaken. I det ena läget är motorn avstängd (gasstopp), i det andra får fartreglaget full gas. Avläget måste ligga under flygkontrollerns 0 %-punkt, annars tolkar den det som att motorn går och vägrar aktivera den. Tryck på Mät, för gasbrytaren genom alla lägen och tryck sedan på Använd. Punkten för 0 % hamnar strax ovanför avläget och full gas strax nedanför påläget.',
'ThrottleSwitchWarning':'När motorn har aktiverats ger gasbrytarens påläge fartreglaget full gas och motorn startar. Aktivera aldrig motorn på arbetsbänken med huvudrotorbladen monterade. Medan guiden är öppen kan flygkontrollern inte aktivera motorn, så brytaren startar den inte här.',
'ThrottleSwitchWarningTitle':'Huvudrotorbladen ska vara av',
'SwashIntro':'Ange hur styrskivans servon är placerade och hur stjärten drivs.',
'ServoTypeIntro':'Ställ in mittpulsen och ramfrekvensen som servona är avsedda för. En för hög ramfrekvens kan bränna sönder ett servo.',
'ServoTypeDisconnect':'Låt servona vara urkopplade. Efter omstart får de den här ramfrekvensen när du ansluter dem.',
'ServosIntro':'Varje servo hålls i mittläget. Kontrollera att det rör sig åt rätt håll och justera sedan mittläget så att servoarmen står vinkelrätt.',
'ServosTipArms':'Montera servoarmarna så nära 90° mot stötstängerna som splinesen tillåter.',
'ServosTipDirection':'Tryck på Move up. Armen ska röra sig uppåt mot styrskivan.',
'ServosTipCentre':'Justera mittläget tills armen står exakt vinkelrätt.',
'ServosFarWarning':'Mittläget ligger långt från servots normala mittläge. Flytta i stället armen ett steg på splinesen, annars förlorar servot rörelseutrymme åt ena hållet.',
'DirectionIntro':'Spakarna styr nu styrskivan direkt, utan gyrot. För varje spak och kontrollera att styrskivan följer med.',
'DirectionIntroGyro':'För varje spak och kontrollera att styrskivan följer med. Den här versionen av den fasta programvaran saknar genomkoppling av mixern, så gyrot påverkar också rörelsen. Håll helikoptern stilla på arbetsbänken.',
'DirectionSafety':'Rotorbladen ska vara av. Servona rör sig när du för spakarna.',
'DirectionServoNote':'Om styrskivan lutar när den ska höjas, eller höjs när den ska luta, går ett servo åt fel håll. Gå tillbaka till Servo direction & center.',
'LevelIntro':'Styrskivan hålls nu vid 0° på alla axlar och varje servoarm står vinkelrätt.',
'PitchIntro':'Kalibrera styrskivan så att rotorbladens faktiska bladvinkel motsvarar den som flygkontrollern begär. PID-standardvärdena förutsätter detta. Du behöver en bladvinkelmätare.',
'MainMotorWarning':'Motorn kommer faktiskt att gå, upp till $1 %. Ta av huvudrotorbladen och håll fast helikoptern. Håll händerna borta från rotorhuvudet och dreven.',
'TailMotorIntro':'Stjärten drivs av en motor. Guiden kör den med motorstyrningen för att kontrollera riktningen och hitta tomgången. Den går bara medan du håller ned knappen eller i högst 15 sekunder på tomgång.',
'TailMotorWarning':'Stjärtmotorn kommer faktiskt att gå, upp till $1 %. Ta av stjärnrotorbladen eller håll fast helikoptern med händerna borta från stjärten.',
'ThrottleSafety':'Rotorbladen ska vara av. Frikoppla också pinjongdrevet eller håll fast helikoptern. Ett fartreglage som inte går in i kalibreringsläget kan köra motorn med full gas.',
'ThrottleLinkFailedRange':'Det uppmätta området passar inte fartreglaget. Pulsen för 0 % måste vara 900–1900 µs och spannet 600–1500 µs. Mät mottagaren igen.',
'ThrottleLinkFailedFc':'Flygkontrollern behöll inte gasområdet. Fartreglaget ändrades inte.',
'ThrottleLinkFailedSave':'Flygkontrollern bekräftade inte att inställningarna sparats. Fartreglaget ändrades inte.',
'ThrottleLinkFailedEscNoAnswer':'Fartreglaget bekräftade inte gasområdet. Flygkontrollern har det. Kontrollera fartreglaget innan du försöker igen.',
'ThrottleLinkFailedEsc':'Fartreglaget behöll inte gasområdet. Flygkontrollern har det.',
'GyroIntro':'Kontrollera att gyrot korrigerar åt rätt håll. Spakarna styr åter stabilisatorn och styrskivan reagerar på rörelser.',
'GyroHow':'Håll helikoptern i huvudaxeln och gör en kort, snabb rörelse. Se åt vilket håll styrskivan rycker till. Den återgår långsamt av sig själv.',
'GyroText_roll':'Rolla helikoptern snabbt åt höger. Styrskivan ska luta åt vänster och motverka rörelsen.',
'GyroText_pitch':'Tippa nosen snabbt nedåt. Styrskivan ska luta bakåt och motverka rörelsen.',
'GyroText_yaw':'Vrid nosen snabbt åt höger. Stjärtsläden ska röra sig som när girspaken fördes åt vänster.',
'GyroWrong':'Gyrot korrigerar åt fel håll. Om spakarna rör styrskivan åt rätt håll är kortets orientering fel. Ställ in den på nytt före flygning.',
'FinishPitchValue':'Kollektiv ±$1°, cyklisk ±$2°',
'FinishNoArm':'ARM är ännu inte tilldelat en brytare, så motorn kan inte aktiveras. Gå tillbaka till Mode switches.',
'FinishNextGovernor':'Ställ in rotorvarvtal, uppvarvning och gasgränser på flikarna Governor och Profiles.',
'FinishNextProfiles':'Kontrollera att PID-profilen och styrhastigheterna passar helikoptern.',
'FinishDone':'Inställningarna har sparats. Montera rotorbladen och gör en försiktig första hovring.'
}
fix.update({'GovMode_LIMIT': 'Ingen varvtalsregulator. Gasen går till fartreglaget och hålls mellan inställd tomgång, minsta och högsta gas.', 'GovMode_DIRECT': 'Flygkontrollern sköter långsam uppvarvning och återhämtning efter autorotation. Fartreglagets regulator eller en gaskurva håller rotorvarvtalet.', 'GovMode_ELECTRIC': 'Full varvtalsreglering för elmotor. Flygkontrollern håller rotorvarvtalet. Kräver en snabb varvtalssignal.', 'GovMode_NITRO': 'Full varvtalsreglering för förbränningsmotor. Flygkontrollern håller rotorvarvtalet. Kräver en snabb varvtalssignal.', 'GovMode_PASSTHROUGH': 'Gasen går till fartreglaget. Flygkontrollern sköter långsam uppvarvning och autorotation.', 'GovMode_STANDARD': 'Full varvtalsreglering. Flygkontrollern håller rotorvarvtalet, precis som en regulator i fartreglaget. Kräver en snabb varvtalssignal.', 'GovMode_MODE1': 'Som STANDARD, men kollektiv- och cyklisk styrning höjer gasen i förväg när belastningen ökar. Kräver en snabb varvtalssignal.', 'GovMode_MODE2': 'Som MODE1, med kompensation även för sjunkande batterispänning. Kräver en snabb varvtalssignal och snabb spänningsmätning.', 'GovType_NORMAL': 'Gasen driver motorn tills rotorvarvtalet har uppnåtts, sedan tar regulatorn över. Passar en gasbrytare med av- och påläge.', 'GovType_SWITCH': 'Under överlämningspunkten driver gasen motorn direkt. Ovanför den arbetar regulatorn och gasläget bestämmer rotorvarvtalet. Endast ELECTRIC och NITRO.', 'GovType_FUNCTION': 'En gasbrytare med tre lägen. Nedre läget är tomgång, mittenläget autorotation och övre läget full effekt.', 'ReceiverPortNone': 'Ingen port är ännu inställd för mottagaren. Välj en ledig port. Portar som används till annat kan ändras på fliken Configuration.', 'ReceiverProtocolHelp': 'ExpressLRS och Crossfire använder TBS CRSF.', 'ReceiverSignalText': 'När radiosändaren är på och bunden ska mottagaren visa att den tar emot signaler. Om den inte gör det provar Detect wiring inställningarna för invertering, halvduplex och stiftbyte tills någon fungerar.', 'ReceiverSaveFirst': 'Spara och starta om först.', 'ReceiverChannelsTitle': 'Kanalordning', 'ReceiverOrderDetect': 'Identifiera med spakarna', 'ReceiverOrderDetectHelp': 'För andra kanalordningar flyttar du varje spak när du blir ombedd.', 'ReceiverDetectTitle': 'För varje spak hela vägen i tur och ordning och håll de andra stilla.', 'ReceiverDetect_collective': 'Kollektiv: för kollektivspaken upp och ned', 'ReceiverDetect_roll': 'Roll: för rullspaken åt vänster och höger', 'ReceiverDetect_pitch': 'Nick: för nickspaken framåt och bakåt', 'ReceiverDetect_yaw': 'Gir: för girspaken åt vänster och höger', 'ReceiverDetect_throttle': 'Gas: slå av och på motorn med gasbrytaren. Använd inte kollektivspaken.', 'ReceiverCheckText': 'För nu varje reglage. Dess stapel ska röra sig åt det håll som visas.', 'ReceiverTravel': 'Varje reglage måste nå +100 % och −100 % i ändlägena. Om en spak stannar tidigare justerar du dess utslag och ändpunkter på radiosändaren.', 'ReceiverHint_roll': 'Höger → stapeln åt höger', 'ReceiverHint_pitch': 'Framåt → stapeln åt höger', 'ReceiverHint_yaw': 'Höger → stapeln åt höger', 'ReceiverHint_collective': 'Upp → stapeln åt höger', 'ReceiverHint_throttle': 'Brytaren på → stapeln åt höger', 'ReceiverCheckWrong': 'Om en stapel rör sig åt fel håll vänder du den kanalen på radiosändaren. Om fel stapel rör sig väljer du en annan kanalordning.', 'ReceiverCentreTitle': 'Spakarnas mittläge', 'ReceiverCentreText': 'Alla radiosändare skickar inte 1500 µs när spakarna står i mitten. Vissa skickar 1520 µs. Om mittläget är fel tolkar helikoptern varje spak som något förskjuten.', 'ReceiverCentreTrims': 'Centrera först trimningen för roll, nick och gir på radiosändaren och ta bort eventuell subtrim. Centrera sedan spakarna, släpp dem och tryck på Detect.', 'ReceiverCentreCurrent': 'Mittläge: {{1}} µs', 'ReceiverCentreDetect': 'Identifiera mittläge', 'ReceiverCentreHint': 'Med spakarna centrerade är signalen cirka {{1}} µs, men mittläget är inställt på {{2}} µs. Centrera trimningen och tryck på Detect.', 'ReceiverCentreSet': 'Mittläget är inställt på {{1}} µs.', 'ReceiverCentreSame': 'Mittläget är rätt: {{1}} µs.', 'ReceiverCentreNoSignal': 'Ingen mottagarsignal. Kontrollera mottagaren först.', 'ReceiverCentreMoving': 'En spak rörde sig. Släpp spakarna och försök igen.', 'ReceiverCentreTrim': '{{1}} stämmer inte med de andra spakarna. Centrera dess trimning och subtrim på radiosändaren och försök igen.', 'ReceiverCentreRange': 'Spakarna ger {{1}} µs, utanför intervallet {{2}}–{{3}} µs. Kontrollera att spakarna är centrerade och att radiosändarens kanalutgångar inte är förskjutna.'})
for line in ((base/'rotorflight-extra-sv.tsv').read_text() + (base/'rotorflight-more-sv.tsv').read_text()).splitlines():
 suffix,sv=line.split('\t',1)
 assert suffix not in fix,suffix
 fix[suffix]=sv
rx=re.compile(r'\$t\([^)]+\)|{{[^{}]+}}|\$\d+|</?\w+\b[^>]*>')
changes=[]
for suffix,sv in fix.items():
 k='setupWizard'+suffix
 assert k in q,k
 row=q[k]
 assert collections.Counter(rx.findall(row['english']))==collections.Counter(rx.findall(sv)),k
 changes.append(dict(key=k,source=row['english'],before=row['proposal'],after=sv))
(out/'reviewed.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
draft=json.loads((src/'combined-draft.json').read_text())
for c in changes: draft[c['key']]['message']=c['after']
(out/'sv-draft.json').write_text(json.dumps(draft,ensure_ascii=False,indent=2)+'\n')
print(len(changes))
