import json,pathlib
p=pathlib.Path(__file__).parent
live=json.load(open(p/'passman-live-joined.json'))
rows=live[:40]
fixes={
 '7d6935c9a4f90f7b69ec2260c6c057d':({'other':'Det gick inte att spara fältet.'},'Källan avser ett fält i inställningarna; idiomatisk svensk feltext med korrekt bestämd form.'),
 'b1746a889bfc999e6dab085836accf4c':({'other':'%1$s har uppdaterats av %2$s'},'Undviker könsböjning eftersom platshållaren kan beteckna olika Passman-poster; aktiv perfektum är naturlig aktivitetslogg.'),
 '8da674507f5816dc2b7ef52171e03645':({'other':'Du döpte om %1$s till %2$s'},'Enkel preteritum blir konsekvent med de närliggande aktivitetsraderna ”Du skapade” och ”Du uppdaterade”.'),
 '9d8af703afc0891f25ee60aec3682234':({'other':'%1$s har återställts av %2$s'},'Undviker könsböjning för den generiska platshållaren och använder idiomatisk passivform.'),
 '2b87fbf4dddb472c10969ee7829e05b2':({'other':'Lösenordet för %1$s har gått ut. Uppdatera det nu.'},'Delar upp två huvudsatser korrekt och återger renew i lösenordshanteringskontext som att uppdatera lösenordet.'),
 '227fd4bc0ad425599faaa3c03f8e1195':({'other':'Lösenorden stämmer inte överens'},'”Stämmer inte överens” är idiomatisk svenska och undviker det engelskpåverkade verbet ”matchar”.'),
 '79e48a8b4aed200e3ae993750cfc4b90':({'other':'Inloggningsuppgiften har skapats!'},'Källsträngen står i singular; måltexten rättas från plural till singular.'),
 '69e7c271c78fd52ab88630bd88c84793':({'other':'Inloggningsuppgiften har tagits bort'},'Källsträngen står i singular; måltexten rättas från plural till singular.'),
 'aa30aa5dc2532cad0e081f7e375852cb':({'other':'Inloggningsuppgiften har uppdaterats'},'Källsträngen står i singular; måltexten rättas från plural till singular.'),
 '7e0cf0b981620ce27cbb5b2ad01a9796':({'other':'Inloggningsuppgiften har återställts'},'Källsträngen står i singular; måltexten rättas från plural till singular.'),
 'd5390ce82d07fe292c4a92cbdfc27c78':({'other':'Inloggningsuppgiften har raderats permanent'},'Källsträngen står i singular; ”raderats permanent” återger att posten förstörts oåterkalleligt.'),
 '579141b574ffa03c2c9c565857386871':({'other':'Det gick inte att hämta filen. Du saknar förmodligen tillräcklig behörighet'},'Delar upp två huvudsatser som tidigare felaktigt fogats med komma; feltexten blir naturlig svenska.'),
}
result=[]
for row in rows:
 suffix=row['source_id'].rsplit(':s:',1)[-1]
 if suffix in fixes:
  target,rationale=fixes[suffix]
 else:
  target=row['target'];rationale='Radgranskad mot källtext, occurrences och Passman-kontext. Befintlig svenska är korrekt och platshållare/grammatik bevaras.'
 assert set(target)==set(row['source'])
 result.append({**row,'target':target,'review_decision':'correct' if target!=row['target'] else 'retain','review_rationale':rationale,'verified_readback':False})
report={'project':'Nextcloud Passman','resource':'passman','resource_id':'o:nextcloud:p:nextcloud:r:passman','review_date':'2026-12-14','batch_number':1,'row_count':len(result),'form_count':sum(len(r['source']) for r in result),'rows':result}
(p/'passman-reviewed-batch-001-proposals.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(result),'rows; corrections',sum(r['review_decision']=='correct' for r in result))
