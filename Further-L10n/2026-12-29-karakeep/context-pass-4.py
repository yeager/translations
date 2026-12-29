from pathlib import Path
import csv
import json

root = Path(__file__).resolve().parent
path = root / 'proposed/apps/web/lib/i18n/locales/sv/translation.json'
data = json.loads(path.read_text())
fixes = {
    'lists.builder.grouped_query': 'Den här sökningen använder ”or”, ”and” eller parenteser och kan därför bara ändras i sökfrågan nedan.',
    'admin.admin_tools.recrawl': 'Hämta på nytt',
    'admin.admin_tools.recrawl_queued': 'Ny hämtning har lagts i kö',
    'toasts.bookmarks.refetch': 'Ny hämtning har lagts i kö',
    'admin.admin_tools.asset_type': 'Bilagetyp',
    'admin.background_jobs.jobs.crawler.description': 'Genomsökning av webben och utvinning av innehåll från URL:er',
    'admin.background_jobs.jobs.video.description': 'Videoutvinning och nedladdning',
    'admin.misconfigurations.notice_one': '{{count}} rekommenderad inställning har inte konfigurerats på den här servern.',
    'admin.misconfigurations.notice_other': '{{count}} rekommenderade inställningar har inte konfigurerats på den här servern.',
    'lists.collaborators.viewer': 'Läsare',
    'lists.collaborators.no_collaborators_readonly': 'Inga medarbetare för den här listan.',
    'lists.archive_description': 'Dolda från Hem',
    'editor.text_toolbar.raw_markdown': 'Markdown-källtext',
    'editor.text_toolbar.markdown_shortcuts.inline_code.label': 'Kod i löptext',
    'problem_report.view_diagnostics_one': 'Visa vad som skickas ({{count}} nyligen inträffat fel)',
    'problem_report.view_diagnostics_other': 'Visa vad som skickas ({{count}} nyligen inträffade fel)',
    'wrapped.summary.peak_hour': 'Mest aktiv timme',
    'wrapped.summary.top_site': 'Mest besökta webbplats',
    'wrapped.summary.top_tag': 'Vanligaste tagg',
    'wrapped.loading': 'Samlar ihop årets uppgifter …',
    'actions.merge': 'Slå ihop',
    'tags.merge_tag': 'Slå ihop tagg',
}
changes = []
for key, value in fixes.items():
    node = data
    parts = key.split('.')
    for part in parts[:-1]:
        node = node[part]
    old = node[parts[-1]]
    if old != value:
        changes.append((key, old, value))
        node[parts[-1]] = value
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
if changes:
    with (root / 'context-pass-4.tsv').open('w', newline='') as handle:
        writer = csv.writer(handle, delimiter='\t')
        writer.writerow(['key', 'previous', 'revised'])
        writer.writerows(changes)
print(len(changes), 'corrections')
