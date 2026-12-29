from pathlib import Path
import json,csv
root=Path(__file__).resolve().parent
rel='apps/web/lib/i18n/locales/sv/translation.json'
p=root/'proposed'/rel
d=json.loads(p.read_text())
source=json.loads((root/'upstream/apps/web/lib/i18n/locales/en/translation.json').read_text())
changes={
'settings.info.delete_account.description':'Radera ditt konto och alla tillhörande uppgifter permanent.',
'settings.backups.list.description':'En säkerhetskopia av dina bokmärken, taggar, anteckningar och listor i JSON-format, komprimerad som ZIP. Återställ den genom att packa upp den och importera den under <1>Importera / exportera</1>.',
'preview.restore_archived':'Avarkivera',
'keyboard_shortcuts.toggle_archive':'Arkivera / avarkivera',
'bookmark_limit.free_used_one':'Du har använt {{count, number}} av dina kostnadsfria bokmärken',
'bookmark_limit.free_used_other':'Du har använt {{count, number}} av dina kostnadsfria bokmärken',
}
def locate(obj,key):
 parts=key.split('.')
 for part in parts[:-1]:obj=obj[part]
 return obj,parts[-1]
rows=[]
for k,new in changes.items():
 obj,leaf=locate(d,k);src,skey=locate(source,k)
 rows.append((k,src[skey],obj[leaf],new));obj[leaf]=new
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
with (root/'context-pass-7.tsv').open('w',newline='') as h:
 w=csv.writer(h,delimiter='\t');w.writerow(['key','English','previous','revised']);w.writerows(rows)
