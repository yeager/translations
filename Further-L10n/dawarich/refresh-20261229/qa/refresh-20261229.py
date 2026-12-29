from pathlib import Path
import yaml,json,subprocess,csv,shutil
root=Path(__file__).resolve().parents[1]
src=Path('/tmp/dawarich-current-path').read_text().strip()
up=Path(src)
translations={
 'admin.settings.show.fields.geocoding_use_map_matching_hint':'Tillåt Atlas eller ChibiGeo att slå upp adresser och platser. Detta kan skicka historiska och importerade koordinater utanför gränsen för kartmatchningsbegäranden.',
 'admin.settings.show.fields.map_matching_enabled_hint':'För alla användare. Endast nya GPS-punkter i realtid utlöser automatisk matchning. För historik och importer använder du ”Matcha tidigare spår” och anger en gräns för antalet begäranden.',
 'admin.settings.show.fields.map_matching_provider_hint':'Automatiskt läge återanvänder Atlas eller ChibiGeo från Photon. Välj en leverantör för att åsidosätta detta. Aktivera delning under Photon om du vill använda matchningsanslutningen för adressuppslag.',
 'devise.registrations.edit.this_is_permanent_and_removes_all_your_data_this_cannot_2':'Detta är permanent och tar bort alla dina data. Det går inte att ångra. Vi skickar en länk till en bekräftelsesida via e-post. Ditt konto raderas först när du trycker på knappen där.',
 'javascript.upload.daily_limit':'Den dagliga uppladdningsgränsen har nåtts. Försök igen senare.',
 'javascript.upload.too_large':'Filen är för stor. Välj en mindre fil.',
 'services.immich.enrich_scan.busy':'En genomsökning av Immich pågår redan.',
 'services.immich.enrich_scan.limit_reached':'Gränsen för genomsökningen har nåtts. Välj ett kortare datumintervall och försök igen.',
}
def node_at(n,parts):
 for part in parts:
  n=next(v for k,v in n.value if k.value==part)
 return n
def flatten(x,p=''):
 if isinstance(x,dict):
  for k,v in x.items():yield from flatten(v, (p+'.' if p else '')+str(k))
 elif isinstance(x,str):yield p,x
source=(up/'config/locales/en.yml').read_text()
en=dict(flatten(yaml.safe_load(source)['en']))
svfile=root/'main-draft/sv.yml'
text=svfile.read_text()
old=dict(flatten(yaml.safe_load(text)['sv']))
assert set(en)-set(old)==set(translations)-set(old)
assert len(set(en)-set(old))==4
assert set(old)-set(en)==set()
assert all(k in en for k in translations)
edits=[]
tree=yaml.compose(text)
for k,v in translations.items():
 parts=['sv']+k.split('.')
 if k in old:
  n=node_at(tree,parts)
  assert isinstance(n,yaml.ScalarNode)
  edits.append((n.start_mark.index,n.end_mark.index,json.dumps(v,ensure_ascii=False)))
 else:
  parent=node_at(tree,parts[:-1])
  first=parent.value[0][0]
  start=first.start_mark.index-first.start_mark.column
  indent=' '*first.start_mark.column
  edits.append((start,start,indent+parts[-1]+': '+json.dumps(v,ensure_ascii=False)+'\n'))
for a,b,v in sorted(edits,reverse=True):text=text[:a]+v+text[b:]
updated=dict(flatten(yaml.safe_load(text)['sv']))
assert updated.keys()==en.keys() and all(updated[k]==v for k,v in translations.items())
svfile.write_text(text)
(root/'upstream/config/locales/en.yml').write_text(source)
# Preserve the original review record and refresh its source and target columns.
review=root/'qa/main-draft-review.tsv'
with review.open(newline='') as f:
 reader=csv.DictReader(f,delimiter='\t');fields=reader.fieldnames;rows=list(reader)
bykey={r['key']:r for r in rows}
assert set(old)<=set(bykey)
for k,v in translations.items():
 bykey[k]={'key':k,'English':en[k],'Swedish draft':v,'origin':'Upstream refresh 2026-12-29','review':'context reviewed'}
with review.open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(bykey.values())
(root/'qa/refresh-20261229.json').write_text(json.dumps({'upstream_commit':subprocess.check_output(['git','-C',str(up),'rev-parse','HEAD'],text=True).strip(),'changes':[{'key':k,'english':en[k],'before':old.get(k),'after':v} for k,v in translations.items()]},ensure_ascii=False,indent=2)+'\n')
