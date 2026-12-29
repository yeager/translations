from pathlib import Path
import json
import csv

root = Path(__file__).resolve().parent
paths = {
    'web': root / 'proposed/apps/web/lib/i18n/locales/sv/translation.json',
    'mobile': root / 'proposed/apps/mobile/lib/i18n/locales/sv.json',
}
fixes = {
    'web': {
        'settings.info.reader_settings.preview_text': 'Flygande bäckasiner söka hwila på mjuka tuvor. Så här kommer texten i läsarvyn att se ut.',
        'settings.api_keys.scopes.choose_at_least_one': 'Välj minst ett behörighetsområde eller välj fullständig åtkomst.',
        'settings.api_keys.scopes.limited_scopes.label': 'Begränsade behörigheter',
        'settings.api_keys.scopes.resources.highlights.label': 'Markeringar',
        'settings.api_keys.scopes.resources.lists.description': 'Hantera listor och medlemskap i listor. Delning och smarta listor kräver också läsåtkomst till bokmärken.',
        'settings.import_sessions.status.running': 'Pågår',
        'settings.import_sessions.badges.processing': '{{count}} bearbetas',
        'settings.rules.whenever': 'När …',
        'settings.rules.conditions_types.and': 'Alla följande är sanna',
        'settings.subscription.unlock_bigger_quota': 'Få en större kvot och stöd projektet.',
        'settings.api_keys.key_success': 'API-nyckeln har skapats',
        'settings.api_keys.key_regenerated': 'En ny API-nyckel har skapats',
        'oauth.invalid_request_description': 'Den här auktoriseringsbegäran är ogiltig eller har förfallit. Börja om från appen som skickade dig hit.',
        'oauth.permissions.offline_access': 'Behåll åtkomsten utan att behöva logga in igen.',
        'settings.broken_links.queued_count_one': '{{count}} länk har lagts i kö för ny hämtning.',
        'settings.broken_links.queued_count_other': '{{count}} länkar har lagts i kö för ny hämtning.',
        'settings.webhooks.no_webhooks_description': 'Lägg till en URL och välj vilka händelser som ska anropa den, till exempel när en sida skapas, redigeras eller hämtas.',
        'settings.ai.auto_tagging_description': 'Skapa automatiskt taggar för dina bokmärken med AI.',
        'settings.ai.auto_summarization_description': 'Skapa automatiskt sammanfattningar av dina bokmärken med AI.',
        'settings.info.avatar.description': 'Ladda upp en kvadratisk bild som profilbild.',
    },
    'mobile': {
        'bulk.delete_message': 'Det här tar också bort deras markeringar och anteckningar. Det går inte att ångra.',
        'highlights.empty_subtitle_reader': 'Markera text i läsaren och välj en färg för att spara en markering. Dina markeringar från alla artiklar samlas här.',
    },
}
changes = []
for area, path in paths.items():
    data = json.loads(path.read_text())
    for key, value in fixes[area].items():
        node = data
        parts = key.split('.')
        for part in parts[:-1]:
            node = node[part]
        old = node[parts[-1]]
        if old != value:
            changes.append((area, key, old, value))
            node[parts[-1]] = value
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
if changes:
    with (root / 'context-pass-3.tsv').open('w', newline='') as handle:
        writer = csv.writer(handle, delimiter='\t')
        writer.writerow(['area', 'key', 'previous', 'revised'])
        writer.writerows(changes)
print(len(changes), 'corrections')
