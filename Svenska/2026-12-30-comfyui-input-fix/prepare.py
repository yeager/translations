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
'ByteDance2ReferenceNode.inputs.model.tooltip':"Seedance 2.6 är den nyaste modellen och skapar videor i 720p till 4k på upp till 30 sekunder. Seedance 2.5 skapar videor i 480p till 4k på upp till 30 sekunder. Seedance 2.5 Draft ger en snabb förhandsvisning i 480p. Dess draft_task_id används av noden Seedance 2.5 Draft to Final Video för att rendera slutvideon i 1080p eller 4k. Seedance 2.5 Flash skapar videor i 480p och 720p på upp till 30 sekunder. Seedance 2.0 ger högsta kvalitet och 4k. Fast prioriterar hastighet. Mini ger snabbast generering till lägst kostnad.",
'MeshyMultiImageToModelNode.inputs.ultra_resolution.tooltip':"Upplösning för ultrapasset. 2k kör passet vid 2048³ och 4k vid 4096³ för finast möjliga ytdetaljer. 4k kräver meshy-7.5 eller senare. Används bara när ultra_mode är aktiverat.",
'MossImageNode.inputs.prompt.tooltip':"Vad som ska genereras. Om du använder begränsningsrutor beskriver du hela scenen och stilen här. Prompten och rutorna fungerar bäst om de tillsammans är kortare än 10 000 tecken.",
'PatinaPBRMapsNode.inputs.auto_downscale.tooltip':"Skala automatiskt ned en indatabild vars längsta sida överstiger 2048 bildpunkter, modellens indatagräns. Bildförhållandet bevaras och mindre bilder lämnas oförändrade. Stäng av för att i stället få ett fel för för stora bilder.",
'PH3ImageConditioning.inputs.width.tooltip':"Värdet 0 använder bredden på image_1 efter skalning, eller 2912 om inga bilder anges.",
'PH3ImageConditioning.inputs.height.tooltip':"Värdet 0 använder höjden på image_1 efter skalning, eller 2912 om inga bilder anges.",
'PrunaAvatarNode.inputs.prompt.tooltip':"Beskriv vad videon visar med högst 5 000 tecken.",
'PrunaAvatarNode.inputs.resolution.tooltip':"1080p, 2k och 4k skalar upp videon från 768p. För 2k är gränsen 150 sekunder och för 4k 60 sekunder.",
'QuiverIconsNode.inputs.colors.tooltip':"Hexfärger som uppsättningen ska använda, avgränsade med kommatecken, exempelvis #0f172a, #f97316. Lämna tomt för att låta modellen välja.",
'RecraftV4CreateStyleNode.inputs.model.tooltip':"Modellen som stilen skapas för. Standard och Pro delar en stilpool. Rasterstilar fungerar med alla Recraft V4- och V4.1-rastermodeller och vektorstilar (*_vector) med alla V4- och V4.1-vektormodeller.",
'RecraftV4TextToImageNode.inputs.model.tooltip':"Modellen som ska användas för generering. Modellerna recraftv4_styles är byggda för enhetlig stil och kräver alltid ett style_id eller style_references. recraftv4_1_flash kör Recraft V4.1 Flash V2, den snabbaste och billigaste modellen, och stöder inga stilar.",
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
