import json,polib,re,collections,xml.etree.ElementTree as ET
u={x['context']:x['source'] for x in json.load(open('blocked-units-422/yumaplayer--yumaplayer.json'))['rows']}
m=json.load(open('blocked-draft-input/yumaplayer/yumaplayer/manifest.json'))
p={int(e.msgctxt):e for e in polib.pofile('yumaplayer-reviewed.po')}
def decode(s):
 s=s.replace(r'\\u',r'\u').replace(r'\\n',r'\n').replace(r'\"','"').replace(r"\'","'")
 s=re.sub(r'\\u([0-9a-fA-F]{4})',lambda m:chr(int(m[1],16)),s)
 return s.replace(r'\n','\n')
def android(s):
 return s.replace('\\','\\\\').replace('\n',r'\n').replace("'","\\'").replace('"',r'\"')
groups=collections.defaultdict(dict)
for x in m:
 k=x['path'][0];q=x['path'][1] if len(x['path'])>1 else None
 assert k in u and x['index'] in p,(k,q)
 assert q not in groups[k]
 groups[k][q]=decode(p[x['index']].msgstr)
assert set(groups)==set(u)
# Normalize two source-escape artefacts in the Swedish draft.
groups['hide_playlist_confirm'][None]='Dölj "%1$s" från biblioteket?'
groups['together_requesting_song_change'][None]='Ber värden byta låt…'
root=ET.Element('resources');bad=[]
fmt=re.compile(r'%(?:\d+\$)?[-+#0]*(?:\d+|\*)?(?:\.\d+)?(?:hh|ll|[hljztL])?[diuoxXfFeEgGaAcspn%]')
for k,forms in groups.items():
 src=u[k]
 if None in forms:
  assert len(forms)==1,k
  t=forms[None];e=ET.SubElement(root,'string',{'name':k});e.text=android(t)
  pairs=[(src[0],t)]
 else:
  assert 'other' in forms,k
  e=ET.SubElement(root,'plurals',{'name':k});pairs=[]
  for q,t in forms.items():
   ET.SubElement(e,'item',{'quantity':q}).text=android(t)
   s=src[0 if q=='one' else min(1,len(src)-1)]
   pairs.append((s,t))
 for s,t in pairs:
  if collections.Counter(fmt.findall(s))!=collections.Counter(fmt.findall(t)):
   bad.append({'key':k,'source':s,'target':t})
ET.indent(root,space='    ')
ET.ElementTree(root).write('yumaplayer-sv-weblate-422.xml',encoding='utf-8',xml_declaration=True)
json.dump(bad,open('yumaplayer-422-format-review.json','w'),ensure_ascii=False,indent=2)
print('Resurser',len(groups),'formatavvikelser',len(bad))
