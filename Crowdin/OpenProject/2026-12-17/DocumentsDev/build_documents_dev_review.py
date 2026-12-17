#!/usr/bin/env python3
import json, re
from pathlib import Path
import yaml
P=Path(__file__).parent
source_rows=json.loads((P/'all-source-strings-api.json').read_text())
target_rows=json.loads((P/'all-existing-swedish-translations-api.json').read_text())
src=yaml.safe_load((P/'en.yml').read_text())['en']
base_text=(P/'sv.yml').read_text()
base=yaml.safe_load(base_text)['sv']
src_by_key={x['identifier']:x for x in source_rows if not x.get('isHidden') and not x.get('isDuplicate')}
target_by_id={x['stringId']:x for x in target_rows}
# Complete currently missing visible strings and repair clear language, terminology, and format defects.
proposals={
 'documents.active_editors_count': {'one':'%{count} aktiv redigerare','other':'%{count} aktiva redigerare'},
 'documents.show_edit_view.session_ended_notice.action':'Logga in',
 'documents.show_edit_view.session_ended_notice.description':'Din session har löpt ut. Logga in igen för att fortsätta redigera. Ändringar som ännu inte hunnit sparas finns kvar i den här webbläsaren.',
 'oauth.scopes.op:resource:documents:read':'Läsa dokument',
 'oauth.scopes.op:resource:documents:write':'Skriva dokument',
 'documents.admin.collaboration_settings.hocuspocus_server':'Hocuspocus-server',
 'documents.admin.collaboration_settings.hocuspocus_server_secret.caption':'Klistra in hemligheten från Hocuspocus-servern.',
 'documents.admin.collaboration_settings.hocuspocus_server_url.label':'URL till Hocuspocus-server',
 'documents.admin.enable_text_collaboration.description':'När funktionen är aktiverad kan flera användare arbeta i samma dokument samtidigt.\nAlla nya dokument använder den nya redigeraren (BlockNote) och kräver en fungerande anslutning till en\nHocuspocus-server.',
 'documents.admin.enable_text_collaboration.heading':'Samarbete i realtid är inte aktiverat',
 'documents.admin.collaboration_settings.page_header.description_html':'När samarbete i realtid är aktiverat kan flera användare redigera ett dokument samtidigt.\nDet kräver en fungerande [Hocuspocus-server](hocuspocus_server_link).',
 'documents.admin.disable_text_collaboration_dialog.confirmation_checkbox_message':'Jag förstår att jag kan förlora data permanent',
 'documents.admin.disable_text_collaboration_dialog.confirmation_message':'Alla befintliga dokument kan bli otillgängliga. Inaktivera bara funktionen om du är säker på att du vill stänga av\nsamarbete i realtid och BlockNote-redigeraren i den här instansen.',
 'documents.delete_dialog.title':'Ta bort dokument',
 'documents.delete_dialog.heading':'Ta bort dokumentet?',
 'documents.delete_dialog.confirmation_message_html':'Dokumentet och alla bifogade filer tas bort permanent. Är du säker på att du vill fortsätta?',
 'documents.delete_document_type_dialog.at_least_one_type_required.message':'Det måste finnas minst en dokumenttyp. Skapa en till innan du tar bort den här.',
 'documents.delete_document_type_dialog.confirmation_message':'Ingen använder dokumenttypen "%{type_name}" just nu. Du kan ta bort den utan att påverka några befintliga dokument.',
 'documents.delete_document_type_dialog.reassign_message': {'one':'Det finns %{document_count} dokument av typen "%{type_name}" just nu. Välj vilken typ du vill tilldela dokumenten.','other':'Det finns %{document_count} dokument av typen "%{type_name}" just nu. Välj vilken typ du vill tilldela dokumenten.'},
 'documents.delete_document_type_dialog.select_reassign_to_label':'Tilldela dokument till en annan typ',
 'documents.document_categories_deprecation_notice.description':'När den nya dokumentmodulen infördes omvandlades dina befintliga filkategorier till dokumenttyper.\nAlla befintliga dokument flyttades också över till de nya typerna.',
 'documents.label_attachment_author':'Bilagans författare',
 'documents.last_updated_at_html':'Senast sparat %{time}.',
 'documents.menu.types':'Dokumenttyper',
 'documents.new_type':'Ny dokumenttyp',
 'documents.show_edit_view.connection_error_notice.description_server_unavailable':'Det går inte att öppna dokumentet eftersom servern för samarbete i realtid inte kan nås.\nKontakta administratören om problemet kvarstår.',
 'documents.subheader.filter.placeholder':'Skriv här för att söka efter dokumentnamn',
 'documents.text_collaboration_disabled_notice.description':'Det går inte att öppna dokumentet eftersom samarbete i realtid är inaktiverat.\nKontakta administratören för att aktivera funktionen och ge dig åtkomst till dokumentet.',
 'label_document_added':'Dokumentet har lagts till',
}

def get(tree,path):
 c=tree
 for key in path.split('.'):c=c[key]
 return c

def setv(tree,path,value):
 c=tree;keys=path.split('.')
 for key in keys[:-1]:c=c[key]
 c[keys[-1]]=value

def text_for(row):
 if row['contentType']=='application/vnd.crowdin.text+plural':return {q['pluralForm']:q['text'] for q in row['plurals']}
 return row['text']

def norm(value):return value

def source_text(row):return row['text']
visible=[x for x in source_rows if not x.get('isHidden') and not x.get('isDuplicate')]
assert len(visible)==88
assert set(src_by_key)=={x['identifier'] for x in visible}
review=[];new=[];corrected=[];updates={}
for key,value in proposals.items():
 s=src_by_key[key];sid=s['id'];target=target_by_id.get(sid)
 old=text_for(target) if target else None
 if target is None:
  assert old is None,(key,old)
  op='new';new.append(key)
 else:
  assert old is not None
  op='correct-existing'
  if old==value:continue
  corrected.append(key)
 source=source_text(s)
 if isinstance(source,dict):
  assert isinstance(value,dict) and set(value)==set(source),(key,set(value) if isinstance(value,dict) else type(value))
 else:
  assert isinstance(value,str),(key,type(value))
 for form in (source if isinstance(source,dict) else {'text':source}):
  source_form=source[form] if isinstance(source,dict) else source
  value_form=value[form] if isinstance(value,dict) else value
  old_form=(old.get(form) if isinstance(old,dict) else old) if old is not None else None
  ph=lambda v:sorted(re.findall(r'%\{[^}]+\}|%[A-Za-z]',v))
  assert ph(source_form)==ph(value_form),(key,form,'placeholders',ph(source_form),ph(value_form))
  assert source_form.count('\n')==value_form.count('\n'),(key,form,'newlines',source_form.count('\n'),value_form.count('\n'))
  assert re.findall(r'</?[A-Za-z][^>]*>',source_form)==re.findall(r'</?[A-Za-z][^>]*>',value_form),(key,form,'markup')
 review.append({'stringId':sid,'identifier':key,'source':source,'translation':value,'oldTranslationId':(target.get('translationId') if target and not target.get('plurals') else None),'oldTranslation':old,'operation':op,'revision':s['revision'],'context':s['context'],'hidden':False,'duplicate':False})
 updates[key]=value
# Use live Crowdin text for complete visible and hidden/duplicate entries, then apply review changes.
current={}
for s in source_rows:
 row=target_by_id.get(s['id'])
 if not row:continue
 current[s['identifier']]=text_for(row)
# Do not use prior GitHub targets for Crowdin entries. Patches to duplicate entries use the master translation.
for key,value in current.items():setv(base,key,value)
for key,value in updates.items():setv(base,key,value)
# ensure complete locale tree mirrors source structure
assert set(src)==set(base),(set(src)-set(base),set(base)-set(src))
for key in src_by_key:
 source=get(src,key);target=get(base,key)
 if isinstance(source,dict):assert isinstance(target,dict) and set(source)==set(target),(key,source,target)
# Replace only the YAML scalar nodes for changed paths, preserving the rest of the upstream file.
root=yaml.compose(base_text)
def descend(node,keys):
 cur=node
 for key in keys:
  if not isinstance(cur,yaml.MappingNode):raise TypeError(keys)
  k_node,v_node=next((k,v) for k,v in cur.value if k.value==key)
  cur=v_node
 return cur
patches=[]
for key,value in updates.items():
 if isinstance(value,dict):
  for form,v in value.items():patches.append((f'{key}.{form}',v))
 else:patches.append((key,value))
# Additionally refresh the five source rows hidden as duplicates, which can differ from raw upstream sv.yml.
for key,value in current.items():
 if key not in updates and get(yaml.safe_load(base_text)['sv'],key)!=value:
  if isinstance(value,dict):
   for form,v in value.items():patches.append((f'{key}.{form}',v))
  else:patches.append((key,value))
repls=[]
for key,value in patches:
 node=descend(root,['sv']+key.split('.'))
 replacement=json.dumps(value,ensure_ascii=False)
 if node.style in ('|','>'):replacement+='\n'
 repls.append((node.start_mark.index,node.end_mark.index,replacement))
patched=base_text
for a,b,r in sorted(repls,reverse=True):patched=patched[:a]+r+patched[b:]
assert yaml.safe_load(patched)['sv']==base,(yaml.safe_load(patched)['sv'],base)
(P/'sv.yml').write_text(patched)
(P/'reviewed-delta.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
(P/'reviewed-translations.json').write_text(json.dumps([{'stringId':r['stringId'],'identifier':r['identifier'],'source':r['source'],'translation':r['translation'],'addToTm':False} for r in review],ensure_ascii=False,indent=2)+'\n')
(P/'reviewed-active-current.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
(P/'reviewed-corrections.json').write_text(json.dumps([r for r in review if r['operation']=='correct-existing'],ensure_ascii=False,indent=2)+'\n')
(P/'reviewed-new.json').write_text(json.dumps([r for r in review if r['operation']=='new'],ensure_ascii=False,indent=2)+'\n')
(P/'reviewed-changes.diff').write_text('')
(P/'build-summary.json').write_text(json.dumps({'sourceRecords':len(source_rows),'visibleStrings':len(visible),'targetRecords':len(target_rows),'newStrings':len(new),'correctedStrings':len(corrected),'changedStrings':len(review),'changedTranslations':len(patches),'patches':patches,'missingVisibleAfterProposals':0,'hiddenDuplicateRows':sum(bool(x.get('isHidden') or x.get('isDuplicate')) for x in source_rows)},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'visible':len(visible),'targetRows':len(target_rows),'newStrings':len(new),'correctedStrings':len(corrected),'changedStrings':len(review),'changedValues':len(patches),'keys':[(r['stringId'],r['identifier'],r['operation']) for r in review]},ensure_ascii=False,indent=2))
