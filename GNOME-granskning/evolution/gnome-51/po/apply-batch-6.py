import json, polib
from pathlib import Path
p=Path('GNOME-granskning/evolution/gnome-51/po'); po_path=p/'evolution.gnome-51.sv.reviewed.po'; po=polib.pofile(str(po_path))
fix={
405:'Om värdet är true markeras det valda meddelandet som oläst när tidsgränsen löper ut, även efter ett mappbyte.',
409:'Visa bilageraden under meddelandeförhandsvisningen när meddelandet har bilagor.',
417:'Den här nyckeln läses bara en gång och återställs till ”false” efter läsningen. Meddelandet avmarkeras i listan och förhandsvisningen för mappen tas bort.',
420:'Anger om meddelanderubriker är hopfällda i användargränssnittet',
424:'Layoutstilen avgör var förhandsvisningspanelen placeras i förhållande till meddelandelistan. ”0” (klassisk vy) placerar panelen under listan och ”1” (vertikal vy) placerar den bredvid listan.',
425:'Proportionellt typsnitt',
426:'Det proportionella typsnitt som används för att visa e-post.',
431:'Begränsa antalet visade adresser i Till/Kopia/Blindkopia',
432:'Begränsa antalet visade adresser i Till/Kopia/Blindkopia till det antal som anges i address_count.',
434:'Anger antalet adresser som visas i meddelandelistans standardvy. Övriga adresser ersätts med ”...”.',
435:'Visa e-postadresser i meddelandeförhandsvisningens rubriker när ett namn finns tillgängligt',
436:'Om värdet är false visas bara namndelen av adresser som innehåller både namn och e-postadress i rubriker som To/Cc/Bcc. E-postadressen döljs och namnet blir klickbart.',
437:'Gruppera meddelandelistan i trådar efter ämne',
438:'Anger om meddelanden ska grupperas efter ämne när de saknar rubrikerna In-Reply-To eller References.',
439:'Standardinställning för om trådar är utfällda eller hopfällda',
440:'Anger om trådar ska vara utfällda eller hopfällda som standard. Evolution måste startas om.',
441:'Sortera trådar efter det senaste meddelandet',
442:'Anger om trådarna ska sorteras efter det senaste meddelandet i varje tråd i stället för efter meddelandedatum. Evolution måste startas om.',
443:'Sortera alltid underordnade meddelanden i stigande ordning',
444:'Anger om underordnade meddelanden i trådar alltid ska sorteras i stigande ordning i stället för att följa sorteringsordningen på trådens översta nivå.',
445:'Komprimera trådnivåer',
446:'Komprimera trådnivåerna i platta konversationer så att de inte blir så djupa.',
447:'Generera platta trådar',
448:'Om värdet är true genereras platta trådar. Det innebär att varje tråd bara har en nivå och inga undernivåer.',
450:'Anger hur konton sorteras i e-postvyns mappträd. Om värdet är true sorteras de alfabetiskt, utom kontot ”På den här datorn” och sökmappar. Annars används den ordning som användaren har angett.',
454:'Om värdet inte är angivet eller är ”stdout” loggas åtgärderna till standardutmatningen i stället för till en fil.',
456:'Anger om utkorgen ska tömmas efter filtreringen. Den töms bara om en filteråtgärd av typen ”Vidarebefordra till” har använts, ungefär en minut efter den senaste åtgärden.',
459:'Språktagg för texten som inleder ett svar eller en vidarebefordran, till exempel en_US. En tom sträng innebär att användargränssnittets språk används.',
461:'Fråga användaren när hen försöker skicka ett meddelande med en snabbtangent.',
463:'Fråga användaren när hen försöker skicka ett meddelande utan ämnesrad.',
465:'Fråga användaren när hen försöker tömma papperskorgen.',
466:'Fråga när användaren permanent rensar en mapp',
467:'Fråga användaren när hen försöker rensa en mapp permanent.',
469:'Fråga användaren när hen försöker tömma en skräppostmapp.',
470:'Fråga när användaren markerar ett meddelande som skräppost',
471:'Fråga användaren när hen försöker markera ett meddelande som skräppost.',
472:'Fråga innan meddelanden skickas till mottagare som inte har angetts som e-postadresser',
473:'Aktiverar eller inaktiverar återkommande varningar om att du försöker skicka meddelanden till mottagare som inte har angetts som e-postadresser.',
474:'Fråga när användaren bara fyller i fältet Blindkopia',
475:'Fråga när användaren försöker skicka ett meddelande utan mottagare i fälten Till eller Kopia.',
477:'Fråga när användaren försöker skicka HTML-meddelanden till mottagare som kanske inte vill ta emot sådana.',
478:'Fråga när användaren försöker öppna tio eller fler meddelanden samtidigt',
479:'Om användaren försöker öppna tio eller fler meddelanden samtidigt, fråga om hen verkligen vill göra det.',
}
for i,t in fix.items():po[i].msgstr=t
po.save(str(po_path))
mp=p/'row-review-progress.json';m=json.loads(mp.read_text());rs=m['reviewed_keys'];seen={x['po_index'] for x in rs}
for i in range(400,480):
 if i in seen:raise SystemExit(f'already reviewed {i}')
 rs.append({'msgid':po[i].msgid,'msgctxt':po[i].msgctxt or None,'po_index':i,'result':'corrected' if i in fix else 'reviewed-no-change','reviewed_date':'2026-12-05','batch':'batch-6'})
rs.sort(key=lambda x:x['po_index']);m['reviewed_keys']=rs;m['reviewed_count']=len(rs);m['remaining_count']=6388-len(rs);m.setdefault('batches',[]).append({'batch':'batch-6','range':'POT entries 400–479','rows_reviewed':80,'corrected':len(fix),'new_translations':0});mp.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
print('batch rows 80 corrections',len(fix),'reviewed total',len(rs),'remaining',m['remaining_count'])
