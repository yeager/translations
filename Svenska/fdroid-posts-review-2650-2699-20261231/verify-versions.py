import polib,re,json
from pathlib import Path
d=Path(__file__).parent
p=polib.pofile(str(d/'website-posts.sv.po'))
for i in range(2650,2700):
 a,b=p[i].msgid,p[i].msgstr
 x=re.search(r'from (.+?) to (.+?)\s*$',a)
 y=re.search(r'från (.+?) till (.+?)\s*$',b)
 urls=lambda s:re.findall(r'https?://[^\s)]+',s)
 assert x and y and x.groups()==y.groups(),i
 assert urls(a)==urls(b),i
 assert re.split(r' was (?:\[)?updated',a)[0]==re.split(r' (?:\[)?uppdaterades',b)[0],i
(d/'version-check.json').write_text(json.dumps({'range':[2650,2699],'checked':50,'version_name_and_url_mismatches':0},indent=2)+'\n')
