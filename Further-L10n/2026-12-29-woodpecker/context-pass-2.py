from pathlib import Path
import csv
import json

root = Path(__file__).resolve().parent
path = root / 'sv.json'
catalog = json.loads(path.read_text())
fixes = {
    'repo.manual_pipeline.message.desc': 'Meddelandet läggs till som extra information i pipelinens meddelande.',
    'repo.manual_pipeline.workflow.load_error': 'Det gick inte att läsa in arbetsflödena för den här grenen. Kontrollera att grenen finns och att pipelinekonfigurationen är giltig.',
    'repo.settings.general.trusted.network.desc': 'Containrar i pipelinen får nätverksbehörigheter, till exempel för att ändra DNS.',
    'repo.settings.general.trusted.volumes.desc': 'Containrar i pipelinen får montera volymer.',
    'repo.settings.general.trusted.security.desc': 'Containrar i pipelinen får utökade säkerhetsbehörigheter.',
    'repo.settings.crons.crons': 'Cronjobb',
    'repo.settings.crons.show': 'Visa cronjobb',
    'repo.settings.crons.add': 'Lägg till cronjobb',
    'repo.settings.crons.none': 'Det finns inga cronjobb ännu.',
    'repo.settings.crons.save': 'Spara cronjobb',
    'repo.settings.crons.created': 'Cronjobbet har skapats',
    'repo.settings.crons.saved': 'Cronjobbet har sparats',
    'repo.settings.crons.deleted': 'Cronjobbet har tagits bort',
    'repo.settings.crons.name.placeholder': 'Namn på cronjobbet',
    'repo.settings.crons.edit': 'Redigera cronjobb',
    'repo.settings.crons.delete': 'Ta bort cronjobb',
    'repo.pipeline.agent.loading': 'Läser in agentinformation …',
    'repo.pipeline.debug.metadata_exec_title': 'Kör pipelinen på nytt lokalt',
    'repo.pipeline.debug.metadata_exec_desc': 'Ladda ned metadata för pipelinen för att köra den lokalt. Då kan du åtgärda problem och testa ändringar innan du checkar in dem. Woodpeckers CLI måste vara installerat lokalt i samma version som servern.',
    'repo.pipeline.duration': 'Pipelinens körtid: {duration}',
    'repo.pipeline.version': 'Den version av Woodpecker som användes för att köra den här pipelinen.',
    'repo.pipeline.event.deploy': 'Driftsättning',
    'org.settings.agents.require_org_agents.desc': 'Arbetsflöden i organisationens kodförråd hämtas bara av agenter som är registrerade för organisationen, inte av agenter som är tillgängliga för hela servern.',
    'user.settings.agents.require_user_agents.desc': 'Arbetsflöden i dina personliga kodförråd hämtas bara av agenter som är registrerade för ditt konto, inte av agenter som är tillgängliga för hela servern.',
    'admin.settings.agents.capacity.desc': 'Det största antal pipelines som agenten kan köra parallellt.',
    'admin.settings.agents.custom_labels.desc': 'De anpassade etiketter som agentadministratören anger när agenten startas.',
    'admin.settings.agents.last_contact.badge': 'senaste kontakt',
    'admin.settings.users.admin.placeholder': 'Användaren är administratör',
    'admin.settings.users.admin.admin_env': 'Administratör (miljö)',
    'admin.settings.users.admin.admin_env_desc': 'Användaren är administratör eftersom den anges i WOODPECKER_ADMIN.',
    'admin.settings.users.admin.admin_revoked': 'Administratörsbehörigheten är tillfälligt återkallad',
    'admin.settings.queue.pause': 'Pausa',
    'admin.settings.queue.resumed': 'Kön har återupptagits',
    'user.settings.registries.desc': 'Du kan lägga till registeruppgifter för att använda privata containeravbildningar i alla dina personliga pipelines.',
    'registries.created': 'Registeruppgifterna har skapats',
    'registries.deleted': 'Registeruppgifterna har tagits bort',
    'cli_login_denied': 'Inloggning till CLI nekades',
    'config_extension_exclusive_desc': 'Om detta aktiveras används inga andra sätt att hämta konfiguration, inte heller kodvärden.',
    'merge_ref_desc': 'Referens för den gemensamma basen vid sammanfogning. Den används för att avgöra skillnaderna i pullförfrågningar.',
    'forge_managed_by_env': 'Den primära kodvärden hanteras av miljövariabler. Ändringar av denna kodvärd återställs vid omstart.',
}
def locate(key):
    parts = key.split('.')
    node = catalog
    for part in parts[:-1]:
        node = node[part]
    return node, parts[-1]

changes = []
for key, value in fixes.items():
    node, leaf = locate(key)
    if node[leaf] != value:
        changes.append((key, node[leaf], value))
        node[leaf] = value
path.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + '\n')
with (root / 'context-pass-2.tsv').open('w', newline='') as handle:
    writer = csv.writer(handle, delimiter='\t')
    writer.writerow(['key', 'previous', 'revised'])
    writer.writerows(changes)
print(len(changes), 'corrections')
