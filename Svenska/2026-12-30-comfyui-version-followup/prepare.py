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
model="""Seedance 2.6 är den nyaste modellen och skapar videor i 720p till 4k på upp till 30 sekunder. Seedance 2.5 skapar videor i 480p till 4k på upp till 30 sekunder. Seedance 2.5 Draft ger en snabb förhandsvisning i 480p. Dess draft_task_id används av noden Seedance 2.5 Draft to Final Video för att rendera slutvideon i 1080p eller 4k. Seedance 2.5 Flash skapar videor i 480p och 720p på upp till 30 sekunder. Seedance 2.0 ger högsta kvalitet och 4k. Fast prioriterar hastighet. Mini ger snabbast generering till lägst kostnad."""
texts={
'BriaImageEditNode.description':'Redigera bilder med Bria FIBO 2.0.',
'BriaRemoveImageBackground.description':'Ta bort bakgrunden från en bild med Bria RMBG 2.0 eller RMBG 3.0.',
'ByteDance2DraftToFinalVideoNode.description':'Rendera slutvideon från ett Seedance 2.5 Draft-utkast i 1080p eller 4k. Slutvideon behåller utkastets scen och rörelser och återanvänder dess prompt, referenser, längd, bildförhållande och ljudinställning.',
'ByteDance2FirstLastFrameNode.description':'Generera video med Seedance 2.6, 2.5 eller 2.0 från en bild för den första bildrutan och en valfri bild för den sista.',
'ByteDance2FirstLastFrameNode.inputs.model.tooltip':model,
'ByteDance2FirstLastFrameNode.outputs.1.tooltip':'Uppgifts-ID för en körning med Seedance 2.5 Draft. Anslut det till noden Seedance 2.5 Draft to Final Video för att rendera slutvideon i 1080p eller 4k.',
'ByteDance2ReferenceNodeV2.description':'Generera, redigera eller förläng video med Seedance 2.6, 2.5 eller 2.0 och referensbilder, videor och ljud. Stöder multimodala referenser, videoredigering och videoförlängning.',
'ByteDance2ReferenceNodeV2.inputs.model.tooltip':model,
'ByteDance2TextToVideoNode.description':'Generera video från en textprompt med modellerna Seedance 2.6, 2.5 eller 2.0.',
'ByteDance2TextToVideoNode.inputs.model.tooltip':model,
'ByteDanceSeedreamLayerSeparationNodeV2.description':'Dela upp en bild i en bakgrundsplatta och flyttbara genomskinliga lager, upp till 99 med Seedream 5.5 och 16 med 5.0. Varje lager får staplingsordning, begränsningsruta, namn och beskrivning.',
'Flux3VideoContinuationNode.inputs.video.tooltip':'Klippet som ska förlängas. Klipp med en yta större än 3840 × 2160 bildpunkter skalas ned så att de ryms.',
'FluxVideoUpscaleNode.inputs.auto_downscale.tooltip':'Skala automatiskt ned källor med en yta större än 2560 × 1440 bildpunkter så att de ryms inom indatagränsen. Bildförhållandet bevaras och mindre videor lämnas orörda.',
'IdeogramEditApi.description':'Redigera eller kombinera upp till fem bilder utifrån en textprompt med Ideogram 4.6 eller 4.5. Hela bilden renderas om och storleken eller bildförhållandet kan ändras. Använd Ideogram Precise Edit om orörda bildpunkter ska förbli oförändrade.',
'IdeogramPreciseEditApi.description':'Redigera en bild utifrån en textprompt med precisionsredigering i Ideogram 4.6 eller 4.5. Bara det som prompten anger ändras. Övriga bildpunkter förblir identiska och resultatet behåller storleken på bild 1, efter att stora bilder först skalats ned. Ett enskilt område kan också redigeras med en mask eller begränsningsrutor, och bilden kan returneras i full storlek. Stöder upp till fyra referensbilder, eller tre med mask.',
'IdeogramTextToImageApi.description':'Skapa bilder från en textprompt med Ideogram 4.6 eller 4.5.'
}
changes=[]
for key,after in texts.items():
 source,before=get(en,key),get(sv,key)
 assert before!=after
 put(sv,key,after)
 changes.append(dict(key=key,source=source,before=before,after=after))
(p/'nodeDefs.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print('Ändrade',len(changes))
