import json
from pathlib import Path
import polib
D=Path(__file__).parent
rows=json.loads((D/'live.json').read_text())
translations={
600:'KIRGIZISTAN',601:'UZBEKISTAN',602:'TADZJIKISTAN',603:'AFGHANISTAN',604:'TURKMENISTAN',605:'PAKISTAN',606:'MONGOLIET',607:'NYA ZEELAND',608:'ISLAND',609:'PORTUGAL',610:'POLEN',611:'MEXIKO',612:'INDONESIEN',613:'IRLAND',614:'BELGIEN',615:'NEDERLÄNDERNA',616:'LITAUEN',617:'LETTLAND',618:'ESTLAND',619:'BELARUS',620:'UKRAINA',621:'TURKIET',622:'ISRAEL',623:'ARGENTINA',624:'IRAN',625:'FINLAND',626:'SVERIGE',627:'NORGE',628:'LIBYEN',629:'IRAK',630:'SAUDIARABIEN',631:'TUNISIEN',632:'ALGERIET',633:'MAROCKO',634:'ETIOPIEN',635:'KENYA',636:'UGANDA',637:'KONGO-KINSHASA',638:'SENEGAL',639:'CHILE',640:'PERU',641:'COLOMBIA',642:'ECUADOR',643:'SYDKOREA',644:'DANMARK',645:'GREKLAND',646:'BULGARIEN',647:'RUMÄNIEN',648:'SCHWEIZ',649:'TJECKIEN',650:'SLOVAKIEN',651:'UNGERN',652:'ÖSTERRIKE',653:'KROATIEN',654:'VIETNAM',655:'THAILAND',
656:'Landsbygd',657:'Skrotgård',658:'Urbefolkningens stadsmiljö',659:'Afrikansk öken',660:'Utökad gård A',661:'Utökad gård B',662:'Skogsberg',663:'Skogskärr',664:'Vinterskog',665:'Kärr i vinterskog',666:'Ökenstäpp',667:'Bergig ökenstäpp',668:'Skogssavann',669:'Bergig skogssavann',670:'Industriområde för UFO',671:'Stadsmiljö med art déco',672:'Stadsmiljö för UFO',673:'Utökad stadsmiljö',674:'Hamn',675:'Hamn med pir',676:'Efterindustriellt område',677:'Bangård',678:'Gryningsstad A',679:'Gryningsstad B',680:'Berg i polarområde',681:'Berg i öken',682:'Atlantis + öken',683:'Mu + djungel',684:'Affärskvarter',685:'Gyllene utomjordisk bas',686:'Slumområden',687:'Risodling',688:'Slätter på tundran',689:'Trädbevuxna slätter',690:'Leriga slätter',691:'Kyliga slätter',692:'Sandiga slätter',693:'Alternativa sandiga slätter',694:'Tropiska slätter',695:'Ödemark',696:'Leriga klippor',697:'Trädbevuxna klippor',698:'Kyliga klippor',699:'Sandiga klippor',
}
assert set(translations)==set(range(600,700))
proposal=[];batch=[]
for i in range(600,700):
 r=rows[i]; source=(r.get('source') or {}).get('other',''); assert source
 proposal.append({'i':i,'key':r['key'],'source':source,'string_id':r['string_id'],'translation_id':r['translation_id'],'previous_target':(r.get('target') or {}).get('other','')})
 batch.append({'i':i,'t':translations[i]})
(D/'review-proposal-0600-0699.json').write_text(json.dumps(proposal,ensure_ascii=False,indent=2)+'\n')
(D/'batch-0600-0699.json').write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'OpenXcom Mods / Final Mod Pack','Report-Msgid-Bugs-To':'https://explore.transifex.com/openxcom/openxcom/','POT-Creation-Date':'','PO-Revision-Date':'2026-12-10 00:00+0100','Last-Translator':'Yeager','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for i in range(600,700):
 r=rows[i];source=(r.get('source') or {}).get('other','')
 po.append(polib.POEntry(msgid=source,msgstr=translations[i],msgctxt=r['key'],comment=f"Transifex row {i}"))
po.save(str(D/'final-mod-pack-reviewed-0600-0699.sv.po'))
# Compare case-insensitively because all country labels are uppercase; retain exact source and target evidence.
tm=polib.pofile('tools/swedish-tm/sv-transifex.po'); by_source={}
for e in tm:
 if e.msgstr: by_source.setdefault(e.msgid.casefold(),[]).append((e.msgid,e.msgstr))
matches=[];rejected=[]
for i in range(600,700):
 src=(rows[i].get('source') or {}).get('other',''); candidates=by_source.get(src.casefold(),[])
 for ms,mt in candidates:
  if translations[i].casefold()==mt.casefold():
   matches.append({'i':i,'source':src,'tm_source':ms,'tm_target':mt,'target':translations[i],'file':'tools/swedish-tm/sv-transifex.po','context_check':'Reviewed source/target in country or map-label context; case adapted to source.'})
  elif src.casefold() in {'port','commercial'}:
   rejected.append({'i':i,'source':src,'tm_source':ms,'tm_target':mt,'reason':'False friend or wrong sense for a map label.'})
(D/'tm-exact-matches-0600-0699.json').write_text(json.dumps(matches,ensure_ascii=False,indent=2)+'\n')
(D/'tm-rejected-0600-0699.json').write_text(json.dumps(rejected,ensure_ascii=False,indent=2)+'\n')
(D/'hunspell-input-0600-0699.txt').write_text('\n'.join(translations[i] for i in range(600,700))+'\n')
print('prepared',len(batch),'rows, case-normalized exact TM hits',len(matches),'rejected TM hits',len(rejected))
