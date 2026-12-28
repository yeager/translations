import json,polib
base=json.load(open('helixscreen-helixscreen-argos-protected-draft.json'))
p=polib.pofile('helixscreen-reviewed-410.po')
for e in p:
 assert e.msgctxt in base
 base[e.msgctxt]=e.msgstr
json.dump(base,open('helixscreen-local-merged-410.json','w'),ensure_ascii=False,indent=2)
print('catalog entries',len(base),'locally reviewed',len(p),'remaining machine draft',len(base)-len(p))
