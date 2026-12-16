import json
from pathlib import Path
p=Path(__file__).parent
rows=json.loads((p/'0ad-unreviewed-12.json').read_text())
fixes={
'8cba2a535597d15c8e4a9b64efa7e733':'”Jag stjäl inte segern.”\\n— Alexander den store, när någon föreslog ett nattligt anfall mot perserna (Plutarchos, ”Jämförande levnadsteckningar”, ”Alexander”, kap. 31)',
'1486d29f62355a7dc2ce4884e19e02ee':'”Människor tror gärna på det de önskar.”\\n— Caesar (”Det galliska kriget”, III. 18)',
'45478f35db438e812512abfc4b676519':'”Det är bättre att vara avundad än att vara ömkad.”\\n— Herodotos (”Historia”, III. 52)',
'3fb0ffc490a9d39e8b036e8895d907e2':'  hotkey.quickload – Snabbladdning',
'3c057131b871be44a48112ed19c2bd94':'    UserReport inaktiveras vid varje versionsuppdatering och aktiveras endast om användaren har godkänt det nya dokumentet (GDPR 13.3).',
'b83f13062865c6fc7ac075ae083d5c28':'    Användaren får en maskinläsbar kopia och en kopia som går att läsa för människor av UserReport-uppgifterna i 0 A.D.:s loggmapp (GDPR 20).',
'b2dc91a65031b218587f44efaef6ab3f':'    Om du vill få tillgång till fler UserReport-uppgifter kontaktar du Wildfire Games och anger den pseudonym som är kopplad till ditt UserID (GDPR 11). Först då kan vi fastställa vilka uppgifter som gäller dig och behandla begäranden (GDPR 13.2.e).',
}
for row in rows:
 key=row['id'].split(':s:')[1].split(':l:')[0]
 source=row['source']['other']; target=fixes.get(key,row['target']['other'])
 row['reviewed_target']=target
 row['changed']=target!=row['target']['other']
 row['review_notes']=[]
 if key in fixes: row['review_notes'].append('Manuellt korrigerad vid granskning av betydelse, idiomatik, citattecken, skiljetecken och formatering.')
 else: row['review_notes'].append('Befintlig översättning kontrollerad mot källtext; godkänd utan ändring.')
(p/'0ad-review-batch.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print('Rows',len(rows),'corrected',sum(x['changed'] for x in rows))
for x in rows: print(x['id'], 'CHANGED' if x['changed'] else 'OK',repr(x['reviewed_target']))
