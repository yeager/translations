import polib
p=polib.pofile('rotorflight-format-checked-fuzzy.po')
fix={
330:'<strong>Aktivera manuell motorstyrning</strong>',
331:'Aktivera manuell motorstyrning på fliken Motorer. MANUELL MOTORSTYRNING FÅR MOTORERNA ATT BÖRJA SNURRA!',
332:'<strong>Aktivera manuell servostyrning</strong>',
333:'Aktivera manuell servostyrning på fliken Servon. MANUELL SERVOSTYRNING FÅR SERVONA ATT RÖRA SIG TILL VALFRIA LÄGEN.',
334:'<strong>Aktivera manuell mixerstyrning</strong>',
335:'Aktivera manuell mixerstyrning på fliken Mixare. MANUELL MIXERSTYRNING TVINGAR STYRUTSLAGEN TILL VALFRIA LÄGEN.',
698:'Manuell servostyrning',
700:'<strong>Aktivera manuell servostyrning</strong>',
701:' <i>Manuell servostyrning</i> tvingar servona till valfria lägen vid inställning. Värdena sparas inte och återställs vid omstart.',
776:'Justera stjärtrotorns trim så att bladvinkeln blir noll vid 0° manuell styrning av girning i mixern.',
781:'<strong>Obs! Här begränsar du styrutslagen</strong><br><br>Ställ in mixerns skalningsfaktorer så att de motsvarar rotorhuvudets mekaniska inställning. Olika rotorhuvuden kräver olika skalningsvärden. <br><strong>Styrning:</strong> Kolumnen innehåller alla stabiliserade styrfunktioner. <br><strong>Minimum:</strong> Ange den minsta bladvinkeln vid styrning. <br><strong>Maximum:</strong> Ange den största bladvinkeln vid styrning. <br><strong>Skalning:</strong> Öka eller minska skalningsvärdet tills bladens vinkel motsvarar den begärda vinkeln. <br><br><strong>Kalibrering av mixerns ingångar</strong><br><strong>Steg 1: </strong>Aktivera manuell mixerstyrning med väljaren på fliken SYSTEM. Alternativet blir då synligt på den här sidan. <br><strong>Steg 2: </strong>Aktivera förbikopplingen för den styrfunktion som ska kalibreras. <br><strong>Steg 3: </strong>Ange en vinkel för den manuella mixerstyrningen, till exempel 10 grader. <br><strong>Steg 4: </strong>Mät den faktiska bladvinkeln.<br><strong>Steg 5: </strong>Justera skalningen tills den faktiska bladvinkeln motsvarar den begärda vinkeln. ',
782:'<strong>Obs.</strong> Manuell mixerstyrning tvingar mixerns ingångar till valfria lägen vid inställning. Värdena sparas inte och återställs vid omstart.',
783:'Manuell mixerstyrning',
785:'<strong>Aktivera manuell mixerstyrning</strong>',
786:'Manuell mixerstyrning tvingar mixerns ingångar till valfria lägen vid inställning. Värdena sparas inte och återställs vid omstart.',
908:'Manuell styrning',
917:'<strong>Observera.</strong> Manuell gasstyrning tvingar gasutgången till ett valfritt värde vid inställning och testning. Värdena sparas inte och återställs vid omstart.<br/><br/><strong class="message-negative">MANUELL GASSTYRNING FÅR MOTORERNA ATT BÖRJA SNURRA!</strong>',
918:'Manuell gasstyrning',
2067:'MANUELL MSP-STYRNING'
}
for e in p:
 if e.msgctxt=='671':
  e.msgstr=e.msgstr.replace('Servon grunderna','Servon – grunderna').replace(' Servo Override',' Manuell servostyrning').replace('Servo Override','Manuell servostyrning').replace('<i>Scale</i>','<i>Skala</i>').replace('<i>Center</i>','<i>Centrum</i>')
 elif e.msgctxt and int(e.msgctxt) in fix:e.msgstr=fix.pop(int(e.msgctxt))
assert not fix
p.save('rotorflight-format-checked-fuzzy.po')
