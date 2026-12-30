import json
from pathlib import Path
p=Path(__file__).parent
en=json.load(open('/tmp/comfy-node-en-current.json'))
sv=json.load(open('/tmp/comfy-node-sv-current.json'))
def parent(obj,key):
 parts=key.split('.')
 for part in parts[:-1]:obj=obj[part]
 return obj,parts[-1]
def get(obj,key):
 o,k=parent(obj,key);return o[k]
def put(obj,key,value):
 o,k=parent(obj,key);o[k]=value
texts={
'BlockSparseAttention.inputs.selection.tooltip':"Metod för att välja nyckelblock för full uppmärksamhet på tokennivå. spark-attn, Spark-Attn (arXiv:2611.24256), kräver ingen träning. Metoden grupperar om varje uppmärksamhetshuvuds token så att blocken innehåller liknande nycklar, behåller en fast andel nyckelblock i sin helhet och sammanfattar resten per frågerad. sol-attn, Sparsifying Online Attention, använder ett adaptivt tröskelvärde utan träning för varje uppmärksamhetshuvud och frågeblock. sla, Sparse-Linear Attention, behåller en fast andel av nyckelblocken med högst poäng. Använd endast modellvikter som tränats för detta mönster. vsa, Video Sparse Attention (FastVideo), använder tredimensionella videorutor och en inlärd gren för grov uppmärksamhet. Kräver modellvikter tränade med VSA, exempelvis FastH3.",
'ElevenLabsTextToSoundEffects.inputs.text.tooltip':"Beskriv ljudet på engelska med högst 450 tecken. Prompter på andra språk läses ofta upp i stället för att omvandlas till ljud.",
'GeminiVideoOmniV2.description':"Generera en video med ljud från en textprompt med Googles Gemini Omni Flash-modeller. Referensbilder eller referensvideor kan användas för att styra eller redigera resultatet. Ange önskad längd direkt i prompten, 3–15 sekunder för Omni Flash 1.2 och 3–10 sekunder för äldre modeller.",
'HeyGenVoiceTextToSpeechNode.description':"Läs upp text med en HeyGen-röst i HeyGen Voice 1.0. För en röst som klonats från en inspelning använder du HeyGen Voice 1.0 Instant Clone Text to Speech.",
'ImageColorSpace.description':"Konvertera mellan sRGB, linjär Rec.709, HDR (Rec.2020 HLG), HDR PQ (Rec.2020 PQ), HDR LogC3, linjär ACEScg och HDR ACEScct. LogC3 använder EI 800-kurvan med Rec.709-primärer och kodvärden begränsade till [0, 1]. ACEScg är scenlinjärt AP1 med D60-vitpunkt. ACEScct är den logaritmiska kodningen av ACEScg. Båda använder Bradford-anpassning till D65. Konvertera LogC3 eller ACEScct till linjär ACEScg (scenlinjär AP1) eller linjär Rec.709 innan du sparar EXR. Linjär 1,0 och ACEScg 1,0 använder samma referensvithet på 203 nit som sRGB. HLG använder en referensskärm på 1 000 nit. Linjär, ACEScg och ACEScct bevarar utökade värden. Konverteringar från linjärt till HDR bevarar högdagrar utan tonmappning. HLG och PQ klipper negativa kanaler. SDR-utdata och konvertering från PQ till HLG tonmappar överskjutande luminans över hela bildpartiet och komprimerar färger utanför färgomfånget. Konverteringarna beräknas i float32 och returneras med mellanresultatets enhet och datatyp. Rak alfa färgtransformeras inte.",
'ImageColorSpace.inputs.destination.tooltip':"Färgrymd för utdatapixlarna. Ställ in sparnoden på samma färgrymd. Konvertera LogC3 eller ACEScct till linjär ACEScg för ACEScg-EXR, eller till linjär Rec.709 för Rec.709-EXR. Konvertera till sRGB, HDR eller HDR PQ innan du sparar video.",
'Kling45DraftToFinalNode.description':"Rendera ett Kling 4.5-utkast i 480p som samma video i 1080p med samma bildsekvenser, rörelse och ljud. Varje körning debiteras på nytt enligt 1080p-priset för utkastets längd.",
'LtxApiVideoShotEdit.inputs.edit_strength.tooltip':"Hur väl redigeringen består genom hela klippet. Under ungefär 0,85 tonas ändringarna tillbaka mot källan. Höj värdet om en ändrad belysning eller stil tonas bort.",
'LtxApiVideoUpscale.inputs.video.tooltip':"Kortaste sidan ska vara minst 480 bildpunkter. Högsta storlek är 7680 × 4320 i båda riktningarna. Upp till 2 401 bildrutor för 1080p, 601 för 4k och 241 för 8k.",
'LtxApiVideoUpscale.inputs.resolution.tooltip':"Resultatet blir så stort som ryms inom 1920 × 1080, 3840 × 2160 eller 7680 × 4320. Måtten vänds för stående videor.",
'MeshyImageToModelNode.inputs.ultra_resolution.tooltip':"Upplösning för ultrapasset. 2k kör passet vid 2048³ och 4k vid 4096³ för finast möjliga ytdetaljer. 4k kräver meshy-7.5, meshy-7.1 eller latest. Används bara när ultra_mode är aktiverat.",
'MeshyImageToModelSmartTopologyNode.description':"Skapa ett spelklart nät direkt med önskat antal ytor. meshy-t2.5 ger trianglar och meshy-t3-preview ger fyrhörningar eller trianglar. Fyrhörningarna bevaras i FBX-utdata. GLB trianguleras.",
'MeshyImageToModelSmartTopologyNode.inputs.target_polycount.tooltip':"Ungefärligt antal ytor i det skapade nätet. För fyrhörningar med meshy-t3-preview är intervallet 100 till 15 000.",
'MeshyImageToReliefNode.inputs.mesh_resolution.tooltip':"Antal nätpunkter längs fotots längre sida. Vid 1024 blir GLB ungefär 50 MB och STL 105 MB. Vid 2048 blir de ungefär 200 respektive 420 MB. En böjning fördubblar storlekarna.",
'MiniMaxH3ImageConditioning.inputs.width.tooltip':"Värdet 0 använder bredden på image_1 efter dess referensskalning, eller 2048 om inga bilder anges. Modellen är optimerad för en bildyta på 2048 × 2048 bildpunkter.",
'MiniMaxH3ImageConditioning.inputs.height.tooltip':"Värdet 0 använder höjden på image_1 efter dess referensskalning, eller 2048 om inga bilder anges.",
'MinimaxH3ImageNode.inputs.prompt.tooltip':"När referensbilder är anslutna får prompten vara högst 8 000 tecken.",
'PrunaPVideoUpscaleNode.inputs.video.tooltip':"Video som ska skalas upp, högst 512 MiB.",
'PrunaPVideoUpscaleNode.inputs.target.tooltip':"Utdatans bildyta är cirka 0,9 megapixlar för 720p, 2,1 för 1080p, 3,7 för 2K och 8,3 för 4K. En video som redan är så stor behåller sin storlek och förbättras bara. Maxlängden är 2 400, 1 200, 600 eller 300 bildrutor, ungefär 100, 50, 25 eller 12,5 sekunder vid 24 bilder/s.",
'RecastProNode.inputs.video.tooltip':"Källvideo på 5 till 45 sekunder med minst 256 × 256 bildpunkter.",
'RecastProNode.inputs.reference_images.tooltip':"1 till 10 foton av den nya personen eller det nya djuret, eller av de två nya. Minst 256 × 256 bildpunkter och ett bildförhållande mellan 0,4 och 2,5. Utan prompt måste alla foton visa samma person eller djur.",
'RemoveBackground.inputs.resolution.tooltip':"Sidmått för den kvadratiska bild som skapas före inferensen. Använd storleken som modellen tränades med, exempelvis 1024 för BiRefNet och 2048 för BiRefNet_HR.",
'Rodin3D_Rigging.inputs.rodin_task_id.tooltip':"Uppgifts-ID från en Rodin Gen-2.5-nod. Anslut antingen detta eller model_3d.",
'SoniloMusic15.inputs.prompt.tooltip':"Beskriv låtens genre, stämning, instrument och sång. Lägg till ett Lyrics:-block med [Verse]- och [Chorus]-taggar för att ange texten. Utan ett sådant block skriver modellen texten själv. Högst 2 000 tecken.",
'TopazImageEnhanceV2.description':"Bildförstoring och bildförbättring enligt branschstandard. Högsta utdata är 179 megapixlar.",
'TripoImageToModelNode.inputs.face_limit.tooltip':"Högsta antal ytor. Med -1 väljer Tripo adaptivt, ungefär 1,4 miljoner ytor för v3.1 och 1,9 miljoner för v3.5. Med detaljerad geometri är motsvarande antal 2 och 4,7 miljoner. Tripo begränsar utan varning nät med fyrhörningar till 150 000 ytor.",
'TripoRetargetNode.inputs.animation.tooltip':"Animationer med preset:* fungerar med båda riggmodellerna. Animationer med preset:biped:* är gjorda för riggar från modell v1.0-20240301. En v2.5-rigg godtar bara chop, climb, dive, fall, hurt, idle, jump, run, shoot, slash, turn och walk.",
'RemeshMesh.description':"Extrahera ett jämnt indelat nät på nytt med ett smalbandigt avståndsfält och Dual Contouring på den aktiva beräkningsenheten. Normaliserar stökig, icke-mångfaldig eller självskärande topologi. Kör före Decimate Mesh för att få exakt antal ytor. Resultatet förblir sammanfogat. Nät som sträcker sig utanför 0,51 eller har en utsträckning under 0,5 anpassas först till kuben [-0.5,0.5] och mappas sedan tillbaka."
}
# Reuse only when the complete English message is identical.
by_source={}
for key,value in texts.items():
 source=get(en,key)
 if source in by_source:assert by_source[source]==value
 by_source[source]=value
def flatten(obj,prefix=()):
 if isinstance(obj,dict):
  for k,v in obj.items():yield from flatten(v,prefix+(k,))
 else:yield prefix,obj
changes=[]
for parts,source in flatten(en):
 if not isinstance(source,str) or source not in by_source or parts[-1] not in ('description','tooltip'):continue
 key='.'.join(parts);before=get(sv,key);after=by_source[source]
 if before==after:continue
 put(sv,key,after)
 changes.append(dict(key=key,source=source,before=before,after=after))
assert len(changes)>=len(texts)
(p/'nodeDefs.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print('Ändrade',len(changes),'texter från',len(texts),'källtexter')
