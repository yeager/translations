import pathlib,xml.etree.ElementTree as ET,re,copy,collections
D=pathlib.Path(__file__).parent
root=ET.parse(D/'musacad-live.ts').getroot()
previous_keys={(c.findtext('name'),m.findtext('source')) for c in ET.parse(D/'musacad-prompts.ts').getroot().findall('context') for m in c.findall('message')}
previous={int(s.split('|',1)[0]) for s in ((D/'musacad-manual.tsv').read_text()+(D/'musacad-reuse.tsv').read_text()).splitlines()}
phrases=dict(x.split('|',1) for x in """a positive distance.|ett positivt avstånd.
a distance of 0 or more.|ett avstånd på minst 0.
a distance of zero or more.|ett avstånd på minst noll.
a distance.|ett avstånd.
a finite number.|ett ändligt tal.
a lineweight from 0 to 2.11 mm, or BYLAYER.|en linjebredd från 0 till 2,11 mm eller BYLAYER.
a lineweight from 0 to 2.11 mm.|en linjebredd från 0 till 2,11 mm.
a nonzero angle.|en vinkel som inte är noll.
a number, 0 or more.|ett tal på minst 0.
a number.|ett tal.
a numeric scale.|en numerisk skala.
a numeric value.|ett numeriskt värde.
a point, a scale factor (nX or nXP), or an option keyword.|en punkt, en skalfaktor (nX eller nXP) eller ett alternativnyckelord.
a point, or a distance with the cursor showing the direction.|en punkt eller ett avstånd med markören som visar riktningen.
a positive distance.|ett positivt avstånd.
a positive height.|en positiv höjd.
a positive integer within the supported range.|ett positivt heltal inom det tillåtna intervallet.
a positive integer.|ett positivt heltal.
a positive length.|en positiv längd.
a positive magnification (nX) or height.|en positiv förstoring (nX) eller höjd.
a positive number.|ett positivt tal.
a positive scale factor.|en positiv skalfaktor.
a positive scale.|en positiv skala.
a positive size.|en positiv storlek.
a positive spacing, ON, OFF or an option.|ett positivt avstånd, ON, OFF eller ett alternativ.
a positive spacing.|ett positivt avstånd.
a positive value.|ett positivt värde.
a positive whole number, All or Last.|ett positivt heltal, All eller Last.
a precision from 0 to 99.|en precision från 0 till 99.
a radius greater than zero.|en radie större än noll.
a scale factor (nX or nXP).|en skalfaktor (nX eller nXP).
a spacing of zero or more.|ett avstånd på minst noll.
a valid angle.|en giltig vinkel.
a value of 0 or more.|ett värde på minst 0.
a whole number.|ett heltal.
a width of 0 or more.|en bredd på minst 0.
a width of zero or more.|en bredd på minst noll.
an angle between -360 and 360, not 0.|en vinkel mellan -360 och 360, skild från 0.
an angle greater than 0, up to 360.|en vinkel större än 0 och högst 360.
an angle in degrees.|en vinkel i grader.
an angle.|en vinkel.
an integer value.|ett heltalsvärde.
an offset of zero or more.|en förskjutning på minst noll.
numeric distance or second point.|ett numeriskt avstånd eller en andra punkt.
numeric distance or two points.|ett numeriskt avstånd eller två punkter.
numeric distance.|ett numeriskt avstånd.
valid numeric angle or second point.|en giltig numerisk vinkel eller en andra punkt.
valid numeric angle or two points.|en giltig numerisk vinkel eller två punkter.
valid numeric angle.|en giltig numerisk vinkel.
a point: |en punkt: 
base point: |baspunkt: 
center point: |mittpunkt: 
angle vertex: |vinkelspets: 
start point: |startpunkt: 
end point: |slutpunkt: 
a block name.|ett blocknamn.
a distance greater than 0.|ett avstånd större än 0.
a distance of zero or more.|ett avstånd på minst noll.""".splitlines())
phrases.update(dict(x.split('|',1) for x in (D/'musacad-phrases.tsv').read_text().splitlines()))
phrases.update(dict(x.split('|',1) for x in (D/'musacad-phrases-extra.tsv').read_text().splitlines()))
verbs={'Requires ':'Kräver ','Specify ':'Ange ','Enter ':'Ange ','Select ':'Välj '}
def tail(s):
 if s in phrases:return phrases[s]
 m=re.fullmatch(r'(.+?)([.:])( *)',s)
 if m:
  k=m[1].lower()
  if k in phrases:return phrases[k]+m[2]+m[3]
  q=re.fullmatch(r'(.+?) (<[^<>]+>)',k,re.I)
  if q and q[1] in phrases:
   original=re.fullmatch(r'(.+?) (<[^<>]+>)',m[1],re.I)
   return phrases[q[1]]+' '+original[2]+m[2]+m[3]
 m=re.fullmatch(r'an integer between (-?\d+|%1) and (-?\d+|%2)\.',s)
 if m:return f'ett heltal mellan {m[1]} och {m[2]}.'
 m=re.fullmatch(r'a whole number from (\d+|%1) to (\d+|%2)\.',s)
 if m:return f'ett heltal från {m[1]} till {m[2]}.'
 m=re.fullmatch(r'(first|second|next|start|end|base|center) point[.:]( ?)',s,re.I)
 if m:
  a={'first':'första punkten','second':'andra punkten','next':'nästa punkt','start':'startpunkt','end':'slutpunkt','base':'baspunkt','center':'mittpunkt'}[m[1].lower()]
  return a+re.search(r'[.:]',s)[0]+m[2]
 return None
out=ET.Element('TS',{'version':'2.1','language':'sv','sourcelanguage':'en'});i=0;count=0
for ctx in root.findall('context'):
 c=ET.Element('context');ET.SubElement(c,'name').text=ctx.findtext('name')
 for m in ctx.findall('message'):
  j=i;i+=1
  if j in previous or (ctx.findtext('name'),m.findtext('source')) in previous_keys or m.get('numerus')=='yes':continue
  tr=m.find('translation');s=m.findtext('source') or ''
  if tr is None or tr.get('type')!='unfinished':continue
  t=None
  for en,sv in verbs.items():
   if s.startswith(en):
    z=tail(s[len(en):])
    if z is not None:t=sv+z
    break
  if t is None:continue
  assert collections.Counter(re.findall(r'%\d+|%n',s))==collections.Counter(re.findall(r'%\d+|%n',t)),j
  n=copy.deepcopy(m);q=n.find('translation');q.attrib.clear();q.text=t;c.append(n);count+=1
 if len(c)>1:out.append(c)
ET.indent(out);(D/'musacad-prompts-extra.ts').write_text('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE TS>\n'+ET.tostring(out,encoding='unicode')+'\n')
print('count',count)
