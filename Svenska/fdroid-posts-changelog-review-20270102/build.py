from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
'Added option to contribute to Mozilla Location Services (MLS).':'La till ett alternativ för att bidra till Mozilla Location Services (MLS).',
'Changed upload progress to report in percentage instead of parts.':'Ändrade visningen av uppladdningsförloppet till procent i stället för delar.',
'Added new languages: Hungarian, Italian and Spanish :)':'La till nya språk: ungerska, italienska och spanska :)',
'Added option to clear all data stored locally excluding configuration.':'La till ett alternativ för att rensa alla lokalt lagrade data utom konfigurationen.',
'Added display short and long cid for LTE networks.':'La till visning av kort och långt CID för LTE-nät.',
'Added database refresh after import from file - restart no longer needed.':'La till databasuppdatering efter import från fil. En omstart behövs inte längre.',
'Fixed folder not created when exporting database or preferences to file.':'Rättade ett fel som gjorde att mappen inte skapades vid export av databasen eller inställningarna till fil.',
'Improved error handling.':'Förbättrade felhanteringen.',
'Fixed sending PGP encrypted messages from quick reply':'Rättade ett fel vid sändning av PGP-krypterade meddelanden från snabbsvar',
}
entries={e.msgid:e for e in po if not e.obsolete}
focus=polib.POFile();focus.metadata=po.metadata
ledger=[]
prior={x['source']:x for x in json.loads((p/'changes.json').read_text())} if (p/'changes.json').exists() else {}
for k,v in replacements.items():
 e=entries[k]
 assert not e.fuzzy
 before=prior[k]['before'] if e.msgstr==v and k in prior else e.msgstr
 assert before!=v
 ledger.append(dict(source=k,before=before,after=v))
 e.msgstr=v;focus.append(e)
po.save(str(p/'candidate.po'))
focus.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(e.msgstr for e in focus)+'\n')
(p/'changes.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
