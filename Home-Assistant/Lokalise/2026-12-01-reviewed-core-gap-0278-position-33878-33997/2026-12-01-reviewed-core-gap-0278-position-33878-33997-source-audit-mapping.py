import json,re
from pathlib import Path
B=Path('.').resolve();rows=json.loads((B/'.ha-uncovered-0278-live.json').read_text());seen=set();report_files={r['key']:[] for r in rows}
def walk(v):
 if isinstance(v,dict):
  if isinstance(v.get('key'),str):seen.add(v['key'])
  for z in v.values():walk(z)
 elif isinstance(v,list):
  for z in v:walk(z)
report_roots=[B/'.translations-publish/Home-Assistant',B/'tools/swedish-tm/Home-Assistant',B/'github-sync/translations/Home-Assistant',B/'.ha-batch211-translations-main/Home-Assistant/Lokalise',B/'.ha-batch211-tm-main/Home-Assistant',B/'translations-backup/Home-Assistant']
report_tokens=('review','gransk','audit','coverage','status','snapshot')
for base in report_roots:
 if not base.exists():continue
 for f in base.rglob('*'):
  if not f.is_file() or f.suffix not in ('.json','.md') or 'source-archive' in f.parts:continue
  if f.suffix=='.json' and not any(t in f.name.casefold() for t in report_tokens):continue
  try:text=f.read_text(errors='ignore')
  except OSError:continue
  if f.suffix=='.json':
   try:walk(json.loads(text))
   except (json.JSONDecodeError,UnicodeDecodeError):pass
  for row in rows:
   if row['key'] in text:
    seen.add(row['key']);report_files[row['key']].append(str(f.relative_to(B)))
source= B/'sources/home-assistant-core-current/homeassistant/components';common=json.loads((source.parent/'strings.json').read_text())['common']
for r in rows:
 r['previously_reported']=r['key'] in seen;r['previous_report_files']=report_files.get(r['key'],[]).copy()
 parts=r['key'].split('::');node=common if parts[0]=='common' else None
 try:
  if parts[0]=='common':parts=parts[1:]
  else:node=json.loads((source/parts[1]/'strings.json').read_text());parts=parts[2:]
  for k in parts:node=node[int(k[1:])] if k.startswith(':') and k[1:].isdigit() else node[k]
  raw=node if isinstance(node,str) else None
 except (OSError,KeyError,IndexError,TypeError,ValueError):raw=None
 # Historical MQTT field nodes moved from a nested section into the platform fields.
 mqtt_section_aliases={
  'component::mqtt::config_subentries::device::step::entity_platform_config::sections::advanced_settings::data::suggested_display_precision':'component::mqtt::config_subentries::device::step::entity_platform_config::data::suggested_display_precision',
  'component::mqtt::config_subentries::device::step::entity_platform_config::sections::advanced_settings::data_description::suggested_display_precision':'component::mqtt::config_subentries::device::step::entity_platform_config::data_description::suggested_display_precision',
  'component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::advanced_settings::data::expire_after':'component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::other_settings::data::expire_after',
  'component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::advanced_settings::data_description::expire_after':'component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::other_settings::data_description::expire_after',
 }
 mapped=mqtt_section_aliases.get(r['key'])
 if raw is None and mapped:
  mp=mapped.split('::');mn=json.loads((source/mp[1]/'strings.json').read_text())
  for mk in mp[2:]:mn=mn[int(mk[1:])] if mk.startswith(':') and mk[1:].isdigit() else mn[mk]
  if isinstance(mn,str) and mn==r['en']:
   raw=mn;r['audit_note']=f'Legacy MQTT section field mapped to current platform field {mapped}.';r['mapped_current_state_key']=mapped
 # MQTT device-class options now reuse canonical sensor entity-component names.
 prefix='component::mqtt::selector::device_class_sensor::options::'
 if raw is None and r['key'].startswith(prefix):
  option=r['key'][len(prefix):];mapped=f'component::sensor::entity_component::{option}::name';mp=mapped.split('::');mn=json.loads((source/mp[1]/'strings.json').read_text())
  for mk in mp[2:]:mn=mn[int(mk[1:])] if mk.startswith(':') and mk[1:].isdigit() else mn[mk]
  if isinstance(mn,str) and mn==r['en']:
   raw=mn;r['audit_note']=f'Legacy MQTT device-class option mapped to canonical sensor entity-class source {mapped}.';r['mapped_current_state_key']=mapped
  elif isinstance(mn,str):
   r['audit_follow_up']=f'Candidate mapped source {mapped} has a different English target ({mn!r}); mapping rejected.'
 # MQTT selector options were migrated to canonical entity/state labels.
 selector_aliases={
  'component::mqtt::selector::state_class::options::measurement':'component::sensor::entity_component::_::state_attributes::state_class::state::measurement',
  'component::mqtt::selector::state_class::options::total':'component::sensor::entity_component::_::state_attributes::state_class::state::total',
  'component::mqtt::selector::state_class::options::total_increasing':'component::sensor::entity_component::_::state_attributes::state_class::state::total_increasing',
  'component::mqtt::selector::device_class_switch::options::outlet':'component::switch::entity_component::outlet::name',
  'component::mqtt::selector::device_class_switch::options::switch':'component::switch::entity_component::switch::name',
 }
 mapped=selector_aliases.get(r['key'])
 if raw is None and mapped:
  mp=mapped.split('::');mn=json.loads((source/mp[1]/'strings.json').read_text())
  for mk in mp[2:]:mn=mn[int(mk[1:])] if mk.startswith(':') and mk[1:].isdigit() else mn[mk]
  if isinstance(mn,str) and (mn==r['en'] or re.fullmatch(r'\[%key:[^%]+%\]',mn)):
   raw=mn;r['audit_note']=f'Legacy MQTT selector option mapped to current canonical Core source {mapped}.';r['mapped_current_state_key']=mapped
 # Earlier OpenAI Conversation options were renamed into the current conversation
 # config subentry; only exact English-source matches are accepted.
 openai_aliases={
  'component::openai_conversation::options::step::init::data::search_context_size':'component::openai_conversation::config_subentries::conversation::step::model::data::search_context_size',
  'component::openai_conversation::options::step::init::data::web_search':'component::openai_conversation::config_subentries::conversation::step::model::data::web_search',
  'component::openai_conversation::options::step::init::data_description::search_context_size':'component::openai_conversation::config_subentries::conversation::step::model::data_description::search_context_size',
  'component::openai_conversation::options::step::init::data_description::web_search':'component::openai_conversation::config_subentries::conversation::step::model::data_description::web_search',
 }
 mapped=openai_aliases.get(r['key'])
 if raw is None and mapped:
  mp=mapped.split('::');mn=json.loads((source/mp[1]/'strings.json').read_text())
  for mk in mp[2:]:mn=mn[int(mk[1:])] if mk.startswith(':') and mk[1:].isdigit() else mn[mk]
  if isinstance(mn,str) and mn==r['en']:
   raw=mn;r['audit_note']=f'Legacy OpenAI Conversation option mapped to current config-subentry source {mapped} with exact English match.';r['mapped_current_state_key']=mapped
 # The old MCP config-flow label now reuses the active shared common field.
 if raw is None and r['key']=='component::mcp_server::config::step::user::data::llm_hass_api':
  raw='[%key:common::config_flow::data::llm_hass_api%]';r['audit_note']='Legacy label maps to the currently shared common field with identical English source.'
 # Legacy Lokalise state-attribute aliases were serialized as state_attributes::options::state;
 # current Core stores these values under state:: and points sibling sensors to the owner.
 alias_key=r['key'].replace('::state_attributes::options::state::','::state::')
 if raw is None and alias_key != r['key']:
  ap=alias_key.split('::')
  try:
   anode=json.loads((source/ap[1]/'strings.json').read_text());av=ap[2:]
   for ak in av:anode=anode[int(ak[1:])] if ak.startswith(':') and ak[1:].isdigit() else anode[ak]
   if isinstance(anode,str) and (anode==r['en'] or re.fullmatch(r'\[%key:[^%]+%\]',anode)):
    raw=anode;r['audit_note']='Legacy source path mapped to current state source path.'
  except (OSError,KeyError,IndexError,TypeError,ValueError):pass
 # Lokalise still contains pre-refactor Home Connect select-state aliases.
 # Current Core stores their canonical option source under selector::...::options::...;
 # normalize historical enum suffixes and preserve the referenced canonical key.
 if raw is None and len(parts) >= 5 and parts[0] == 'entity' and parts[1] == 'select' and 'state' in parts:
  try:
   selector=parts[2]; state=parts[-1]
   state=re.sub(r'map([1-3])$',r'map_\1',state)
   state=re.sub(r'r_p_m(\d+)$',r'r_p_m_\1',state)
   state=re.sub(r'stage(\d+)$',r'stage_\1',state)
   state=re.sub(r'g_c(\d+)$',r'g_c_\1',state)
   state=re.sub(r'intensive_stage(\d+)$',r'intensive_stage_\1',state)
   if selector=='current_map':
    state=re.sub(r'^consumer_products_cleaning_robot_enum_type_available_maps_map_(\d+)$',r'map\1',state)
    mapped=f'component::home_connect::entity::select::last_selected_map::state::{state}'
   else:
    mapped=f'component::home_connect::entity::select::{selector}::state::{state}'
   mp=mapped.split('::'); mn=json.loads((source/'home_connect'/'strings.json').read_text())
   for mk in mp[2:]: mn=mn[mk]
   if isinstance(mn,str):
    raw=mn; r['audit_note']=f'Legacy Home Connect select-state key mapped to current Core state key {mapped}.'; r['mapped_current_state_key']=mapped
    owners=re.findall(r'\[%key:([^%]+)%\]',raw)
    if owners:r['mapped_source_key']=owners[0]
  except (OSError,KeyError,IndexError,TypeError,ValueError):pass
 r['source_current']=(raw or '').replace('\\n','\n') if raw is not None else None;r['references']=re.findall(r'\[%key:([^%]+)%\]',raw or '')
 r['source_status']='source-missing' if raw is None else 'reference' if r['references'] else 'source-match' if r['source_current']==r['en'] else 'source-mismatch'
 r['placeholder_match']=sorted(re.findall(r'\{[^{}]+\}',r['en']))==sorted(re.findall(r'\{[^{}]+\}',r['sv']))
Path('.ha-uncovered-0278-precheck.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
from collections import Counter
print(Counter(r['source_status'] for r in rows),'refs',sum(bool(r['references']) for r in rows),'historically reported',sum(r['previously_reported'] for r in rows),'placeholder failures',sum(not r['placeholder_match'] for r in rows))
for r in rows:
 if r['source_status']!='source-match' or not r['placeholder_match'] or r['previously_reported']:
  print(r['position'],r['source_status'],'prev='+str(r['previously_reported']),r['key'],'refs='+repr(r['references']),'|',str(r['en'])[:130].replace('\n',' / '),'|',str(r['sv'])[:130].replace('\n',' / '))
