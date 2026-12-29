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
