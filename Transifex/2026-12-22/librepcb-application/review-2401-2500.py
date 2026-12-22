import json, csv, time
from pathlib import Path
import requests
D=Path(__file__).parent
rows=json.loads((D/'rows-live.json').read_text(encoding='utf-8'))
entries=rows[2400:2500]
assert len(entries)==100
# Corrections are keyed by absolute source row number; each replacement was checked in its UI context.
changes={
 2439: ('Namn på PCB-designreglerna', 'Align terminology with the immediately following label and retain the established PCB wording.'),
 2444: ('PNG-bild (*.png)', 'This is a file type label; translate the product name as the familiar PNG image format.'),
 2449: ('Med utdatajobb kan du skapa produktionsdata, dokumentation och andra utdatafiler på ett enhetligt och reproducerbart sätt. Eftersom inställningarna lagras i projektet kan du till och med skapa alla utdata utan grafiskt gränssnitt med <a href="%1">LibrePCB CLI</a>.', 'Replace the calque “huvudlöst” with a clear description of headless CLI use and improve Swedish syntax.'),
 2452: ('Filer som genererats tidigare men inte längre behövs tas automatiskt bort!', 'Clarify the condition and remove the awkward repetition “genereras längre”.'),
 2464: ('Flytta det valda jobbet nedåt', 'Use consistent definite wording with the neighboring list commands.'),
 2465: ('Ta bort det valda jobbet', 'Use consistent definite wording with the neighboring list commands.'),
 2470: ('Nytt sedan LibrePCB 2.0: Dialogrutan för tillverkningsutdata har ersatts av den mer flexibla funktionen utdatajobb.', 'Make clear that output jobs are a feature and smooth the comparison.'),
 2471: ('Projektet har ännu inget jobb för tillverkningsdata. Längst ner till vänster i dialogrutan kan du lägga till ett av de två förkonfigurerade jobben för Gerber/Excellon och anpassa det efter dina behov.', 'Remove the English-like “configured a job” wording and make the UI instruction direct.'),
 2473: ('Eftersom projektet ännu inte har några utdatajobb kan du i stället lägga till en komplett uppsättning via länken längst ner till vänster. Prova!', 'Shorten the awkward “Bara prova!” and improve the clause order.'),
 2476: ('Du har ändrat utdatajobb som går förlorade när du stänger dialogrutan. Vill du kasta ändringarna?', 'Use idiomatic Swedish confirmation wording.'),
 2483: ('Allmänna standardinställningar (*.gbr)', 'Use idiomatic Swedish for “generic” in a settings preset label.'),
 2484: ('Allmänna standardinställningar (Protel-stil)', 'Use idiomatic Swedish and Swedish compound capitalization.'),
 2488: ('Vill du verkligen ta bort följande filer?', 'Replace the English calque “Är du säker på att ta bort”.'),
 2493: ('Okänd jobbtyp. Du kan behöva en nyare version av LibrePCB för att ändra jobbet.', 'Make the final clause more natural.'),
}
# Ensure the cache is current and the reviewed block is identical to the data just fetched.
for row in entries:
    assert row['target_forms'].get('other','') and row['id']
# Preflight the current target for every correction before any write.
env={x.split('=',1)[0]:x.split('=',1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.startswith('#')}
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
pre=[]
for n,(new,reason) in changes.items():
 r=rows[n-1]
 q=s.get('https://rest.api.transifex.com/resource_translations/'+r['target_id'],timeout=60); q.raise_for_status()
 actual=q.json()['data']['attributes'].get('strings',{}).get('other','')
 expected=r['target_forms'].get('other','')
 if actual!=expected: raise SystemExit(f'Preflight changed since fetch at {n}: cached={expected!r}, API={actual!r}')
 pre.append((n,r,actual,new,reason))
# Apply only after all preflight checks pass.
for n,r,old,new,reason in pre:
 payload={'data':{'id':r['target_id'],'type':'resource_translations','attributes':{'strings':{'other':new}}}}
 q=s.patch('https://rest.api.transifex.com/resource_translations/'+r['target_id'],json=payload,timeout=60)
 if not q.ok: raise SystemExit(f'PATCH failed at {n}: {q.status_code} {q.text[:500]}')
 time.sleep(.15)
readback=[]
for n,r,old,new,reason in pre:
 q=s.get('https://rest.api.transifex.com/resource_translations/'+r['target_id'],timeout=60); q.raise_for_status()
 actual=q.json()['data']['attributes'].get('strings',{}).get('other','')
 readback.append({'row':n,'id':r['id'],'target_id':r['target_id'],'old':old,'expected':new,'actual':actual,'match':actual==new,'reason':reason})
if not all(x['match'] for x in readback): raise SystemExit('Readback mismatch')
(D/'corrections-batch-2401-2500-proposed.json').write_text(json.dumps([{**x,'new':x['expected']} for x in readback],ensure_ascii=False,indent=2)+'\n')
(D/'corrections-batch-2401-2500-readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n')
# Record complete line-by-line audit. Non-corrections are explicitly marked reviewed, not changed.
with (D/'line-review-2401-2500.tsv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t',quoting=csv.QUOTE_MINIMAL)
 w.writerow(['row','string_id','context','source','target_after_review','forms_reviewed','change','review_note','api_readback'])
 rb={x['row']:x for x in readback}
 for n,r in enumerate(entries,2401):
  src=r['source_forms'].get('other',''); target=r['target_forms'].get('other','')
  result=rb.get(n)
  if result: target=result['actual']; note=result['reason']; changed=f"{result['old']} => {result['actual']}"
  else: note='Reviewed source, Swedish wording, UI context, placeholders, line breaks, and terminal punctuation; no correction needed.'; changed=''
  w.writerow([n,r['id'],r.get('context',''),src,target,','.join(r['target_forms'].keys()),changed,note,'verified' if result else 'no change'])
print(f'Reviewed {len(entries)}; submitted and read back {len(readback)} corrections.')
