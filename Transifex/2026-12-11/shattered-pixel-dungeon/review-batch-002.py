import json,pathlib
p=pathlib.Path(__file__).parent;rows=json.load(open(p/'live-rows-current.json'));queue=[r for r in rows if not r['reviewed']]
changes={
1:'_+1:_ Krigarens skadereduktion under uthållighet ökas till 60 %, från 50 %.\n\n_+2:_ Krigarens skadereduktion under uthållighet ökas till 68 %, från 50 %.\n\n_+3:_ Krigarens skadereduktion under uthållighet ökas till 74 %, från 50 %.\n\n_+4:_ Krigarens skadereduktion under uthållighet ökas till 80 %, från 50 %.',
2:'Du är omtöcknad!',5:'Framskjutna klingor',7:'Du kan hitta den här fienden under ett visst uppdrag.',9:'Geomanten är för närvarande täckt av ett lager stenrustning. _Du måste komma nära och slå sönder rustningen med hackan innan du kan skada geomanten._',
10:'På något vis behåller Yog-Dzewa sitt inflytande över den här världen genom amuletten och försöker hindra dig från att ta dig upp!\n\nYogs kraft gör fängelsehålan mycket farligare: det dyker upp fler fiender och de blir starkare! Om kraften lämnas ifred fortsätter den att växa. Du kan försvaga den genom att besegra fiender som har förstärkts av Yogs kraft.',
11:'Munken är fokuserad på sin omgivning och förutser nästa attack. Så länge hon är fokuserad kan hon parera nästa attack som riktas mot henne.',
12:'Handpåläggning',13:'Du har inga stavar att avfyra!',14:'Du ser en lång gestalt i kungliga gardets rustning framför dig: din avlidne far. Scenen liknar ett minne, men detaljerna skiljer sig åt. Hans vänliga blick är precis som du minns den, men ansiktet bär spår av år som han aldrig hann uppleva. Han räcker fram sitt _förtrollade tvåhandssvärd_ åt dig.',
15:'_Besvärjelsen är kraftfullare när den kastas av paladinen._ Den extra skadeblockeringen ökas till 3, besvärjelsen åsidosätter inte längre befintliga glyfer, och om du kastar andra besvärjelser medan Heligt skydd är aktivt förlängs dess varaktighet med 10 turer per använd laddning.',
16:'_+1:_ Magikern kan välja en allierad och omedelbart byta plats med den, med en _räckvidd på 2 rutor_.\n\n_+2:_ Magikern kan välja en allierad och omedelbart byta plats med den, med en _räckvidd på 4 rutor_.\n\n_+3:_ Magikern kan välja en allierad och omedelbart byta plats med den, med en _räckvidd på 6 rutor_.\n\nMagikern kan inte byta plats med orörliga allierade.',
19:'Vad är det? Jag har inte tid med sådant trams. Mitt rike styr inte sig självt!',
20:'_Om en annan hjälte får den här talangen_ får hjälten i stället +5 % närstridsskada medan den laddas på nivå +1, eller +7,5 % närstridsskada på nivå +2.',
21:'provocerad vrede',
22:'Jag letar efter _färsk glöd_ från en nyfödd eldelementarvarelse. Elementarvarelser dyker oftast upp när en kallelseritual går överstyr, så leta upp några ljus och en ritualplats; jag är säker på att du kan få fram en. Se bara till att _inte stänga in dig_ när du slåss mot den, eller _ha något som kan frysa den till hands._ Nyfödda elementarvarelser är mycket kraftfulla och kaotiska, men de tål inte kyla.',
23:'dvärghäxmästare',
24:'_+1:_ Det tar 1 tur för Skurken att äta mat (proviantportioner äts direkt) och ger _3 turers artefaktladdning_.\n\n_+2:_ Det tar 1 tur för Skurken att äta mat (proviantportioner äts direkt) och ger _5 turers artefaktladdning_.\n\nTalangen kan inte användas för att ladda överflödshornet.',
27:'pungdjursråtta',
28:'Munken samlar energi i kroppen under 5 turer. Detta tar bort de flesta negativa effekterna och laddar stavar och artefakter i 8 turer. _Under meditationen får hon dessutom 80 % skademotstånd och återfår gradvis hälsa motsvarande 20 % av den hälsa hon saknar._',29:'läkning',
30:'Den här grottspinnaren verkar kontrolleras av en parasitsvamp. Svampen har även förändrat dess förmågor och ersatt dess nät och giftsäckar med svamptillväxt.\n\nSvampspinnaren sprutar växtmaterial på dig i stället för nät, vilket sprider svampväxt och kan få dig att rota dig. Den kan inte förgifta, men får kraftigt ökat skademotstånd om den står intill en svamp.',
31:'Du smälter in i skuggorna omkring dig, blir osynlig och får långsammare ämnesomsättning.\n\nSå länge du är osynlig kan fiender varken attackera eller följa efter dig. De flesta fysiska attacker och magiska effekter (som skriftrullar och trollstavar) bryter omedelbart osynligheten. Dessutom ökar hungern långsammare medan du är dold i skuggorna.\n\nDu förblir dold i skuggorna tills du lämnar dem eller en fiende rör vid dig.',
32:'spektralklingor',34:'Du kan hitta den här fienden under ett visst uppdrag.',
35:'Du smälter helt in i terrängen omkring dig och blir omöjlig att upptäcka.\n\nSå länge du är osynlig kan fiender varken attackera eller följa efter dig. Fysiska attacker och magiska effekter (som skriftrullar och trollstavar) bryter omedelbart osynligheten.\n\nOsynlighetsturer kvar: %s.',
36:'Attacken har också större chans att göra mer skada.',38:'Flammande kämpar gör 25 % mer närstridsskada, antänder fienderna de attackerar, är immuna mot eld och sprider eld omkring sig när de dör. De kan däremot inte sprida eld till vatten.',40:'gnollspejare'}
out=[]
for i,r in enumerate(queue[:40],1):
 src=r['source_forms'].get('other','');before=r['target_forms'].get('other','');after=changes.get(i,before)
 out.append({'batch_position':i,'source_id':r['source_id'],'resource':r['resource'].strip(),'key':r['key'],'source':src,'before':before,'after':after,'decision':'corrected' if after!=before else 'reviewed; retained'})
(p/'batch-002'/'review.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
