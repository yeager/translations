import json
from pathlib import Path
import polib
D=Path(__file__).parent
rows=json.loads((D/'live.json').read_text())
translations={
300:'Optronik',
301:'Optronik är vidareutvecklad elektronik som överför information med ljus i stället för elektroner. Därför är tekniken mycket snabbare och betydligt energieffektivare.',
302:'Syntetiska muskler',
303:'Syntetiska muskler',
304:'Utvinning av syntetiska muskler',
305:'Syntetiska muskler är en bionisk pseudovävnad med enastående egenskaper. De fungerar som vanlig muskelvävnad men är mycket starkare i förhållande till sin massa. De kan inte framställas från grunden inom rimlig tid, men kan utvinnas ur Muton-kroppar.',
306:'Stadsmiljö',
307:'Civilist',308:'Civilist',309:'Civilist',310:'Civilist',311:'Civilist',312:'Civilist',313:'Civilist',314:'Civilist',
315:'Lasrar har varit kända i årtionden, men utomjordisk teknik gör det möjligt att konstruera och använda praktiska laservapen. De är på de flesta sätt överlägsna kinetiska vapen.',
316:'Gaussvapen har en kraftfull spole som driver iväg små projektiler med elektromagnetisk kraft. Gaussprojektiler rör sig mycket snabbare än vanliga kulor och är därför betydligt kraftfullare. Räckvidden är däremot ganska kort eftersom projektilerna snabbt brinner upp i atmosfären. Den extrema värme som Gaussvapen alstrar gör att de inte kan avfyras automatiskt.',
317:'Den mest avancerade varianten av Gaussvapen, med effektivare kylning och energihantering.',
318:'Utomjordiskt lasergevär',319:'Magasin till utomjordiskt lasergevär',
320:'Det här lätta geväret är ett mångsidigt och kraftfullt laservapen som utomjordingarna använder i krig och för att sprida skräck.',
321:'Det här lilla, effektiva batteriet används för att driva utomjordiska laservapen.',
322:'Inuvik',323:'New Orleans',324:'Barrow',325:'Tiksi',326:'Hammerfest',327:'Kaujuitoq',328:'São Paulo',329:'Maracaibo',330:'Belo Horizonte',331:'Recife',332:'Salvador',333:'Fortaleza',334:'Guayaquil',335:'Manaus',336:'La Paz',337:'Cayenne',338:'Cartagena',339:'Belém',340:'Porto Alegre',341:'Asunción',342:'Falklandsöarna',343:'Georgetown',344:'Anchorage',345:'Juneau',346:'Seattle',347:'Detroit',348:'San Francisco',349:'Miami',350:'Orlando',351:'Houston',352:'Philadelphia',353:'Atlanta',354:'Phoenix',355:'San Diego',356:'Norfolk',357:'Charleston',358:'Boston',359:'Indianapolis',360:'Corpus Christi',361:'Denver',362:'Portland',363:'Memphis',364:'Las Vegas',365:'El Paso',366:'Minneapolis',367:'Salt Lake City',368:'Toronto',369:'Winnipeg',370:'Halifax',371:'Guadalajara',372:'Guatemala',373:'Santo Domingo',374:'Monterrey',375:'Chihuahua',376:'Fort Severn',377:'Panama',378:'Kansas City',379:'Edmonton',380:'Managua',381:'Saskatoon',382:'Cancún',383:'Bermuda',384:'Jamaica',385:'Québec',386:'Goose Bay',387:'Yellowknife',388:'Tijuana',389:'Lissabon',390:'Barcelona',391:'Aten',392:'Glasgow',393:'Cork',394:'Dublin',395:'Lyon',396:'Marseille',397:'Brest',398:'Warszawa',399:'Odesa',
}
assert set(translations)==set(range(300,400))
proposal=[];batch=[]
for i in range(300,400):
 r=rows[i]; source=(r.get('source') or {}).get('other','')
 assert source, (i,r)
 proposal.append({'i':i,'key':r['key'],'source':source,'string_id':r['string_id'],'translation_id':r['translation_id'],'previous_target':(r.get('target') or {}).get('other','')})
 batch.append({'i':i,'t':translations[i]})
(D/'review-proposal-0300-0399.json').write_text(json.dumps(proposal,ensure_ascii=False,indent=2)+'\n')
(D/'batch-0300-0399.json').write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'OpenXcom Mods / Final Mod Pack','Report-Msgid-Bugs-To':'https://explore.transifex.com/openxcom/openxcom/','POT-Creation-Date':'','PO-Revision-Date':'2026-12-10 00:00+0100','Last-Translator':'Yeager','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for i in range(300,400):
 r=rows[i];source=(r.get('source') or {}).get('other','')
 po.append(polib.POEntry(msgid=source,msgstr=translations[i],msgctxt=r['key'],comment=f"Transifex row {i}"))
po.save(str(D/'final-mod-pack-reviewed-0300-0399.sv.po'))
(D/'tm-exact-matches-0300-0399.json').write_text('[]\n')
print('prepared',len(batch),'rows')
