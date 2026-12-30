import json,re
from pathlib import Path
p=Path(__file__).parent
root=p.parent
src=json.loads((root/'comfyui-sv-final-main-20261230/upstream/en-nodeDefs.json').read_text())
sv=json.loads((root/'comfyui-sv-upstream-20261230/sv-nodeDefs.json').read_text())
def flat(d,k=()):
 if isinstance(d,dict):
  for x,y in d.items():yield from flat(y,k+(x,))
 else:yield k,d
def put(d,k,v):
 for x in k[:-1]:d=d.setdefault(x,{})
 d[k[-1]]=v
# Longer phrases precede shorter ones. Preserve model names and version numbers.
phrases=[
('Generate Music','Generera musik'),('Generate ABC','Generera ABC'),('Texture Model (Multi-View)','Texturera modell (flera vyer)'),('Texture Model (N1)','Texturera modell (N1)'),('Texture Model','Texturera modell'),('Multi-View to Model','Flera vyer till modell'),('Image(s) to Mesh','Bild(er) till 3D-nät'),('Image(s) to Model','Bild(er) till modell'),('Image to Relief','Bild till relief'),('Image to Model','Bild till modell'),('Text to Model','Text till modell'),('Reference to Video','Referens till video'),('Image to Video','Bild till video'),('Text to Video','Text till video'),('Video to Audio','Video till ljud'),('Video to Motion','Video till rörelse'),('Identity to Video','Identitet till video'),('Text to Speech','Text till tal'),('Text to Dialog','Text till dialog'),('Draft to Final','Utkast till slutversion'),('SDR to HDR','SDR till HDR'),('Layout to Render','Layout till rendering'),('Latent Upscale With Model','Skala upp latent representation med modell'),('Image Conditioning','Bildkonditionering'),('Context Windows','Kontextfönster'),('Max Camera Control','Maximal kamerastyrning'),('Max Extend Video','Förläng video (Max)'),('Max Insert Video','Infoga video (Max)'),('Max Lip Sync','Läppsynkronisering (Max)'),('Max Recast','Byt gestaltning (Max)'),('Max Reframe Video','Beskär om video (Max)'),('Video Extend','Förläng video'),('Video Edit','Redigera video'),('Edit Video','Redigera video'),('Video Remix (Transparent)','Remixa video (transparent)'),('Video Remix','Remixa video'),('Video Upscale','Skala upp video'),('Stem Separation','Separera ljudspår'),('Video Translation','Videoöversättning'),('Voice Text to Speech','Röst: text till tal'),('Instant Clone','Direktkloning'),('Voice Clone','Klona röst'),('Voice Design','Utforma röst'),('Voice Localize','Lokalisera röst'),('Voice Remix','Remixa röst'),('Voice Selector','Välj röst'),('Bake Texture From Views','Baka textur från vyer'),('Batch Cameras','Samla kameror'),('Create Camera Orbit','Skapa kameraomlopp'),('Empty Conditioning','Tom konditionering'),('Empty ACE Music Flash Latent Audio','Tomt latent ljud för ACE Music Flash'),('Load or Create Model State','Läs in eller skapa modelltillstånd'),('Save Model State','Spara modelltillstånd'),('Model Merge MiniMax H3','Slå samman modeller för MiniMax H3'),('ModelMergeMOSSImage','Slå samman MOSS Image-modeller'),('Split Image Channels','Dela bildkanaler'),('Seamless Tiling','Sömlös plattsättning'),('PBR Material Maps','PBR-materialkartor'),('Material Extract','Extrahera material'),('Magic Prompt','Magisk prompt'),('Rigging Check','Kontrollera riggning'),('Multicolor Model','Flerfärgsmodell'),('Split Model','Dela modell'),('Edit Model','Redigera modell'),('Smart Low-Poly','Smart lågrutemodell'),('Smart UV','Smart UV-kartläggning'),('Encode ACE Music Flash Audio Codes','Koda ljudkoder för ACE Music Flash'),('VAE Compute Dtype','Beräkningstyp för VAE'),('Interleave Decode','Avkoda sammanflätad data'),('Video Deflicker','Minska videoflimmer'),('Generate Text','Generera text'),('RelayVSRConditioning','Konditionering för RelayVSR'),('VSR Decode','Avkoda VSR'),('Dubbing','Dubbning'),('Soundtrack','Ljudspår'),('SFX','Ljudeffekter'),('Music','Musik'),('Upscale Exact','Exakt uppskalning'),('Upscale','Skala upp'),('Conditioning','Konditionering'),('Upsample Stage','Uppsamplingssteg'),('Decode','Avkoda'),('Rigging','Riggning'),('Compositing','Bildkomposition'),('Reframe','Beskär om'),('Shot Edit','Bildsekvensredigering'),('Offset Image','Förskjut bild'),('Icon Set','Ikonuppsättning'),('Text to Speech','Text till tal'),('Chat Input','Chattinmatning'),('Chat','Chatt'),('Branch','Förgrening'),('Reference','Referens'),('Avatar','Avatar'),('Image','Bild'),('Video','Video'),('Model','Modell'),('Sampler','Samplare'),('Scheduler','Schemaläggare'),('Material','Material'),('Motion','Rörelse'),('Music','Musik'),('Detect','Identifiera'),('Remake','Skapa om'),('Avatar','Avatar'),('(Choice)','(Val)'),('(Pick Image)','(Välj bild)'),('(Score)','(Betyg)'),('(Yes/No)','(Ja/nej)'),('Decision','Beslut')]
# Only translate complete phrases, without altering substrings within identifiers.
pat=re.compile(r'(?<![\w-])('+'|'.join(re.escape(a) for a,b in sorted(phrases,key=lambda x:-len(x[0])))+r')(?![\w-])')
base=dict(flat(sv));changes=[]
for k,v in flat(src):
 if k in base or k[-1]!='display_name' or not isinstance(v,str):continue
 prefixes=['ACE Music Flash','ByteDance Seed3D 3.0','ByteDance Seed Audio 1.5','ByteDance Seed TTS 3.0','ByteDance','Creatify Aurora 2.0','Creatify Boreal-H3','Direct3D-V3','FLUX 3.1','Flux 3.1','Flux','Google Gemini','Gemini Nano Banana 3','HappyWan','HeyGen Avatar 6','HeyGen Voice 1.0','HeyGen','Hi3D','Ideogram 4.6','Kandinsky ImageSR','Kling 4.5','Kling 4.0','LTX Video','MAGI-2','Meshy','Meta Muse','MiniMax H3','OpenAI GPT Image 2.6','Patina','Pika H3 Flex','Pika','PixVerse V7','Pruna P-Video-2 Pro','Pruna P-Video','Quiver','Rodin 3D','SenseNova','Sonilo Music 1.5','Hy3D 3.6','Tripo','TypeSafe Jev','UltraTex','VEED','Viggle','VSR','WeVisOne-VL','YuE2','Breeze','Bria']
 prefix=next((x for x in prefixes if v==x or v.startswith(x+' ') or v.startswith(x+':')), '')
 if prefix:
  rest=v[len(prefix):].lstrip(': ')
  translated=pat.sub(lambda m:dict(phrases)[m[0]],rest)
  if translated==rest and rest:
   translated={'Avatar':'Avatar','Video':'Video','Image':'Bild','Material':'Material','Snapback':'Snapback','Dtype':'Datatyp'}.get(rest,rest)
  t=prefix+(': '+translated if translated else '')
 else:
  t=pat.sub(lambda m:dict(phrases)[m[0]],v)
  t={'Kling 4.0 Long Image':'Kling 4.0: lång bild','p-h3-image Conditioning':'p-h3-image: konditionering'}.get(v,t)
 if v=='Kling 4.0 Long Image':t='Kling 4.0: lång bild'
 if v=='HeyGen Voice 1.0 Instant Clone Text to Speech':t='HeyGen Voice 1.0: text till tal med direktkloning'
 if t==v and not prefix and v not in ('Recast Pro','Tencent HY'):continue
 put(sv,k,t)
 if t!=v:changes.append({'path':k,'en':v,'sv':t})

(p/'sv-nodeDefs.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print(len(changes))
