import json,pathlib
p=pathlib.Path(__file__).parent
src=p.parents[2]/'woodpecker-sv/sv.json'
# Explicit contextual corrections from the English UI.
fix={
'repositories.all.desc':'Kodförråd sorterade efter när deras senaste pipeline skapades',
'repositories.last.desc':'Senast besökta kodförråd, sorterade efter besökstid',
'repo.manual_pipeline.workflow.desc':'Kör endast det valda arbetsflödet och dess obligatoriska beroenden.',
'repo.manual_pipeline.no_manual_workflows':'Inga matchande arbetsflöden hittades. Kontrollera att minst ett arbetsflöde körs vid en manuell händelse.',
'repo.visibility.sync.desc':'Synligheten följer kodförrådet hos kodvärden.',
'repo.settings.general.pipeline_path.desc':'Sökväg till pipelinekonfigurationen (till exempel {0}). Kataloger ska sluta med {1}.',
'repo.settings.general.pipeline_path.desc_path_example':'my/path/',
'repo.settings.general.allow_deploy.desc':'Driftsättningar kan utlösas av webhooks eller av användare med skrivrättigheter till kodförrådet. Använd med försiktighet.',
'repo.settings.crons.crons':'Cron-jobb',
'repo.settings.crons.show':'Visa cron-jobb',
'repo.settings.crons.none':'Det finns inga cron-jobb ännu.',
'repo.settings.crons.not_executed_yet':'Har inte körts ännu',
'repo.settings.crons.branch.placeholder':'Gren (standardgrenen används om fältet lämnas tomt)',
'repo.settings.badge.type_markdown':'Markdown',
'repo.settings.actions.delete.success':'Kodförrådet har tagits bort',
'repo.pipeline.pipelines_for_pr':'Pipelines för pullförfrågan #{index}',
'repo.pipeline.loading':'Läser in …',
'repo.pipeline.actions.expand_all':'Fäll ut alla',
'repo.pipeline.actions.collapse_all':'Fäll ihop alla',
'repo.pipeline.protected.decline':'Avvisa',
'repo.pipeline.protected.decline_success':'Pipelinen har avvisats',
'repo.pipeline.event.push':'Push',
'repo.pipeline.event.tag':'Tagg',
'repo.pipeline.event.pr':'Pullförfrågan',
'repo.pipeline.event.pr_closed':'Pullförfrågan sammanfogad eller stängd',
'repo.pipeline.event.release':'Utgåva',
'repo.pipeline.parse_errors':'Tolkningsfel',
'repo.pipeline.cancel_info.canceled_by_user':'Avbruten av {user}',
'repo.pipeline.cancel_info.canceled_by_step':'Avbruten på grund av {step}',
'repo.pipeline.debug.metadata_exec_desc':'Ladda ned pipelinens metadata för att köra den lokalt. Då kan du åtgärda problem och testa ändringar innan du checkar in dem. Woodpecker CLI måste vara installerat lokalt i samma version som servern.',
'org.settings.secrets.desc':'Organisationens hemligheter kan användas i pipelines för alla kodförråd som organisationen äger.',
'org.settings.registries.desc':'Organisationens registeruppgifter kan läggas till för att använda privata avbildningar i alla organisationens pipelines.',
'admin.settings.agents.token':'Token',
'admin.settings.agents.filters.desc':'Etiketter som servern kräver av agenterna för att filtrera arbetsflöden.',
'admin.settings.queue.agent':'agent',
'admin.settings.queue.stats.worker_count':'Lediga',
'admin.settings.queue.stats.running_count':'Pågående',
'admin.settings.users.admin.admin':'Administratör',
'admin.settings.repos.desc':'Kodförråd som är eller har varit aktiverade på den här servern.',
'admin.settings.repos.repair.success':'Kodförråden har reparerats',
'user.settings.general.pipeline_logs.collapse_groups.desc':'När du öppnar ett slutfört steg fälls alla kommandogrupper ihop så att bara översikten visas.',
'secrets.events.events':'Tillgängligt vid följande händelser',
'secrets.events.warning':'Om hemligheter görs tillgängliga för pullförfrågningar kan angripare stjäla dem genom en skadlig pullförfrågan.',
'registries.created':'Registeruppgifterna har skapats',
'registration_closed':'Registrering är stängd',
'extension_endpoint_placeholder':'t.ex. https://example.com/api',
'config_extension_endpoint':'Slutpunkt för konfigurationstillägg',
'secret_extension_endpoint':'Slutpunkt för hemlighetstillägg',
'extension_netrc_desc':'Skicka kodvärdens netrc-uppgifter till tillägget.',
'extensions_signatures_public_key_description':'Dina tillägg bör använda den här offentliga nyckeln för att verifiera webhook-anrop från Woodpecker.',
'require_approval.forks':'Pullförfrågan från ett fork­at kodförråd'.replace('\u00ad',''),
'require_approval.all_events':'Alla händelser från kodvärden',
'merge_ref':'Referens för sammanfogning',
'merge_ref_desc':'Referens för sammanfogningsbasen. Den används för att avgöra skillnaderna i pullförfrågningar.',
'git_username':'Git-användarnamn',
'git_password':'Git-lösenord',
'executable':'Körbar fil',
}
a=json.loads(src.read_text())
for k,v in fix.items():
 cur=a
 keys=k.split('.')
 for part in keys[:-1]:cur=cur[part]
 assert keys[-1] in cur,k
 cur[keys[-1]]=v
(p/'sv.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n')
print(len(fix),'contextual corrections')
