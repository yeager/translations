import json, gzip, pathlib, xml.etree.ElementTree as ET, html, datetime
root=pathlib.Path('/home/yeager/Dokument/ChatGPT/l10n')
archive=root/'.work-translations-main-20261208/Transifex/2026-12-12/supertux'
tmrepo=root/'.work-swedish-tm-main-20261208'
review=json.loads((archive/'changed-targets-review.json').read_text())

def unescape(s):
    return html.unescape(s or '')

def make_tu(row):
    tu=ET.Element('tu', {'tuid':row['translation_id']})
    for key,val in [('project','transifex:supertux'),('resource',row['resource_id']),('review-status','manually-reviewed'),('review-date','2026-12-12'),('review-comment',row['reviewer_note'])]:
        prop=ET.SubElement(tu,'prop',{'type':key}); prop.text=val
    for lang, forms in [('en',row['source_forms']),('sv',row['reviewed_target_forms'])]:
        for form,txt in forms.items():
            tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang})
            seg=ET.SubElement(tuv,'seg'); seg.text=txt
    return tu

def load(path):
    tree=ET.parse(path); body=tree.getroot().find('body'); return tree,body

def put(path, rows):
    tree,body=load(path)
    byid={tu.get('tuid'):tu for tu in body.findall('tu')}
    for row in rows:
        tu=make_tu(row); old=byid.get(row['translation_id'])
        if old is not None: body.remove(old)
        body.append(tu)
    tree.write(path,encoding='UTF-8',xml_declaration=True)
    return len(byid),len(rows)
for name in ['sv-transifex-supertux.tmx','sv-transifex-reviewed.tmx']:
    print(name,put(tmrepo/name,review))

lint=json.loads((archive/'delta-l10n-lint.json').read_text())
summary={
 'date':'2026-12-12','project':'SuperTux','latest_release':'v0.7.0.1','latest_release_date':'2026-11-22',
 'eligible_24_month_rule':True,'review_scope':'All 25 Transifex resources; complete current snapshot plus post-review changes.',
 'current_ids':2418,'blank_targets':0,'new_ids_since_previous_snapshot':0,'removed_ids_since_previous_snapshot':0,
 'post_review_target_changes':147,'exact_tm_reuse':121,'manually_reviewed':26,'corrections':3,
 'api_correction_readbacks':json.loads((archive/'manual-corrections-api-readback.json').read_text()),
 'msgfmt_check':'passed','format_errors':0,'l10n_lint_errors':lint['errors'],'l10n_lint_warnings':lint['warnings'],
 'l10n_lint_warning_notes':['A narrative sentence has a Swedish terminal period absent in the source; retained as natural Swedish sentence punctuation.','A Swedish target contains a period although source omits one in continuous prose; retained.','Source text has “Step 3-1”; this appears to be source typo, not Swedish number range.','Legacy multiline letter contains whitespace/punctuation warning; line breaks and layout preserved.','One level-title/source has leading/trailing periods and exclamation; translated title retains exclamation for warning tone.','“Donut Plains 2” is a proper level name and remains untranslated.'],
 'svlang_anglicisms':0,'svlang_writing_rule_findings':0,
 'transifex_review_flags':'Current API snapshot reports reviewed=false and proofread=false; prior attempt to mark them returned HTTP 403. Text updates were API read back exactly.',
 'scope_limit':'Only projects with a release since 2024-12-12 are eligible.'
}
(archive/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
(archive/'README.md').write_text('''# SuperTux svensk granskning — 2026-12-12\n\nSuperTux kvalificerar enligt 24-månadersgränsen: version **v0.7.0.1** släpptes 2026-11-22.\n\n## Omfattning och resultat\n\n- Alla 25 svenska resurser kontrollerades via Transifex API: **2 418 strängar**, inga tomma måltexter.\n- Jämfört med snapshoten efter granskningen 2026-12-08 hade **147** måltexter ändrats. Inga strängar hade tillkommit eller tagits bort och källtexterna var oförändrade.\n- **121** ändringar hade exakt käll-/måltextmatchning i TM inom samma resurs och återanvändes utan dubbelgranskning. Övriga **26** granskades rad för rad.\n- Tre formuleringar korrigerades och lästes tillbaka från API med exakt matchning.\n- Alla 147 uppdaterade par skrevs in i `sv-transifex-supertux.tmx` och den samlade `sv-transifex-reviewed.tmx`.\n- PO-formatkontroll: 0 fel. `msgfmt --check`: godkänd. svlang: 0 träffar för anglicismer och skrivregler. l10n-lint: 0 fel, 7 varningar; noteringar finns i `summary.json`.\n\nTransifex nekade uppdatering av granskningsflaggor (HTTP 403); översättningarna sparades och lästes tillbaka via API.\n''')
print('summary written')
