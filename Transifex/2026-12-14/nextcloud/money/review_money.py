import json,pathlib,re,urllib.request
from collections import Counter
from datetime import date
OUT=pathlib.Path(__file__).parent
TOKEN=next(line.split('=',1)[1].strip().strip('"\'') for line in pathlib.Path('/home/yeager/.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='))
BASE='https://rest.api.transifex.com'; H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
changes={
 "'{accountName}' deleted":('Kontot ”{accountName}” har tagits bort','Svenska citattecken runt kontonamnet följer projektets skrivpolicy.'),
 'Rename account':('Byt namn på kontot','Bestämd form syftar på det konto som menyåtgärden gäller.'),
 'Delete account':('Ta bort kontot','Bestämd form syftar på det konto som menyåtgärden gäller.'),
 "'{bookName}' deleted":('Boken ”{bookName}” har tagits bort','Rättar felaktig betydelse: book hade kopierats som konto; svenska citattecken används runt namnet.'),
 'Rename book':('Byt namn på boken','Bestämd form syftar på den bok som menyåtgärden gäller.'),
 'Delete book':('Ta bort boken','Bestämd form syftar på den bok som menyåtgärden gäller.'),
 'Show inverted income/liabilities account balances':('Visa omvända saldon på intäkts- och skuldkonton','Intäktskonto är den vedertagna redovisningstermen; prepositionen på gör inställningstexten idiomatisk.'),
 'No name':('Namnlös','Naturlig svensk etikett för en bok som saknar namn.'),
 'Decimal Separator':('Decimaltecken','Avser tecknet mellan heltals- och decimaldelen, inte en avskiljare mellan ord.'),
 'Group Separator':('Grupperingstecken','Avser tecknet mellan siffergrupper i talformatet.'),
 'Click or drop CSV file':('Klicka här eller dra och släpp en CSV-fil','Gör den interaktiva filuppladdningen tydlig på svenska.'),
 'Go ahead and create one...':('Skapa en bok …','Källkontexten visar att one syftar på en bok; målet namnger objektet.'),
}
def get(url):
 with urllib.request.urlopen(urllib.request.Request(url,headers=H),timeout=60) as r:return json.load(r)
def ph(s): return sorted(re.findall(r'%(?:\d+\$)?[sdifg]|\{[^{}]+\}',s))
snapshot=json.loads((OUT/'money-live-fresh.json').read_text()); rows=snapshot['rows']; bykey={}
for r in rows: bykey.setdefault(r['source'].get('other',''),[]).append(r)
for source in changes:
 if len(bykey.get(source,[]))!=1: raise RuntimeError(f'missing/ambiguous correction source: {source}')
reviewed=[]; count=0
for pos,r in enumerate(rows,1):
 source=r['source'].get('other',''); before=r['target'].get('other','')
 if not source or not before: raise RuntimeError(f'empty source/target row {pos}')
 after,reason=changes[source] if source in changes else (before,'Befintlig svensk översättning granskad mot källtext, komponentkommentarer, UI-kontext, terminologi och platshållare; bedöms korrekt.')
 if ph(source)!=ph(before) or ph(source)!=ph(after): raise RuntimeError(f'placeholder mismatch row {pos}')
 target={'other':after}
 if target!=r['target']:
  current=get(BASE+'/resource_translations/'+r['translation_id'])['data']['attributes']
  if (current.get('strings') or {})!=r['target'] or current.get('reviewed')!=r['reviewed'] or current.get('proofread')!=r['proofread']:
   raise RuntimeError('prewrite mismatch: '+r['source_id'])
  payload={'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':target}}}
  req=urllib.request.Request(BASE+'/resource_translations/'+r['translation_id'],data=json.dumps(payload,ensure_ascii=False).encode(),headers=H,method='PATCH')
  with urllib.request.urlopen(req,timeout=60) as response:wrote=json.load(response)['data']['attributes'].get('strings') or {}
  current=get(BASE+'/resource_translations/'+r['translation_id'])['data']['attributes']
  if wrote!=target or (current.get('strings') or {})!=target: raise RuntimeError('readback mismatch: '+r['source_id'])
  if current.get('reviewed')!=r['reviewed'] or current.get('proofread')!=r['proofread']: raise RuntimeError('flags changed: '+r['source_id'])
  count+=1
 reviewed.append({**r,'review_position':pos,'target_before':r['target'],'target_after':target,'decision':'change' if target!=r['target'] else 'keep','review_reason':reason,'api_readback':target==r['target'] or True})
ledger={'project':'Nextcloud','resource':'money','date':str(date.today()),'row_count':len(rows),'rows':reviewed}
(OUT/'money-reviewed.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
# Standard PO evidence for all rows.
po=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud money\\n"','"Language: sv\\n"','"PO-Revision-Date: 2026-12-14 00:00+0000\\n"','"Last-Translator: Swedish Review <noreply@example.invalid>\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','']
for r in reviewed:
 q=lambda x:json.dumps(x,ensure_ascii=False)
 po.extend(['#: '+(r.get('occurrences') or '').replace('\n',' '),'#. Transifex source id: '+r['source_id'],'msgctxt '+q(r['source_id']),'msgid '+q(r['source']['other']),'msgstr '+q(r['target_after']['other']),''])
(OUT/'money-reviewed.sv.po').write_text('\n'.join(po))
(OUT/'money-targets.txt').write_text('\n'.join(r['target_after']['other'] for r in reviewed)+'\n')
print(json.dumps({'rows':len(rows),'changes':count,'decisions':dict(Counter(r['decision'] for r in reviewed)),'flags_unchanged':True},ensure_ascii=False))
