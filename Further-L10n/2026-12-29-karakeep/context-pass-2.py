from pathlib import Path
import csv
import json

root = Path(__file__).resolve().parent
files = {
    'web': root / 'proposed/apps/web/lib/i18n/locales/sv/translation.json',
    'mobile': root / 'proposed/apps/mobile/lib/i18n/locales/sv.json',
}
explicit = {
    'common.email': 'E-post',
    'layouts.masonry': 'Mosaik',
    'actions.recrawl': 'Hämta på nytt',
    'admin.background_jobs.actions.recrawl_pending_links_only': 'Hämta väntande länkar på nytt',
    'admin.background_jobs.actions.recrawl_failed_links_only': 'Hämta misslyckade länkar på nytt',
    'admin.background_jobs.actions.recrawl_all_links': 'Hämta alla länkar på nytt',
    'admin.admin_tools.recrawl': 'Hämta på nytt',
    'admin.admin_tools.recrawl_queued': 'Ny hämtning har lagts i kö',
    'bookmark_actions.recrawl': 'Hämta på nytt',
    'bookmark_actions.recrawl_queued': 'Ny hämtning har lagts i kö',
    'bulk.recrawl_queued_one': 'Ny hämtning har lagts i kö för {{count}} bokmärke',
    'bulk.recrawl_queued_other': 'Ny hämtning har lagts i kö för {{count}} bokmärken',
    'settings.ai.tagging_rule_description': 'Prompterna du lägger till här används som regler när AI:n skapar taggar. Du kan se de slutliga prompterna i förhandsvisningen.',
    'settings.ai.curated_tags_description': 'Begränsa vid behov AI-taggningen till taggar från den här listan. Om inga taggar väljs skapar AI:n taggar fritt.',
    'settings.ai.titlecase_spaces': 'Stor begynnelsebokstav i varje ord, med mellanslag',
    'settings.ai.titlecase_hyphens': 'Stor begynnelsebokstav i varje ord, med bindestreck',
    'settings.api_keys.regenerate_api_key': 'Skapa ny API-nyckel',
    'settings.api_keys.regenerate_warning': 'Skapa en ny nyckel för ”{{name}}”? Detta kan inte ångras.',
    'settings.subscription.referrals.ineligible_in_app': 'Inbjudningslänkar är för närvarande endast tillgängliga för prenumerationer som betalas via webben.',
    'search.feeds': 'Flöden',
    'search.sort_active_label': 'Sortera: {{order}}',
}
replacements = [
    ('Höjdpunkterna', 'Markeringarna'), ('höjdpunkterna', 'markeringarna'),
    ('Höjdpunkter', 'Markeringar'), ('höjdpunkter', 'markeringar'),
    ('Höjdpunkten', 'Markeringen'), ('höjdpunkten', 'markeringen'),
    ('Höjdpunkt', 'Markering'), ('höjdpunkt', 'markering'),
    ('Kurerade', 'Utvalda'), ('kurerade', 'utvalda'),
    ('säkerhetskopieringar', 'säkerhetskopior'),
    ('avblockerar användaren', 'häver blockeringen'),
]
changes = []
def visit(node, path, area):
    for key, value in node.items():
        name = '.'.join(path + (key,))
        if isinstance(value, dict):
            visit(value, path + (key,), area)
        elif isinstance(value, str):
            revised = value
            for old, new in replacements:
                revised = revised.replace(old, new)
            revised = explicit.get(name, revised)
            if revised != value:
                changes.append((area, name, value, revised))
                node[key] = revised
for area, path in files.items():
    data = json.loads(path.read_text())
    visit(data, (), area)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
if changes:
    with (root / 'context-pass-2.tsv').open('w', newline='') as handle:
        writer = csv.writer(handle, delimiter='\t')
        writer.writerow(['area', 'key', 'previous', 'revised'])
        writer.writerows(changes)
print(len(changes), 'corrections')
