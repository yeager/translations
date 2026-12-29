from pathlib import Path
import yaml
p=(Path(__file__).resolve().parents[1]/'proposed/config/locales/geofencing.sv.yml')
d=yaml.safe_load(p.read_text())
fix={
'activerecord.errors.models.webhook.attributes.base.too_many':'Du kan ha upp till %{count} webhooks.',
'webhooks.notifications.deactivated.title':'Webhook avstängd',
'webhooks.notifications.deactivated.content':'Webhooken ”%{name}” misslyckades med fem leveranser i rad och stängdes av. Kontrollera mottagarens URL och slå sedan på den igen under Inställningar → Geofencing.',
'settings.geofencing.show.intro':'Dawarich registrerar när du går in på eller lämnar en plats där ”Avisera vid ankomst och avfärd” är aktiverat. Uppgifterna rapporteras av telefonen eller härleds från mottagna positioner. Varje händelse kan skickas till dina egna tjänster.',
'settings.geofencing.show.webhooks_intro':'Varje händelse skickas som en signerad JSON-POST. Jämför rubriken X-Dawarich-Signature med en HMAC-SHA256 av innehållet som beräknats med din hemlighet.',
'settings.geofencing.show.upgrade_text':'Skicka ankomst- och avfärdshändelser till Home Assistant, Node-RED, n8n eller en egen tjänst.',
'settings.geofencing.show.no_events':'Inga ankomst- eller avfärdshändelser ännu. De visas när telefonen eller spårningsappen rapporterar en position inom en av dessa platser.',
'settings.geofencing.show.no_places':'Ingen plats rapporterar ankomst och avfärd ännu. Öppna en plats och aktivera ”Avisera vid ankomst och avfärd”.',
'settings.geofencing.show.to':'Till','settings.geofencing.show.event_types.enter':'Ankomst','settings.geofencing.show.event_types.leave':'Avfärd','settings.geofencing.show.sources.owntracks_native':'OwnTracks',
'settings.geofencing.show.delivered':'%{count} levererade','settings.geofencing.show.not_sent_late':'Inte skickat: anlände mer än %{minutes} minuter för sent','settings.geofencing.show.not_sent_throttled':'Inte skickat: fler än %{count} ankomst- och avfärdshändelser under en timme',
'settings.webhooks.form.url':'URL',
'settings.webhooks.form.places_hint':'Lämna alla omarkerade för att få händelser för alla platser som aviserar.',
'settings.webhooks.form.home_assistant_hint':'Home Assistant svarar med 200 på varje begäran, även om webhook-ID:t är fel. ”Levererad” här bevisar därför inte att automatiseringen kördes. Kontrollera dess spårning i Home Assistant. Home Assistant kan inte kontrollera signaturen. Det är webhook-ID:t i URL:en som håller den privat.',
'settings.webhooks.form.home_assistant_cloud_hint':'Som standard accepterar Home Assistant bara webhooks från sitt eget nätverk. Använd en Nabu Casa-webhook-URL eller stäng av local_only i utlösarens webhook-inställningar.',
'settings.webhooks.form.active':'Aktiv','settings.webhooks.webhook.active':'Aktiv','settings.webhooks.webhook.failing':'Misslyckas','settings.webhooks.webhook.every_place':'Alla platser','settings.webhooks.webhook.last_success':'Senast levererad för %{time} sedan','settings.webhooks.webhook.test':'Skicka test','settings.webhooks.webhook.regenerate':'Ny hemlighet',
'settings.webhooks.webhook.confirm_regenerate':'Skapa en ny hemlighet? Den gamla slutar fungera omedelbart.',
'settings.webhooks.webhook.confirm_delete':'Ta bort den här webhooken?',
'settings.webhooks.secret.title':'Signeringshemlighet för %{name}','settings.webhooks.secret.copy':'Kopiera',
'settings.webhooks.show.response':'Svar','settings.webhooks.show.statuses.pending':'Väntande','settings.webhooks.show.statuses.success':'Levererad','settings.webhooks.show.statuses.retrying':'Försöker igen',
'settings.webhooks.create.created':'Webhooken har lagts till.','settings.webhooks.update.updated':'Webhooken har sparats.','settings.webhooks.destroy.deleted':'Webhooken har tagits bort.','settings.webhooks.test.sent':'Testhändelsen har skickats.',
'settings.webhooks.test.no_place':'Aktivera först ”Avisera vid ankomst och avfärd” för en plats för att skicka en testhändelse.',
'settings.webhooks.test.rate_limited':'För många testförsök. Vänta en minut och försök igen.',
'settings.webhooks.retry_delivery.queued':'Leveransen har lagts i kön igen.',
'places.drawer.geofence':'Avisera vid ankomst och avfärd','places.drawer.geofence_hint':'Använder besöksradien (%{radius} m).','places.drawer.geofence_link':'Händelser och webhooks',
}
for k,v in fix.items():
 cur=d['sv']
 for x in k.split('.')[:-1]: cur=cur[x]
 cur[k.split('.')[-1]]=v
p.write_text(yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=100))
print('corrected',len(fix))
