import collections,csv,difflib,json
from pathlib import Path
import sys
import re
r=Path(__file__).resolve().parent
src=Path(sys.argv[1]) if len(sys.argv)>1 else r/"inputs"
prior=r/'prior'
paths={'web':'apps/web/lib/i18n/locales/sv/translation.json','mobile':'apps/mobile/lib/i18n/locales/sv.json'}
def read(p):return json.loads(p.read_text())
def flat(d,p=()):
    if isinstance(d,dict):
        for k,v in d.items():yield from flat(v,p+(k,))
    elif isinstance(d,str):yield p,d
def at(d,key):
    for k in key:d=d[k]
    return d
def put(d,key,value):
    for k in key[:-1]:d=d[k]
    d[key[-1]]=value
reviewed={
    ('web',('actions','edit')):'Redigera',
    ('web',('lists','collaborators','invitation_sent')):'Inbjudan skickad',
    ('mobile',('settings','reader_preview_text')):'Flygande bäckasiner söka hwila på mjuka tuvor. Xylofonens sköna ljud väcker glada fjärilar över ängen!',
}
conflicts=[]; changes=[]; patches=[]
for area,path in paths.items():
    olden=dict(flat(read(src/f'base-{area}-en.json')))
    oldsv=dict(flat(read(src/f'base-{area}-sv.json')))
    en=dict(flat(read(src/f'{area}-en.json')))
    live=read(src/f'{area}-sv.json');current=dict(flat(live))
    local=dict(flat(read(prior/path)))
    out=read(src/f'{area}-en.json')
    for key,english in en.items():
        previous=oldsv.get(key);upstream=current.get(key);proposal=local.get(key)
        if key not in olden:
            value=upstream or ('Dela som bild' if key==('highlights','share_as_image') else english)
            if value==english:conflicts.append([area,'.'.join(key),'new_source',english,upstream,proposal])
        elif olden[key]!=english:
            value=upstream or english
            conflicts.append([area,'.'.join(key),'source_changed',english,upstream,proposal])
        elif upstream!=previous:
            value=upstream or proposal or english
            if proposal and proposal!=previous and proposal!=upstream:
                conflicts.append([area,'.'.join(key),'upstream_changed',english,upstream,proposal])
        else:
            value=proposal or upstream or english
        value=reviewed.get((area,key),value)
        if upstream!=value:changes.append([area,'.'.join(key),english,upstream,value])
        put(out,key,value)
    dest=r/'proposed'/path;dest.parent.mkdir(parents=True,exist_ok=True)
    text=json.dumps(out,ensure_ascii=False,indent=2)+'\n';dest.write_text(text)
    old=(src/f'{area}-sv.json').read_text()
    patches.extend(difflib.unified_diff(old.splitlines(True),text.splitlines(True),fromfile='a/'+path,tofile='b/'+path))
(r/'review.patch').write_text(''.join(patches))
for filename,header,rows in [('changes.tsv',['area','key','english','upstream','proposal'],changes),('conflicts.tsv',['area','key','reason','english','upstream','old_proposal'],conflicts)]:
    with (r/filename).open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t');w.writerow(header);w.writerows(rows)
print('proposed changes',len(changes),'review conflicts',len(conflicts))
