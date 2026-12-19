import json,re,html,subprocess
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'reviewed-translations.json').read_text())

def clean(s):
 s=re.sub(r'<code(?: [^>]*)?>.*?</code>',' ',s,flags=re.S|re.I)
 s=re.sub(r'<[^>]+>',' ',s)
 s=html.unescape(s)
 s=s.replace('::: tip',' ')
 s=re.sub(r'https?://\S+',' ',s)
 s=re.sub(r'QOwnNotesAPI-appen?|QOwnNotesAPI',' ',s,flags=re.I)
 s=re.sub(r'ownClouds?|Nextclouds?|CalDAV|Markdown|Dropbox|Syncthing|Resilio\s+Sync|GitHub|QOwnNotes',' ',s,flags=re.I)
 s=re.sub(r'[`*_\[\]()]',' ',s)
 return re.sub(r'\s+',' ',s).strip()
plain=[]; sv=[]
for x in rows:
 text=clean(x['translation']);plain.append({'stringId':x['stringId'],'text':text})
 p=subprocess.run(['svlang','--json','check','--text',text],capture_output=True,text=True)
 try:r=json.loads(p.stdout)
 except:r={'raw':p.stdout+p.stderr}
 sv.append({'stringId':x['stringId'],'context':x.get('context'),'translation':x['translation'],'checkedText':text,'analysis':r})
unknownInput='\n'.join(x['text'] for x in plain)+'\n'
(D/'svlang-clean-input.txt').write_text(unknownInput,encoding='utf-8')
(D/'svlang-per-string.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
(D/'hunspell-swedish-text-input.txt').write_text(unknownInput,encoding='utf-8')
print(json.dumps({'entries':len(sv),'allWritable':sum(not x.get('analysis',{}).get('writing_issues') and not x.get('analysis',{}).get('anglicisms') for x in sv),'scores':[x.get('analysis',{}).get('naturalness_score') for x in sv],'perString':sv},ensure_ascii=False,indent=2))
