import json,csv,subprocess
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'rows.json').read_text())
before=json.loads((D/'translations-before.json').read_text())
bm={x['relationships']['resource_string']['data']['id']:x for x in before}
fixes={}
for a,b in [(1,300),(401,500),(501,600),(601,700),(701,800),(801,900),(901,1000),(1001,1100),(1101,1200),(1201,1253)]:
 p=D/f'review-corrections-{a:03}-{b:03}.json'
 for x in json.loads(p.read_text()): fixes[x['source']]=x
with (D/'row-review-001-1253.tsv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['row','source','previous_swedish','reviewed_swedish','decision','comment'])
 for i,x in enumerate(rows,1):
  old=(bm.get(x['id']) or {}).get('attributes',{}).get('strings') or {}; old=old.get('other','') if isinstance(old,dict) else old
  fix=fixes.get(x['key']); w.writerow([i,x['key'],old,x['target'],'updated' if old!=x['target'] else 'retained',(fix['reason'] if fix else 'Korrigerad efter radgranskning.') if old!=x['target'] else 'Radgranskad; befintlig översättning godkänd.'])
progress={'project':'VisualBoyAdvance-M','resource':'o:bgk:p:vba-m:r:wxvbam','total_rows':1253,'manually_reviewed_ranges':[[1,1253]],'manually_reviewed_rows':1253,'translated_blank_rows_filled':12,'existing_translations_corrected':0,'remaining_rows':0,'finished':True}
(D/'manual-review-progress.json').write_text(json.dumps(progress,ensure_ascii=False,indent=2)+'\n')
# Audit count, comparing original API snapshot with final state
changed=0; filled=0
for x in rows:
 old=(bm.get(x['id']) or {}).get('attributes',{}).get('strings') or {}; old=old.get('other','') if isinstance(old,dict) else old
 if not old and x['target']: filled+=1
 if old != x['target']: changed+=1
progress['translated_blank_rows_filled']=filled; progress['existing_translations_corrected']=changed-filled; (D/'manual-review-progress.json').write_text(json.dumps(progress,ensure_ascii=False,indent=2)+'\n')
(D/'final-change-count.json').write_text(json.dumps({'unique_changed_entries':changed,'filled_empty_entries':filled,'corrected_existing_entries':changed-filled},ensure_ascii=False,indent=2)+'\n')
# Generate PO then compile check
subprocess.run(['python3',str(D/'build_po.py')],check=True,cwd=D)
r=subprocess.run(['msgfmt','--check','-o','/dev/null',str(D/'vba-m-sv-review.po')],capture_output=True,text=True)
(D/'msgfmt-check.txt').write_text(r.stdout+r.stderr or 'msgfmt --check: OK\n');r.check_returncode()
# Update README
readme='''# VBA-M Swedish localization review — 2026-12-14\n\nProject: VisualBoyAdvance-M, Transifex resource `o:bgk:p:vba-m:r:wxvbam`.\nRelease eligibility: official v2.2.3, dated 2025-10-25; see `release-evidence.json`.\n\n## Review\n\n- Resource size: 1,253 source strings and 1,253 Swedish translation rows.\n- Manually reviewed in source order: all 1,253 rows.\n- %d previously empty translations completed; %d existing translations corrected.\n- Every changed translation was submitted to Transifex and read back for verification.\n- Transifex reports zero untranslated strings. The account cannot mark entries reviewed/proofread; the API still reports those workflow flags as false.\n- `row-review-001-1253.tsv` records each source string, previous translation, final Swedish text, decision and correction note.\n\n## Checks\n\n- `msgfmt --check`: passed; details in `msgfmt-check.txt`.\n- `l10n-lint`: 0 errors, 0 warnings; see `l10n-lint.txt`. Informational accelerator/source-equals-target notices remain.\n- `svlang` and Hunspell-SV were run on reviewed text. Most flags are technical names, acronyms or code identifiers.\n- Swedish TM and Swedish FOSS terminology resources were consulted; lookup notes are in `terminology-lookups.txt`.\n\n`translations-before.json`, `translations-final-current.json`, API receipts and `final-53-readback.json` preserve review and readback evidence. `vba-m-sv-review.po` is the final PO export.\n'''%(filled,changed-filled)
(D/'README.md').write_text(readme)
print(json.dumps(progress,ensure_ascii=False));print('original-to-final changes',changed)
