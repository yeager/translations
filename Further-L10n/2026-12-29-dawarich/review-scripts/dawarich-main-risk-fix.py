from pathlib import Path
import yaml,csv
p=Path(__file__).resolve().parents[1]
if not (p/'main-draft').exists():p=Path(__file__).resolve().parents[1]
fix={
'admin.settings.update.chibigeo_key_required':'ChibiGeo behöver en API-nyckel. Den kostnadsfria Hobby-planen omfattar 2 500 sökningar per dag. Hämta din nyckel på chibigeo.com.',
'activerecord.errors.models.service_setting.chibigeo_api_key_required':'ChibiGeo behöver en API-nyckel. Den kostnadsfria Hobby-planen omfattar 2 500 sökningar per dag. Hämta din nyckel på chibigeo.com.',
'admin.settings.backfill_map_matching.limit':'Gräns för begäran (1–1 000)',
'devise.sessions.otp_challenge.enter_the_6_digit_code_from_your_authenticator_app_to':'Ange den sexsiffriga koden från autentiseringsappen för att fortsätta.',
'posters.studio.continue_to_order':'3. Fortsätt till beställning',
'settings.data_processing.show.points_within_this_radius_are_treated_as_the_same_visit':'Punkter inom den här radien räknas till samma besök. En vistelse inom radien avslutar också ett spår (minst 100 m). Standardvärdet är 100.',
'tags.form.hidden_area_hint':'Allt inom den här radien döljs alltid. Den dolda cirkeln är upp till 1,6 gånger större och förskjuts från mitten med ett fast mått, så att ingen kan hitta platsen där dina data slutar.',
'tags.index.privacy_zone_badge_hint':'Det dolda området är förskjutet från mitten och upp till 1,6 gånger så stort som den här radien',
'units.meters_per_second_squared':'%{value} m/s²',
'services.insights.travel_insight_generator.time_periods.afternoon':'på eftermiddagen (12–18)',
'services.insights.travel_insight_generator.time_periods.morning':'på morgonen (6–12)',
'services.insights.travel_insight_generator.time_periods.night':'på natten (0–6)',
'javascript.hexagons.limit_warning':'De första 100 000 punkterna i intervallet visas. Begränsa datumintervallet för att se fler detaljer.',
}
with (p/'qa/main-draft-review.tsv').open() as h: rows=list(csv.DictReader(h,delimiter='\t'))
d=yaml.safe_load((p/'main-draft/sv.yml').read_text())
for r in rows:
 if r['key'] not in fix:continue
 val=fix[r['key']];cur=d['sv']
 for k in r['key'].split('.')[:-1]:cur=cur[int(k)] if isinstance(cur,list) else cur[k]
 k=r['key'].split('.')[-1]
 if isinstance(cur,list):cur[int(k)]=val
 else:cur[k]=val
 r['Swedish draft']=val;r['origin']='Contextual correction';r['review']='context reviewed'
(p/'main-draft/sv.yml').write_text(yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=110))
with (p/'qa/main-draft-review.tsv').open('w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0].keys(),delimiter='\t');w.writeheader();w.writerows(rows)
