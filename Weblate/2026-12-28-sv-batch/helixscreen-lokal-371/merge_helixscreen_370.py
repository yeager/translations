import json,polib
base=json.load(open('helixscreen-helixscreen-argos-protected-draft.json'))
p=polib.pofile('helixscreen-reviewed-370.po')
for e in p:
 assert e.msgctxt in base
 base[e.msgctxt]=e.msgstr
json.dump(base,open('helixscreen-local-merged-370.json','w'),ensure_ascii=False,indent=2)
print('catalog entries',len(base),'locally reviewed',len(p),'remaining machine draft',len(base)-len(p))
