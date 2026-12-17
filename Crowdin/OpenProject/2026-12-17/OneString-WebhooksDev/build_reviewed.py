import json, hashlib, difflib
from pathlib import Path
p=Path(__file__).parent
src=(p/'sv-upstream.yml').read_text()
changes={
 494579:'Nyttolastens URL',
 494589:'Nyttolastens URL',
 494599:'Webhookar',
 494603:'Inga webhookar har definierats ännu.',
 494615:'Webhooken är aktiverad',
 494617:'Webhooken är inaktiverad',
 494619:'Webhooken skickar nyttolaster för händelserna som anges nedan.',
 494621:'Klicka på redigeringsknappen för att aktivera webhooken.',
 494629:'Skicka en POST-begäran till nyttolastens URL nedan för varje händelse i projektet du prenumererar på. Nyttolasten motsvarar hur det ändrade objektet representeras i APIv3.',
 494633:'Valfri beskrivning av webhooken.',
 494635:'Webhooken utlöses för de valda händelserna när rutan är markerad. Avmarkera rutan om du vill inaktivera webhooken.',
 494641:'Välj vilka projekt webhooken ska gälla för.',
 494649:'Om ett hemligt värde anges använder OpenProject det för att signera webhookens nyttolast.',
 1497197:{'one':'Webhooklogg','other':'Webhookloggar'},
 1497199:{'other':'Webhookar'},
 1523331:'%{count} händelse',
}
# Replace exact leaf values only, preserving YAML formatting/quoting/newlines.
repls={
 'url: Payload-URL':'url: Nyttolastens URL',
 'other: Webbhookar':'other: Webhookar',
 'plural: Webbhookar':'plural: Webhookar',
 'no_results_table: Inga webhooks har definierats ännu.':'no_results_table: Inga webhookar har definierats ännu.',
 'enabled: Webbhook är aktiverad':'enabled: Webhooken är aktiverad',
 'disabled: Webbhook är inaktiverad':'disabled: Webhooken är inaktiverad',
 "enabled_text: Webhook kommer att sända ut payloads för de definierade händelserna nedan.":'enabled_text: Webhooken skickar nyttolaster för händelserna som anges nedan.',
 'disabled_text: Klicka på redigeringsknappen för att aktivera webhook.':'disabled_text: Klicka på redigeringsknappen för att aktivera webhooken.',
 'introduction: \'Skicka en POST begäran till payload URL nedan för alla händelser i projektet du prenumererar på. Payload kommer att motsvara APIv3-representationen av objektet som ändras.':'introduction: \'Skicka en POST-begäran till nyttolastens URL nedan för varje händelse i projektet du prenumererar på. Nyttolasten motsvarar hur det ändrade objektet representeras i APIv3.',
 'placeholder: Valfri beskrivning för webhook.':'placeholder: Valfri beskrivning av webhooken.',
 "description: 'När markerad, kommer webhooken att utlösas på de valda händelserna. Avmarkera för att inaktivera webhook.":"description: 'Webhooken utlöses för de valda händelserna när rutan är markerad. Avmarkera rutan om du vill inaktivera webhooken.",
 'description: Välj för vilka projekt denna webhook ska köras för.':'description: Välj vilka projekt webhooken ska gälla för.',
 "description: 'Om angiven används detta hemliga värde av OpenProject för att signera webhook-nyttolasten.":"description: 'Om ett hemligt värde anges använder OpenProject det för att signera webhookens nyttolast.",
 'one: "%{count} event"':'one: "%{count} händelse"',
 'one: Webhook-logg':'one: Webhooklogg',
 'other: Webhook-loggar':'other: Webhookloggar',
}
for a,b in repls.items():
 if a not in src: raise SystemExit('missing expected YAML text: '+a)
 src=src.replace(a,b)
(p/'sv-reviewed.yml').write_text(src)
# Preserve source IDs and store proposed forms by source ID / category.
(p/'reviewed-changes.json').write_text(json.dumps({'projectId':36223,'fileId':7719,'path':'/dev/webhooks/config/locales/en.yml','sourceRevision':12,'changes':changes},ensure_ascii=False,indent=2)+'\n')
orig=(p/'sv-upstream.yml').read_text().splitlines(True); new=src.splitlines(True)
(p/'reviewed-diff.patch').write_text(''.join(difflib.unified_diff(orig,new,fromfile='sv-upstream.yml',tofile='sv-reviewed.yml')))
report={'file':'/dev/webhooks/config/locales/en.yml','visibleSourcePhrases':43,'formsChanged':sum(len(v) if isinstance(v,dict) else 1 for v in changes.values()),'stringIdsChanged':len(changes),'sha256':hashlib.sha256(src.encode()).hexdigest(),'qaItemsBefore':15,'qaItemsAssessed':15,'reviewedAt':'2026-12-17'}
(p/'review-summary.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False,indent=2)); print((p/'reviewed-diff.patch').read_text())
