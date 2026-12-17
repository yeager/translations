#!/usr/bin/env python3
"""Create a local-only, reviewed Vikunja delta from today's Crowdin snapshot."""
import json, re, copy
from pathlib import Path
P=Path(__file__).parent
snap=json.loads((P/'project-before-component.json').read_text())
missing={x['identifier']:x for x in snap['missingStrings']}
T={
 'project.share.accessCleanup.others.deleteWebhooks':'Ta bort webhooks som de äger',
 'project.share.accessCleanup.others.keptWebhooksHelp':
  'De webhooks som blir kvar överförs till dig och fortsätter skicka till samma adress. Om du inte har behörighet att redigera projektet inaktiveras de tills någon med sådan behörighet aktiverar dem.',
 'project.share.accessCleanup.others.revokeLinkShares':'Återkalla länkdelningar som de har skapat',
 'project.share.accessCleanup.self.intro':'I projekt som du förlorar åtkomst till förlorar du också:',
 'project.share.accessCleanup.self.webhooks':'webhooks som du äger',
 'project.share.accessCleanup.self.revokeLinkShares':'Återkalla länkdelningar som du har skapat',
 'project.share.accessLossConfirm.header':'Vissa användare förlorar åtkomsten',
 'project.share.accessLossConfirm.text':'Efter flytten kan vissa användare inte längre se det här projektet eller projekt under det. De har skapat {created} där.',
 'project.share.accessLossConfirm.webhooks':{'one':'{count} webhook','other':'{count} webhookar'},
 'project.share.accessLossConfirm.linkShares':{'one':'{count} länkdelning','other':'{count} länkdelningar'},
 'project.share.accessLossConfirm.webhooksAndLinkShares':'{webhooks} och {linkShares}',
 'project.share.accessLossConfirm.cleanupText':'Deras åtkomst upphör när projektet flyttas. De förlorar också:',
 'project.webhooks.enable':'Aktivera webhook',
 'project.webhooks.disabledWarning':'Inaktiverad. Om du aktiverar den här webhooken överförs den till dig. Den fortsätter skicka till samma adress med din åtkomst till projektet.',
 'misc.owner':'Ägare',
 'task.bulkEdit.selectAllMatching':{'one':'Markera {count} uppgift','other':'Markera alla {count} uppgifter'},
 'task.bulkEdit.selectedAll':{'one':'{count} uppgift markerad','other':'Alla {count} uppgifter markerade'},
 'task.bulkEdit.confirmTitle':{'one':'Uppdatera {count} uppgift?','other':'Uppdatera {count} uppgifter?'},
 'task.bulkEdit.confirmText':'Det här ändrar alla uppgifter som matchar det aktuella filtret och sökningen, även uppgifter som inte visas på sidan.',
 'task.bulkEdit.bucket':'Kolumn',
 'task.bulkEdit.chooseAnotherProject':'Välj ett annat projekt',
 'task.bulkEdit.defaultBucket':'{title} (förvald kolumn)',
 'task.reference.title':'Länkade objekt',
 'task.reference.opensInNewTab':'(öppnas i en ny flik)',
 'team.edit.delete.cleanupText':'Teammedlemmar som förlorar åtkomst till projekt på grund av detta förlorar också:',
 'team.edit.deleteUser.cleanupText':'I projekt som användaren förlorar åtkomst till förlorar hen också:',
 'error.3022':'Användare skulle förlora åtkomsten till projekt som innehåller webhooks de äger eller länkdelningar de har skapat (webhooks: {webhooks}, länkdelningar: {link_shares}).',
 'error.4043':'För många uppgifter har valts för en enda massuppdatering.',
}
assert len(T)==28,(len(T),sorted(T))
assert set(T)==set(missing),(set(T)-set(missing),set(missing)-set(T))
en=json.loads((P/'en.json').read_text())
sv=json.loads((P/'sv-SE.json').read_text())
def get(tree,path):
 cur=tree
 for part in path.split('.'): cur=cur[part]
 return cur
def put(tree,path,val):
 cur=tree
 parts=path.split('.')
 for part in parts[:-1]: cur=cur.setdefault(part,{})
 cur[parts[-1]]=val
def leaves(tree,prefix=''):
 if isinstance(tree,dict):
  for k,v in tree.items(): yield from leaves(v,f'{prefix}.{k}' if prefix else k)
 else: yield prefix,tree
source_leaves=dict(leaves(en))
assert all(source_leaves.get(k)==missing[k]['text'] for k in T), 'Crowdin sources differ from full source file'
forms=[];review=[];flat=[]
for key,val in T.items():
 s=missing[key];src=s['text']
 if isinstance(val,dict):
  # Vue I18n pipe-form plurals are embedded in a plain Crowdin string.
  assert not s['hasPlurals'] and set(val)=={'one','other'} and ' | ' in src,(key,s)
  src_forms=src.split(' | ',1);assert len(src_forms)==2,(key,src)
  joined=val['one']+' | '+val['other']
  forms.append({'stringId':s['id'],'languageId':'sv-SE','text':joined,'addToTm':False})
  flat.append({'stringId':s['id'],'fileId':s['fileId'],'context':key,'source':src,'translation':joined})
 else:
  assert not s['hasPlurals'],(key,s)
  forms.append({'stringId':s['id'],'languageId':'sv-SE','text':val,'addToTm':False})
  flat.append({'stringId':s['id'],'fileId':s['fileId'],'context':key,'source':src,'translation':val})
 stored=val['one']+' | '+val['other'] if isinstance(val,dict) else val
 put(sv,key,stored)
 review.append({'stringId':s['id'],'identifier':key,'context':s['context'],'source':src,'translation':stored,'pluralForms':val if isinstance(val,dict) else None})
(P/'reviewed-translations.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
(P/'upload-payload.json').write_text(json.dumps(forms,ensure_ascii=False,indent=2)+'\n')
(P/'reviewed-delta.json').write_text(json.dumps(flat,ensure_ascii=False,indent=2)+'\n')
(P/'sv-SE-reviewed.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
# TM results are advisory: exact source matches only; never auto-adopt them.
import xml.etree.ElementTree as ET
tm=[]
tmfile=Path('/home/yeager/Dokument/ChatGPT/l10n/.ha-batch214-tm-main/sv-crowdin.tmx')
root=ET.parse(tmfile).getroot()
for tu in root.iter('tu'):
 seg={x.attrib.get('{http://www.w3.org/XML/1998/namespace}lang','').lower():''.join(x.itertext()).strip() for x in tu.findall('.//seg')}
 enseg=next((v for k,v in seg.items() if k.startswith('en')),None); svseg=next((v for k,v in seg.items() if k.startswith('sv')),None)
 if enseg is not None and svseg is not None:
  for x in review:
   src=x['source']
   if isinstance(src,str) and enseg.casefold()==src.casefold(): tm.append({'stringId':x['stringId'],'source':src,'candidate':svseg,'decision':'reviewed-only; not automatically accepted'})
(P/'tm-audit.json').write_text(json.dumps({'file':str(tmfile),'units':len(list(root.iter('tu'))),'exactCandidates':tm},ensure_ascii=False,indent=2)+'\n')
# A compact terminology list records project-specific established choices.
tbx='''<?xml version="1.0" encoding="UTF-8"?>\n<martif type="TBX"><martifHeader><fileDesc><sourceDesc><p>Vikunja UI Swedish terms reviewed against current sv-SE catalog</p></sourceDesc></fileDesc></martifHeader><text><body>\n'''
for i,(a,b) in enumerate([('task','uppgift'),('bucket','kolumn'),('webhook','webhook'),('link share','länkdelning'),('owner','ägare'),('access','åtkomst'),('project','projekt')],1):
 tbx+=f'<termEntry id="vik-{i}"><langSet xml:lang="en"><tig><term>{a}</term></tig></langSet><langSet xml:lang="sv"><tig><term>{b}</term></tig></langSet></termEntry>\n'
tbx+='</body></text></martif>\n'
(P/'vikunja-terms.tbx').write_text(tbx)
# Compare literal format-bearing tokens and markup across every plural form.
def varset(s): return sorted(re.findall(r'\{[^{}]+\}',s))
def tags(s): return re.findall(r'</?[A-Za-z][^>]*>',s)
checks=[]
for x in flat:
 srcs=x['source'].split(' | ') if ' | ' in x['source'] else [x['source']]
 tgts=x['translation'].split(' | ') if ' | ' in x['translation'] else [x['translation']]
 assert len(srcs)==len(tgts),(x['context'],'plural count')
 for i,(src,tgt) in enumerate(zip(srcs,tgts)):
  assert varset(src)==varset(tgt),(x['context'],'placeholder mismatch',src,tgt,varset(src),varset(tgt))
  assert tags(src)==tags(tgt),(x['context'],'markup mismatch')
  assert src.count('\n')==tgt.count('\n'),(x['context'],'newline mismatch')
 checks.append({'stringId':x['stringId'],'identifier':x['context'],'forms':len(srcs),'placeholdersMarkupAndNewlines':'passed'})
(P/'format-checks.json').write_text(json.dumps({'entries':len(flat),'forms':len(forms),'checks':checks,'result':'passed'},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'strings':len(review),'forms':len(forms),'pluralStrings':sum(isinstance(x['translation'],dict) for x in flat),'exactTmCandidates':len(tm),'formatChecks':'passed'},ensure_ascii=False,indent=2))
