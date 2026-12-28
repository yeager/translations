import polib,re,collections,json
p=polib.pofile('repaired-qa-helixscreen.po')
idx={e.msgctxt:e for e in p}
out=polib.POFile();out.metadata=p.metadata
pat=lambda s:collections.Counter(re.findall(r'\{[^{}]*\}|%(?:\.\d+)?(?:zu|lu|[a-zA-Z])',s))
for l in open('helixscreen-review-360.tsv'):
 i,t=l.rstrip('\n').split('|',1);t=t.replace(r'\n','\n');e=idx[i]
 # Whitespace at fragment boundaries is part of the UI.
 if pat(e.msgid)!=pat(t):raise ValueError((i,pat(e.msgid),pat(t)))
 out.append(polib.POEntry(msgctxt=i,msgid=e.msgid,msgstr=t,flags=['fuzzy']))
out.save('helixscreen-reviewed-360.po')
print('reviewed',len(out))
