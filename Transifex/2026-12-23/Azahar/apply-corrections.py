import json,pathlib,requests,time
D=pathlib.Path(__file__).parent; rows=json.loads((D/'rows-live.json').read_text(encoding='utf-8')); changes={
137:('Tilldela %1$s %2$s','Translate the dialog title; “tilldela” matches the following input-assignment strings.'),
139:('Inmatningstilldelning','Use a natural Swedish UI term instead of the calque “inmatningsbindning”.'),
140:('Tryck på en knapp eller rör ett reglage för att tilldela inmatningen till %1$s.','Use natural Swedish and consistent controller-assignment terminology.'),
388:('Automatisk','Translate the Swedish UI option instead of leaving the English label “Auto”.'),
567:('Varning: Sparade tillstånd ersätter INTE spelsparningar och är inte avsedda att vara tillförlitliga.\\n\\nAnvänd på egen risk!','Correct the imperative and align the game-save warning terminology.'),
1397:('Automatisk mappning misslyckades. Handkontrollen kanske saknar en motsvarande mappning','Match the source’s lack of terminal punctuation.'),
167:('Ange adressen till Artic Setup Tool','Add the definite article in this natural Swedish field label.'),
1771:('Obs: När du byter språk tillämpas dina inställningar.','Preserve the source colon and clarify the Swedish sentence.'),
1880:('<p>Azahar behöver unika konsoldata och firmwarefiler från en riktig konsol för att kunna använda vissa funktioner.<br>Sådana filer och data kan konfigureras med <a href=https://github.com/azahar-emu/ArticSetupTool>Azahar Artic Setup Tool</a><br>Obs:<ul><li><b>Den här åtgärden installerar konsolspecifika data i Azahar. Dela inte dina användar- eller NAND-mappar efter konfigurationen!</b></li><li>Under konfigurationen ansluter Azahar till konsolen där verktyget körs. Du kan koppla från konsolen senare under fliken System i emulatorns inställningar.</li><li>Använd inte Azahar och din 3DS-konsol online samtidigt efter att systemfilerna har konfigurerats, eftersom det kan orsaka problem.</li><li>Du måste konfigurera en äldre 3DS-modell först för att konfigurationen av en nyare 3DS-modell ska fungera (vi rekommenderar att du konfigurerar båda).</li><li>Båda konfigurationslägena fungerar oavsett modell på konsolen som kör konfigurationsverktyget.</li></ul><hr></p>','Translate the untranslated HTML help string, preserve all markup and all five list items.'),
1920:('Varning: Sparade tillstånd ersätter INTE sparningar som görs i programmet och är inte avsedda att vara tillförlitliga.\n\nAnvänd på egen risk!','Restore the missing second sentence and blank line; match the source’s uppercase emphasis and exclamation mark.'),
}
T=next(x.split('=',1)[1].strip().strip('"\'') for x in pathlib.Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();s.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}); pre=[]
for n,(new,reason) in changes.items():
 r=rows[n-1];q=s.get('https://rest.api.transifex.com/resource_translations/'+r['target_id'],timeout=60);q.raise_for_status();old=q.json()['data']['attributes'].get('strings',{});assert old==r['target_forms'],(n,old,r['target_forms']); pre.append((n,r,old,new,reason))
for n,r,old,new,reason in pre:
 q=s.patch('https://rest.api.transifex.com/resource_translations/'+r['target_id'],json={'data':{'id':r['target_id'],'type':'resource_translations','attributes':{'strings':{**old,'other':new},'reviewed':True}}},timeout=60)
 if not q.ok: raise SystemExit(f'PATCH failed row {n}: {q.status_code} {q.text[:500]}')
 time.sleep(.15)
readback=[]
for n,r,old,new,reason in pre:
 q=s.get('https://rest.api.transifex.com/resource_translations/'+r['target_id'],timeout=60);q.raise_for_status();a=q.json()['data']['attributes'];actual=a.get('strings',{});rec={'row':n,'id':r['id'],'target_id':r['target_id'],'old':old,'expected':{**old,'other':new},'actual':actual,'match':actual=={**old,'other':new},'reviewed':a.get('reviewed'),'reason':reason};readback.append(rec)
if not all(x['match'] for x in readback):raise SystemExit('translation API readback mismatch')
(D/'corrections-readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n')
(D/'corrections-proposed.json').write_text(json.dumps([{**x,'new':x['expected']} for x in readback],ensure_ascii=False,indent=2)+'\n')
byid={x['id']:x for x in readback}
for r in rows:
 if r['id'] in byid:r['target_forms']=byid[r['id']]['actual'];r['reviewed']=byid[r['id']]['reviewed']
(D/'rows-live.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'updated':len(readback),'reviewed':sum(bool(x['reviewed']) for x in readback),'rows':[x['row'] for x in readback]},ensure_ascii=False))
