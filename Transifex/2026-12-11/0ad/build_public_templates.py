import json
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'public-templates-other.json').read_text());blank=[r for r in rows if not r['translated']]
T=[
'En förfallen dorisk pelare som har rasat från någon byggnad. Det finns inte mycket annat att göra än att återanvända materialet.',
'En metallstaty av den grekiske guden Apollon. Den är vacker, men metallen kan också smältas ner till något av dina egna projekt.',
'Det här är en karyatid, en skulpterad staty som används som pelare för att bära upp en byggnad. Nu står den fritt, och metallen kan användas till något användbart, kanske några svärd?',
'En metallkopia av diskuskastaren, en berömd staty av den grekiske konstnären Myron. Den föreställer en grekisk idrottare som kastar diskus.',
'En storslagen metallstaty av Isis, egyptisk modergudinna. Den är fin om man tycker om sådant, men materialet skulle nog göra bättre nytta någon annanstans.',
'En metallstaty av Poseidon, den grekiske havsguden. Den är vacker, men metallen kan också smältas ner till något av dina egna projekt.',
'En metallstaty som föreställer varghonan som enligt legenden diade Romulus och Remus, bröderna som grundade Rom.',
'Denna byggnad är ett mästerverk inom teknik och arkitektur. Bara otaliga år av hårt arbete och enorma rikedomar kunde åstadkomma ett sådant bygge. Om den lämnas orörd blir pyramiden en symbol, ett monument över en forntida civilisation som visar upp dess största bedrifter. Men det är väldigt mycket sten som bara ligger där. Nog kan du använda den till att bygga något bättre?',
'Här står ett monument och en grav över någon stor person. Det står dessutom precis där du ville bygga, så det måste flyttas.',
'En sådan här talarstol användes under romerska republiken av senatorer när de höll tal.',
'En keltisk sten med mystiska inskrifter. Vad kan det vara? En gränsmarkering? Ett monument? Ett hemligt meddelande? Eller bara en stenklump som du kan använda?',
'En stenpelare av samma slag som finns i romerska byggnader.',
'En stenstaty av lamassun, en gudom från Mesopotamien. Den är fin att se på, men stenen kan nog användas till något bättre.',
'Olika stenstatyer föreställande egyptiska kungligheter och religiösa motiv. Materialet kan lätt återanvändas i andra byggnadsverk.',
'Olika stenstatyer föreställande kushitiska kungligheter och religiösa motiv. Materialet kan lätt återanvändas i andra byggnadsverk.',
'En forntida kushitisk fågelstaty. Materialet kan lätt återanvändas i andra byggnadsverk.',
'I forntida Kush fanns lejonstatyer i palats och tempel. De var den yttersta symbolen för kunglig makt och förknippades även med guden Apedemak. Materialet kan lätt återanvändas i andra byggnadsverk.',
'I forntida Kush var baggen en symbol för deras högsta gud, Amun. Statyns material kan lätt återanvändas i andra byggnadsverk.',
'Olika stenstatyer föreställande romerska kungligheter och religiösa motiv. Materialet kan lätt återanvändas i andra byggnadsverk.',
'Här stod en gång ett hus. Nu återstår bara grunden. Vad förstörde det? Kanske inkräktare, eller så nötte naturen långsamt ner det. Oavsett orsaken kan den återstående stenen tas till vara.',
'Dessa ruiner är så förstörda att det är omöjligt att avgöra vad de en gång var. En mer angelägen fråga är vad stenen kan bli.',
'Början på ett torn. Den som påbörjade arbetet kunde tyvärr inte slutföra det, så du får använda det som återstår till något nyttigt.',
'Grekerna var skickliga byggmästare, och deras färdiga byggnader kan stå i evigheter. Tyvärr övergavs detta tempel innan det blev färdigt. Nu är det knappt mer än en stenhög som väntar på att användas till något annat.',
'Ett stort upplag med mat, direkt från de finaste basarerna.',
'Ett matupplag, direkt från de finaste basarerna.',
'En tunna med mat. Trätunnor har länge varit ett utmärkt sätt att förvara både våta och torra livsmedel.',
'Ett sedan länge bortglömt matförråd. Maten grävdes ner för att förvaras säkert, men med tiden har jorden eroderat och blottlagt den. De ursprungliga ägarna är sedan länge borta, så det är bäst att du använder resurserna innan dina motståndare gör det.',
'Ett kärl med mat.',
'En låda med mat, packad som om den skulle tas ombord på en båt för en lång resa.',
'Mat som förvaras säkert i lerkrukor.',
'Det finns legender om får med gyllene ull. Ett sådant skickades av Zeus för att föra Phrixos i säkerhet när hans far tänkte döda honom. Ett annat fanns i Atreus hjord. Båda var mycket värdefulla, och det här är utan tvekan också det.',
'Det är en tunna fylld med metall. Så, nu avslöjade jag hemligheten.',
'Tygrullar, mattor och andra högklassiga textilier. Sådant hantverk kan säljas på basarer runt om i den forntida världen.',
'Ett vapenförråd. Även om dina soldater redan har gott om vapen är metallen av god kvalitet och kan användas till annat.',
'Legenden säger att Pegasus föddes ur Medusas halshuggna kropp och blev riddjur åt hjälten Bellerofon när han kämpade mot Chimaira. Efteråt blev Bellerofon högmodig och försökte flyga Pegasus till berget Olympos. Zeus, de grekiska gudarnas kung, skickade en fluga för att göra Pegasus vild. Bellerofon kastades av och levde resten av sitt liv blind, halt och utfattig. Sedan hördes inget mer om Pegasus, åtminstone inte förrän nu. Den berömda hästen skulle inbringa ett bra pris om den såldes.',
'Sjöfarten var farlig i forntiden. Plötsliga stormar kunde dyka upp och krossa även de största fartygen. Det verkar som om fartygets last har spolats bort. Träet är dock stadigvarande och kan återanvändas.',
'Sjöfarten var farlig i forntiden. Plötsliga stormar kunde dyka upp och krossa även de största fartygen. Det här är lasten från en olycksdrabbad båt. Båten syns inte till, men saltvattnet har inte trängt in i tunnorna och innehållet går fortfarande att äta.',
'Sjöfarten var farlig i forntiden. Plötsliga stormar kunde dyka upp och krossa även de största fartygen. Det verkar som om fartygets last har spolats bort. Träet är dock fortfarande hållbart och kan återanvändas.',
'Sjöfarten var farlig i forntiden. Stormar kom utan förvarning och kunde driva även erfarna fiskare mot klipporna. Inget av fartygets förråd går att rädda, men träet är fortfarande helt och kan återanvändas.',
'Argo var det stora skepp som Jason och argonauterna seglade på under sitt sökande efter det gyllene skinnet. Skeppet byggdes på Heras befallning och galjonsbilden sades vara ett orakel. Efter resan ska skeppet ha rasat över den vanärade Jason och dödat honom.',
'En sten med mystiska symboler. De ristades av forntida britter av okänd anledning.',
'En hög sten som grovt har huggits till block.',
'En hög granit som grovt har huggits till block.',
'En stor hög sten som grovt har huggits till block.',
'En hög röd sandsten som grovt har huggits till block.',
'En hög sandsten som grovt har huggits till block.',
'En hög grovhugget timmer.',
'En hög grovhugget timmer, redo att användas.'
]
assert len(blank)==48 and len(T)==48,(len(blank),len(T))
proposal=[]
for r,t in zip(blank,T):
 assert set(r['source_forms'])=={'other'}
 proposal.append({'translation_id':r['translation_id'],'resource_id':r['resource_id'],'resource':r['resource'],'key':r['key'],'source_forms':r['source_forms'],'target_forms':{'other':t}})
(D/'public-templates-proposal.json').write_text(json.dumps(proposal,ensure_ascii=False,indent=2)+'\n')
with (D/'public-templates-review.sv.po').open('w') as f:
 f.write('msgid ""\nmsgstr ""\n"Project-Id-Version: 0 A.D.\\n"\n"PO-Revision-Date: 2026-12-11 00:00+0000\\n"\n"Last-Translator: Yeager\\n"\n"Language-Team: Swedish\\n"\n"Language: sv\\n"\n"MIME-Version: 1.0\\n"\n"Content-Type: text/plain; charset=UTF-8\\n"\n"Content-Transfer-Encoding: 8bit\\n\\n"\n')
 for x in proposal:
  q=lambda s:json.dumps(s,ensure_ascii=False);f.write('msgctxt '+q(x['translation_id'])+'\nmsgid '+q(x['source_forms']['other'])+'\nmsgstr '+q(x['target_forms']['other'])+'\n\n')
print('proposed',len(proposal))
