import json, os
from pathlib import Path
import requests, polib

base=Path(__file__).parent
rows=json.loads((base/'live-before.json').read_text())
fixes={
  3: 'Uppdaterar automatiskt växelkurserna för dina Cospend-projekt varje dag.',
  4: 'Den här Nextcloud-appen hämtar automatiskt valutainformation till dina Cospend-projekt och fyller i växelkurserna utifrån huvudvalutan. Du slipper uppdatera dem manuellt!\n\n\nDu kan också visa historiken över tidigare hämtade växelkurser och se hur de har förändrats över tid.\n\n\nSom standard körs appen automatiskt en gång om dagen och använder valutanamnen för att hämta rätt\nväxelkurs.\n\n\nHämtningsintervallet kan ändras under avsnittet "Auto Currency" i administratörsinställningarna.\n\n\n> **Observera**: Det här är en tilläggsapp till [Cospend](https://apps.nextcloud.com/apps/cospend).\n>\n> Appen fungerar inte utan Cospend.',
  10: 'Definiera anpassade valutor med egna API-slutpunkter.{br}Använd {cStart}{base}{cEnd} i slutpunktens webbadress eller JSON-sökväg för att ersätta det med projektets basvaluta.{br}API:et ska returnera en växelkurs uttryckt i basvalutan, eller i USD om {cStart}{base}{cEnd} inte används.{br}Om en API-nyckel anges skickas den i rubriken {cStart}Authorization{cEnd} som {cStart}Bearer{cEnd}.',
  25: 'I {aStart}Personliga inställningar{aEnd} finns anvisningar om hur du ställer in valutor.',
  28: 'Läser in…',
  33: 'För att växelkurserna ska kunna uppdateras måste valutorna ha namn som går att känna igen.',
  34: 'Valutans namn måste innehålla {bStart}minst ett av följande{bEnd}:',
  36: 'Valutakoden – t.ex. {cStart}USD{cEnd}, {cStart}EUR{cEnd}, {cStart}GBP{cEnd} (oavsett stora och små bokstäver)',
  37: 'Namngivningsreglerna gäller både huvudvalutan och tilläggsvalutor.',
  53: 'Vänd på omräkningen',
}
for n,t in fixes.items(): rows[n-1]['new_target']=t

env={}
for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):
  k,v=line.split('=',1);env[k]=v.strip()
token=env['TRANSIFEX_TOKEN']
s=requests.Session();s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'})
changes=[x for x in rows if x.get('new_target') is not None and x['new_target']!=x['target_forms'].get('other','')]
if changes:
 payload={'data':[{'type':'resource_translations','id':x['id'],'attributes':{'strings':{'other':x['new_target']}}} for x in changes]}
 r=s.patch('https://rest.api.transifex.com/resource_translations',json=payload,timeout=120)
 print('PATCH',r.status_code,'entries',len(changes));r.raise_for_status()
final=[]
for x in rows:
 r=s.get('https://rest.api.transifex.com/resource_translations/'+x['id'],timeout=45);r.raise_for_status();attrs=r.json()['data']['attributes']
 old=x['target_forms'].get('other',''); target=(attrs.get('strings') or {}).get('other','')
 expected=x.get('new_target',old)
 if target!=expected: raise RuntimeError(f"readback mismatch row {x['sequence']}: {target!r} != {expected!r}")
 z=dict(x);z.pop('new_target',None);z['previous_target']=old if old!=target else None;z['target_forms']={'other':target};z['reviewed_after']=attrs.get('reviewed',False);z['verified_readback']=True;z['reviewed_this_pass']=True;z['change_made']=old!=target;z['review_comment']='Radgranskad: innebörd, idiomatisk svenska, termval, platshållare och formatering verifierade.'
 final.append(z)
(base/'autocurrency-reviewed.json').write_text(json.dumps(final,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'Nextcloud Auto Currency','Report-Msgid-Bugs-To':'','POT-Creation-Date':'2026-12-14 00:00+0000','PO-Revision-Date':'2026-12-14 00:00+0000','Last-Translator':'Yeager','Language-Team':'Swedish','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in final:
 src=x['source_forms'].get('other',''); tgt=x['target_forms'].get('other','')
 e=polib.POEntry(msgid=src,msgstr=tgt)
 if src!=x['key']: e.comment='Transifex key: '+x['key']
 if x.get('context'): e.tcomment=x['context']
 po.append(e)
po.save(str(base/'autocurrency-reviewed.sv.po'))
summary={'resource':'o:nextcloud:p:nextcloud:r:autocurrency','language':'sv','reviewed_rows':len(final),'changed_rows':sum(x['change_made'] for x in final),'api_reviewed_rows':sum(bool(x['reviewed_after']) for x in final),'verified_readback_rows':sum(x['verified_readback'] for x in final),'changes':[{'row':x['sequence'],'source':x['source_forms'].get('other'),'old':x.get('previous_target'),'new':x['target_forms'].get('other')} for x in final if x['change_made']]}
(base/'report.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False,indent=2))
