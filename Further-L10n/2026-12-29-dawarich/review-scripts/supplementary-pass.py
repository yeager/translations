from pathlib import Path
import collections
import csv
import json
import re
import yaml

root = Path(__file__).resolve().parents[1]
fixes = {
 ('devise.sv.yml', 'devise.failure.timeout'): 'Din session har löpt ut. Logga in igen för att fortsätta.',
 ('devise.sv.yml', 'devise.registrations.destroyed'): 'Ditt konto har schemalagts för radering. Hej då!',
 ('achievement_collections.sv.yml', 'achievements.collections.updating'): 'Uppdaterar din samling. Det senaste fullständiga resultatet visas tills beräkningen är klar.',
 ('achievements.sv.yml', 'achievements.public.cta_body'): 'Importera din platshistorik och se vilka kort som låses upp utan att checka in på någon plats.',
 ('geofencing.sv.yml', 'settings.geofencing.show.webhooks_intro'): 'Varje händelse skickas som en signerad JSON-POST. Jämför rubriken X-Dawarich-Signature med en HMAC-SHA256 som beräknats på innehållet med din hemlighet.',
 ('wrapped.sv.yml', 'wrapped.panel.new_link_confirm'): 'Skapa en ny länk? Den nuvarande länken och alla klistermärken som använder den slutar fungera.',
 ('wrapped.sv.yml', 'wrapped.scenes.cities.new.other'): '%{count} nya i år',
 ('wrapped.sv.yml', 'wrapped.scenes.countries.all_time.other'): '%{count} totalt',
 ('wrapped.sv.yml', 'wrapped.scenes.cities.all_time.other'): '%{count} totalt',
 ('wrapped.sv.yml', 'wrapped.public.time_by_country_heading'): 'Tid per land',
 ('wrapped.sv.yml', 'wrapped.email.upsell.body'): 'Ditt abonnemang omfattar de senaste 12 månaderna av din historik. Med fullständig historik kan du se tillbaka på alla år du har registrerat.',
 ('wrapped.sv.yml', 'wrapped.nudge.footer'): 'Du får detta eftersom årliga sammanfattningar via e-post är aktiverade.',
}
pattern = re.compile(r'%\{[^}]+\}|\{\{[^}]+\}\}|\$\{[^}]+\}|%[-\d.]*[a-zA-Z%]')
rows = []
for (filename, key), value in fixes.items():
 path = root / 'proposed/config/locales' / filename
 data = yaml.safe_load(path.read_text())
 parts = key.split('.')
 node = data['sv']
 for part in parts[:-1]:
  node = node[int(part)] if isinstance(node, list) else node[part]
 old = node[parts[-1]]
 assert collections.Counter(pattern.findall(old)) == collections.Counter(pattern.findall(value)), key
 if old == value:
  continue
 node[parts[-1]] = value
 path.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=110))
 rows.append([filename, key, old, value])
if rows:
 with (root / 'qa/supplementary-pass.tsv').open('w', newline='') as h:
  w = csv.writer(h, delimiter='\t')
  w.writerow(['file','key','previous','revised'])
  w.writerows(rows)
print(len(rows), 'corrections')
