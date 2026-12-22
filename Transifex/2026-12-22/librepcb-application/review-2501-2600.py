import json,csv,time
from pathlib import Path
import requests
D=Path(__file__).parent
rows=json.loads((D/'rows-live.json').read_text(encoding='utf-8'))
entries=rows[2500:2600]
assert len(entries)==100
changes={
2503: ('Det gick inte att läsa in paketen.', 'Make the plural object explicit in the error message.'),
2506: ('Ogiltigt val', 'Use the exact Swedish project TM translation for this selection error.'),
2533: ('(tryck på %1 för att välja en lödö i taget, %2 för att ändra numreringsläge, %3 för att avsluta)', 'Clarify the single-selection mode in this pad-renumbering tool.'),
2544: ('Hittade inget innehåll (t.ex. lödöar eller dokumentationspolygoner) som kan användas för att skapa kapslingskonturen. Lägg till åtminstone lödöarna innan du kör kommandot.', 'Improve the error text and use the domain term for package outline.'),
2548: ('Friområdet kan bara skapas om det finns en polygon eller cirkel som anger kapslingens kontur. Lägg därför till en sådan först.', 'Use consistent, domain-appropriate wording for the package outline.'),
2552: ('Det gick inte att minska filstorleken på den angivna STEP-filen. Originalfilen behålls oförändrad.', 'Clarify that minification reduces file size, not physical dimensions.'),
2567: ('Förhandsvisning', 'This is a very short part lifecycle status, so use the Swedish noun rather than the imperative verb.'),
2578: ('Informationen tillhandahålls av %1 via LibrePCB&nbsp;API. Se detaljer <a href="%2" style="color:black;">här</a>.', 'Fix the comma splice and retain placeholders, HTML, and the non-breaking space.'),
2588: ('Formulär', 'Translate the Qt widget label using the project TM; this is a noun, not the verb “form”.'),
2589: ('Export av en CSV-fil med komponenternas placeringar på kretskortet.', 'Translate pick-and-place as the component placement data exported for board assembly.'),
2596: ('Utdata för ovansidan:', 'Make the output-side field label natural Swedish.'),
2597: ('Utdata för undersidan:', 'Make the output-side field label natural Swedish.'),
2598: ('Kombinerad utdata:', 'Clarify that this is the combined output option.'),
}
env={x.split('=',1)[0]:x.split('=',1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.startswith('#')}
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
pre=[]
for n,(new,reason) in changes.items():
 r=rows[n-1]; url='https://rest.api.transifex.com/resource_translations/'+r['target_id']
 q=s.get(url,timeout=60);q.raise_for_status(); actual=q.json()['data']['attributes'].get('strings',{}).get('other','')
 expected=r['target_forms'].get('other','')
 if actual!=expected: raise SystemExit(f'Preflight mismatch row {n}: cached={expected!r}; API={actual!r}')
 pre.append((n,r,actual,new,reason))
for n,r,old,new,reason in pre:
 q=s.patch('https://rest.api.transifex.com/resource_translations/'+r['target_id'],json={'data':{'id':r['target_id'],'type':'resource_translations','attributes':{'strings':{'other':new}}}},timeout=60)
 if not q.ok: raise SystemExit(f'PATCH failed at {n}: {q.status_code} {q.text[:500]}')
 time.sleep(.15)
readback=[]
for n,r,old,new,reason in pre:
 q=s.get('https://rest.api.transifex.com/resource_translations/'+r['target_id'],timeout=60);q.raise_for_status(); actual=q.json()['data']['attributes'].get('strings',{}).get('other','')
 readback.append({'row':n,'id':r['id'],'target_id':r['target_id'],'old':old,'expected':new,'actual':actual,'match':actual==new,'reason':reason})
if not all(x['match'] for x in readback): raise SystemExit('API readback mismatch')
(D/'corrections-batch-2501-2600-proposed.json').write_text(json.dumps([{**x,'new':x['expected']} for x in readback],ensure_ascii=False,indent=2)+'\n')
(D/'corrections-batch-2501-2600-readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n')
with (D/'line-review-2501-2600.tsv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t',quoting=csv.QUOTE_MINIMAL)
 w.writerow(['row','string_id','context','source','target_after_review','forms_reviewed','change','review_note','api_readback'])
 rb={x['row']:x for x in readback}
 for n,r in enumerate(entries,2501):
  src=r['source_forms'].get('other',''); target=r['target_forms'].get('other','')
  z=rb.get(n)
  if z: target=z['actual']; note=z['reason']; changed=f"{z['old']} => {z['actual']}"
  else: note='Reviewed source, Swedish wording, UI context, placeholders, line breaks, and terminal punctuation; no correction needed.'; changed=''
  w.writerow([n,r['id'],r.get('context',''),src,target,','.join(r['target_forms'].keys()),changed,note,'verified' if z else 'no change'])
print(f'Reviewed {len(entries)}; submitted and read back {len(readback)} corrections.')
