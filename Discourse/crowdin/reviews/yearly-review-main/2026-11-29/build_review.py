import json
from pathlib import Path
root=Path('reviews/yearly-review-main/2026-11-29'); src=json.load(open('original/batches/yearly-review-current-20261129-121404/file-527-strings.json')); current=json.load(open(root/'exact-translations.json'))
by={r['id']:r for r in src}
fix={
58369:'%{year}: Återblick på året',
58373:'%{year}: Årets främsta användare',
58383:'Flest besöksdagar',
58385:'Besöksdagar',
58387:'Mest lästid',
58389:'Användare med flest svar på sina inlägg',
58391:'Användare som tilldelats utmärkelsen %{badge_name}',
58403:'Besöksdagar',
58405:'Lästid i timmar',
58425:'Lästid i timmar',
}
new={
123206:'Aktivera årsöversikten. Den 1 januari skapas automatiskt ett ämne som sammanfattar forumets aktivitet under föregående år.',
123208:'Offentliga kategorier att sammanfatta. Ett inlägg med statistik skapas för var och en av de 5 främsta kategorierna i listan. Lämna tomt om du vill använda de 5 främsta offentliga kategorierna.',
123210:'Uteslut personalen från medlemsstatistiken.',
123212:'Lägg till statistik som identifierar medlemmar.',
123214:'Ta med medlemsaktivitet från privata kategorier eller kategorier där läsning är begränsad i sammanfattningen.',
123216:'Publiceringskategori för sammanfattningen. Vi rekommenderar starkt att du väljer personalkategorin eller en annan privat kategori, så att du kan granska ämnet innan du gör det offentligt.',
}
props=[];decisions=[]
for sid,text in fix.items():
 props.append({'stringId':sid,'languageId':'sv','text':text,'addToTm':False})
 decisions.append({'stringId':sid,'identifier':by[sid]['identifier'],'source':by[sid]['text'],'before':next(x['translation'] for x in current if x['stringId']==sid),'after':text,'decision':'correct','reason':'Tydlig semantisk eller grammatisk brist; tolkad enligt detaljerad sammanhangsbeskrivning.'})
for sid,text in new.items():
 props.append({'stringId':sid,'languageId':'sv','text':text,'addToTm':False})
 decisions.append({'stringId':sid,'identifier':by[sid]['identifier'],'source':by[sid]['text'],'before':None,'after':text,'decision':'new','reason':'Saknad svensk översättning; nyanserad utifrån fullständig kontext för administratörsinställningen.'})
(root/'proposed-translations.json').write_text(json.dumps(props,ensure_ascii=False,indent=2)+'\n')
(root/'review-decisions.json').write_text(json.dumps(decisions,ensure_ascii=False,indent=2)+'\n')
(root/'candidate-swedish.txt').write_text('\n'.join(x['text'] for x in props)+'\n')
# Compact PO for msgfmt and l10n-lint validation

def q(s): return json.dumps(s,ensure_ascii=False)
lines=['msgid ""','msgstr ""','"Project-Id-Version: Yearly Review main\\n"','"PO-Revision-Date: 2026-11-29 12:30+0100\\n"','"Last-Translator: Swedish l10n review\\n"','"Language-Team: Swedish\\n"','"Language: sv\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for p in props:
 s=by[p['stringId']]
 
 if p['stringId']==58425: continue  # identical source and target to 58405; keep one msgid in GNU PO catalog
 lines += [f"#: {s['identifier']}",f"msgid {q(s['text'])}",f"msgstr {q(p['text'])}",'']
(root/'reviewed.po').write_text('\n'.join(lines))
# POT source reference
pot=['msgid ""','msgstr ""','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','"Language: en\\n"','']
for p in props:
 s=by[p['stringId']];pot += [f"#: {s['identifier']}",f"msgid {q(s['text'])}",'msgstr ""','']
(root/'source.pot').write_text('\n'.join(pot))
print('proposals',len(props),'corrections',len(fix),'new',len(new))
