import json
from pathlib import Path
from polib import POFile, POEntry

root = Path('.work/transifex-audit/nextcloud-polls')
rows = json.loads((root / 'joined-live.json').read_text(encoding='utf-8'))[250:300]
fixes = {
    'b21cd634b305a8f1505e3c02bd370a0c': (
        'Klicka',
        'ButtonModal.vue använder Click som knapptext och knappens aria-label; här är uppmaningen ett verb, inte substantivet klick.',
    ),
    '88dbf1d10ca8821b4662d5f6e7a05093': (
        'Den här omröstningen är anonym för alla utom ägaren och omröstningsadministratörer med delegerad behörighet.',
        'Källkodens kommentartext avgränsar uttryckligen ägaren och delegerade omröstningsadministratörer som undantag från anonymiteten. Den tidigare översättningen utelämnade delegeringen.',
    ),
    '4fbd156379b4975dcbc132aabacac502': (
        'Ägaren och omröstningsadministratörer med delegerad behörighet kan när som helst häva anonymiteten för den här omröstningen.',
        'Källkoden anger att ägaren och delegerade omröstningsadministratörer får ta bort anonymiseringen. Den nya formuleringen bevarar delegeringen och uttrycker handlingen idiomatiskt.',
    ),
    'd7658a771ab50fdfffa3d14602835db1': (
        '%n röst utan tillhörande alternativ minskar din röstkvot.',
        '%n röster utan tillhörande alternativ minskar din röstkvot.',
        'Polls-källkoden definierar orphaned votes som röster utan motsvarande alternativ. Den bokstavliga termen föräldralös röst är svårbegriplig här.',
    ),
    'ec57a0903c3a8b3c65cfb4c2e13194cf': (
        'Du har %n röst kvar av {maxVotes}.',
        'Du har %n röster kvar av {maxVotes}.',
        'Båda översättningarna saknade avslutande punkt trots att källformerna slutar med punkt.',
    ),
    'c4fd541107f102a0982b65f30f879194': (
        'Omröstningen är låst och du har bara läsbehörighet.',
        'Läsbehörighet är etablerad och tydligare svensk UI-terminologi än läsåtkomst i denna mening.',
    ),
    '787055094364fbc2c4fb75abb0d0745b': (
        'Du har bekräftat alternativen. Informera deltagarna om resultatet via e-post.',
        'Rättar den grammatiskt felaktiga konstruktionen Du har bekräftade alternativ och följer kontexten i CardSendConfirmations.vue.',
    ),
    'f592adb4552769c15a344daa718ed965': (
        'Vissa bekräftelsemejl kunde inte skickas.',
        'Meddelandena avser bekräftelsemejl; bekräftelsemeddelanden är för oprecist och ger inkonsekvens med de intilliggande strängarna i e-postflödet.',
    ),
    '2e08b9714ab8380300c60afd5fc9ded4': (
        'Bekräftelsemejlen skickades.',
        'CardSendConfirmations.vue visar att Messages sent är en framgångsnotis efter att bekräftelsemejl skickats.',
    ),
    '89fa8928634f19e803edda3a5fd53bb7': (
        'Den här omröstningen har inte publicerats.',
        'Naturligare svensk statusformulering för pollens opublicerade tillstånd.',
    ),
    '017859566f780ec233b51a5cba070a15': (
        'Ny kommentar\u00a0…',
        'Återställer det hårda mellanslaget före ellipsen från källtexten för konsekvent typografi.',
    ),
    '7dd577d044f49f10295e49cc37b71ec0': (
        'Konfidentiell med {displayName}',
        'Samma konfidentialitetsstatus visas utan mottagare i nästa sträng som Konfidentiell; formerna ska vara konsekventa och syftar på kommentaren.',
    ),
}
review = []
for pos, row in enumerate(rows, 251):
    sid = row['id']
    key = sid.rsplit(':s:', 1)[1]
    source = row['source']
    before = row['target']
    if set(source) != set(before):
        raise SystemExit(f'Plural form mismatch at row {pos}: {source} / {before}')
    target = dict(before)
    if key in fixes:
        fix = fixes[key]
        if len(fix) == 3:
            target['one'], target['other'], reason = fix
        else:
            target['other'], reason = fix
    else:
        reason = 'Radgranskad mot källtext, källkod på commit 9f89c3af, svensk terminologi och befintligt TM; översättningen är korrekt.'
    review.append({
        'position': pos,
        'translation_id': row['translation_id'],
        'string_id': sid,
        'key': key,
        'source': source,
        'previous_target': before,
        'target': target,
        'decision': 'change' if target != before else 'keep',
        'reason': reason,
        'reviewed': True,
        'context': row.get('context', ''),
        'occurrences': row.get('occurrences', ''),
        'developer_comment': row.get('developer_comment', ''),
    })
assert set(fixes) == {r['key'] for r in review if r['decision'] == 'change'}, (set(fixes), {r['key'] for r in review if r['decision'] == 'change'})
po = POFile()
po.metadata = {
    'Project-Id-Version': 'Nextcloud Polls',
    'PO-Revision-Date': '2026-12-19 13:00+0000',
    'Last-Translator': 'Yeager',
    'Language-Team': 'Swedish',
    'Language': 'sv',
    'MIME-Version': '1.0',
    'Content-Type': 'text/plain; charset=UTF-8',
    'Content-Transfer-Encoding': '8bit',
    'Plural-Forms': 'nplurals=2; plural=(n != 1);',
}
for r in review:
    if set(r['source']) == {'one', 'other'}:
        po.append(POEntry(msgctxt=r['string_id'], msgid=r['source']['one'], msgid_plural=r['source']['other'], msgstr_plural={0:r['target']['one'], 1:r['target']['other']}))
    else:
        po.append(POEntry(msgctxt=r['string_id'], msgid=r['source']['other'], msgstr=r['target']['other']))
po_path = root / 'batch-0006.sv.po'
po.save(str(po_path))
(root / 'batch-0006-targets.txt').write_text('\n'.join(f"{r['position']}\t{r['source']}\t=>\t{r['target']}\t{r['decision']}" for r in review) + '\n', encoding='utf-8')
(root / 'review-batch-0006.json').write_text(json.dumps({
    'project':'Nextcloud','resource':'polls','language':'sv','positions':'251-300',
    'reviewed_count':50,'form_count':sum(len(x['target']) for x in review),
    'changed_count':sum(x['decision']=='change' for x in review),
    'review_flag_set':False,
    'review_flag_note':'Transifex Swedish team role is translator; reviewer/proofreader flags are not writable.',
    'api_verified':False,
    'source_commit':'9f89c3af204727d262862c0051dd4da9f7c9f365',
    'rows':review},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('review rows',len(review),'forms',sum(len(r['target']) for r in review),'changes',sum(r['decision']=='change' for r in review))
