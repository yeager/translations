import json,re,collections
from pathlib import Path
b=Path(__file__).parent;o=b/'libreget-followup-490';o.mkdir(exist_ok=True)
v=json.loads((b/'libreget-language-482/libreget-sv.json').read_text())
s=json.loads((b/'libreget-language-482/source.json').read_text())
rows=[json.loads(l) for l in (b/'aligned-candidates-468/libreget--frontend.jsonl').open()]
fix={
203:'Ändra containerformat, kodek eller upplösning, eller komprimera en fil.',
231:'Ta bort temporära filer, loggar och cachefiler från webbläsare eller appar. Granska innan du raderar.',
233:'Se vad som tar upp lagringsutrymme i ett interaktivt träddiagram.',
237:'Ta bort appar och filerna de lämnar efter sig.',
263:'Hur mycket LibreGet har spenderat på AI, fördelat på dag, modell och uppgift.',
267:'Visa sponsor-, intro- och outrosegment och visa yt-dlp-flaggorna för att utesluta dem vid hämtningen.',
269:'Gilla- och ogilla-markeringar samt betyg från Return YouTube Dislike.',
271:'Bildrutor som CDN redan har (25/50/75 %) i stället för klickbetesomslaget.',
303:'Klistra in en .m3u8- eller .mpd-adress med Referer och cookie. FFmpeg sparar en MP4-fil.',
397:'Lotta fram vinnare bland kommentarerna med regler för omnämnanden och sökord samt högst ett bidrag per person.',
417:'Ligger undertexterna före, efter eller förskjuts de gradvis? Flytta dem, anpassa längden till en annan bildfrekvens eller korrigera med två ankare.',
435:'Signatur, läsbara strängar, entropi och allt som finns dolt efter den egentliga filens slut.',
451:'Läs befintliga bokmärken i en PDF eller skapa en bokmärkeshierarki i en fil som saknar en.',
455:'Hämta alla kanalens emotikoner och märken från Twitch, BTTV, FFZ och 7TV, sorterade efter leverantör.',
477:'Lägg kommentarspåret ovanpå ett lokalt klipp och skapa en MP4-fil som går att dela.',
489:'Ren Markdown med rubriker, listor och tabeller, redo att klistra in i en språkmodell.',
}
pat=re.compile(r'{{\s*[^{}]+?\s*}}|\$\{[^}]+\}|%\([^)]+\)[a-z]|%[sd]')
changes=[]
for i,t in fix.items():
 k=rows[i]['context'];old=v[k]
 assert collections.Counter(pat.findall(old))==collections.Counter(pat.findall(t)),k
 if old!=t:v[k]=t;changes.append(dict(context=k,source=s[k],before=old,after=t))
for k in v:assert collections.Counter(pat.findall(s[k]))==collections.Counter(pat.findall(v[k])),k
(o/'libreget-sv.json').write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
(o/'source.json').write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n')
(o/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print(len(changes))
