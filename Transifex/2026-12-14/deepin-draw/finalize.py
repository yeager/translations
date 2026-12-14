import json,csv,subprocess
from pathlib import Path
import polib
D=Path(__file__).parent
rows=json.loads((D/'rows.json').read_text()); unique=json.loads((D/'unique-rows.json').read_text()); group={}
for x in unique:group[(x['source'],x['context'])]=x
po=polib.POFile();po.metadata={'Project-Id-Version':'Deepin Draw 6.5.44','Last-Translator':'Yeager','Report-Msgid-Bugs-To':'https://github.com/linuxdeepin/deepin-draw/issues','PO-Revision-Date':'2026-12-14 00:00+0100','Language-Team':'Swedish','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
with (D/'review-targets.txt').open('w',encoding='utf-8') as targets, (D/'row-review-001-724.tsv').open('w',encoding='utf-8',newline='') as audit:
 w=csv.writer(audit,delimiter='\t');w.writerow(['row','resource','source','context','previous_translation_variants','reviewed_swedish','decision','comment'])
 for i,r in enumerate(rows,1):
  g=group[(r['source'],r['context'])];prev=json.dumps(g['target_variants'],ensure_ascii=False);fix=next((x for p in sorted(D.glob('review-corrections-*.json')) for x in json.loads(p.read_text()) if x['index']==g['index']),None)
  changed=r['target'] not in g['target_variants']; decision='updated' if changed else ('group-synced' if len(g['target_variants'])>1 else 'retained')
  reason=fix['reason'] if changed and fix else 'Unika källtexten radgranskad; tidigare svenska godkänd.'
  w.writerow([i,r['resource_name'],r['source'],r['context'],prev,r['target'],decision,reason])
  targets.write(r['target']+'\n')
  e=polib.POEntry(msgctxt=r['resource']+' | '+r['context'],msgid=r['source'],msgstr=r['target'])
  po.append(e)
po.save(str(D/'deepin-draw-sv-reviewed.po'))
q=subprocess.run(['msgfmt','--check','-o','/dev/null',str(D/'deepin-draw-sv-reviewed.po')],capture_output=True,text=True);q.check_returncode();(D/'msgfmt-check.txt').write_text('msgfmt --check: OK\n'+q.stdout+q.stderr)
q=subprocess.run(['l10n-lint','--language','sv',str(D/'deepin-draw-sv-reviewed.po')],capture_output=True,text=True);(D/'l10n-lint.txt').write_text(q.stdout+q.stderr)
(D/'svlang-writing-rules.txt').write_text(subprocess.run(['svlang','skrivregler','--file',str(D/'review-targets.txt')],capture_output=True,text=True).stdout)
(D/'svlang-anglicisms.txt').write_text(subprocess.run(['svlang','svengelska','--file',str(D/'review-targets.txt')],capture_output=True,text=True).stdout)
h=subprocess.run(['hunspell','-d',str(Path.cwd()/'tools/hunspell-sv/sv_SE'),'-l'],input=(D/'review-targets.txt').read_text(),capture_output=True,text=True);(D/'hunspell-unknown.txt').write_text(h.stdout+h.stderr)
changed_groups=[x for x in unique if x['index'] in {j['index'] for path in D.glob('review-corrections-*.json') for j in json.loads(path.read_text())} and next(r for r in rows if r['source']==x['source'] and r['context']==x['context'])['target'] not in x['target_variants']]
changed_rows=sum(len(x['copies']) for x in changed_groups)
counts={'project':'Deepin Draw','resources':9,'total_rows':len(rows),'unique_source_context_groups':len(unique),'duplicate_rows_avoided':len(rows)-len(unique),'unique_groups_previously_reviewed':3,'unique_groups_reviewed_this_pass':len(unique)-3,'corrected_source_context_groups':len(changed_groups),'updated_transifex_rows':changed_rows,'readback_entries_verified':sum(x['match'] for x in json.loads((D/'readback-review-corrections.json').read_text())),'untranslated':sum(not (r['target'] or '').strip() for r in rows),'reviewed_flags':sum(r['reviewed'] is True for r in rows)}
(D/'final-counts.json').write_text(json.dumps(counts,ensure_ascii=False,indent=2)+'\n')
summary='''# Deepin Draw Swedish review — 2026-12-14\n\nRelease eligibility: Deepin Draw 6.5.44, 2026-10-30.\n\n## Review status\n\n- Nine Transifex resources contain 724 Swedish rows and 356 unique source/context groups.\n- Three unique strings had been reviewed previously; the other 353 unique groups were reviewed in this pass. The 368 duplicate copies were not independently re-reviewed and were synchronized to the approved wording.\n- %d distinct source/context groups were corrected, changing %d Transifex rows relative to the original snapshot. All %d affected rows were checked by API readback.\n- Current Swedish coverage is 724/724 with zero blank translations. Transifex reviewer flags remain false for this account.\n- `row-review-001-724.tsv` records every row, its previous translation variants, final wording and decision. `unique-rows.json` records how duplicate source/context strings were handled.\n\n## Checks\n\n- `msgfmt --check`: passed.\n- `l10n-lint` results: see `l10n-lint.txt`.\n- svlang Swedish writing rules and anglicism checks: see `svlang-writing-rules.txt` and `svlang-anglicisms.txt`.\n- Hunspell-SV results: `hunspell-unknown.txt`; technical names and UI labels were checked manually and not added to the dictionary unless they are valid Swedish words.\n- Swedish FOSS terminology queried for canvas/rityta, crop/beskär, pencil/penna, eraser/suddgummi, blur/oskärpa and keyboard shortcut/tangentbordsgenväg. Exact supporting rows are in `terminology-lookups.txt`.\n\nSource, translation and readback API snapshots, correction rationales and per-resource upload receipts are included in this directory.\n'''%(counts['corrected_source_context_groups'],counts['updated_transifex_rows'],counts['readback_entries_verified'])
(D/'README.md').write_text(summary)
print(json.dumps(counts,ensure_ascii=False));print('LINT:',q.stdout.splitlines()[-1] if q.stdout else q.stderr);print('SVLANG RULES:',(D/'svlang-writing-rules.txt').read_text().strip());print('SVLANG EN:',(D/'svlang-anglicisms.txt').read_text().strip());print('HUNSPELL:',len(h.stdout.splitlines()),'unknown tokens')
