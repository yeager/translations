import polib,json
from pathlib import Path
changes={
 'QML':{
 'Multivariate binary control plot':'Multivariat styrdiagram för binära data',
 'Data Based':'Datastyrd',
 'Outlier table':'Tabell över avvikande observationer',
 'Continuous ranked probability score':'Kontinuerligt rankat sannolikhetsmått',
 'Dawid–Sebastiani score':'Dawid–Sebastiani-mått',
 'Log score':'Logaritmiskt poängmått',
 'PIT Binned Density Plots':'Densitetsdiagram för grupperade PIT-värden',
 },
 'R':{
 'Outlier Table':'Tabell över avvikande observationer',
 'Outlier Table - Focused':'Tabell över avvikande observationer – avgränsad',
 }
}
rows=[]
for name,items in changes.items():
 p=polib.pofile(name+'-baseline.po')
 for e in p:
  if e.msgid in items:
   rows.append(dict(catalog=name,source=e.msgid,before=e.msgstr,after=items[e.msgid]));e.msgstr=items[e.msgid]
  if name=='R' and e.msgid.startswith('<p style="color:tomato;">') and 'Error proportion limit' in e.msgid:
   old=e.msgstr
   if 'estimation period' in e.msgid:
    e.msgstr=old.replace('Då skattas i genomsnitt %3$.2f datapunkter ligga utanför styrgränserna','Då uppskattas i genomsnitt %3$.2f datapunkter ligga utanför styrgränserna')
   elif 'prediction period' in e.msgid:
    e.msgstr=old.replace('%2$i datapunkter in i prediktionsperioden','%2$i datapunkter in i prediktionsperioden').replace('Då beräknas i genomsnitt %3$.2f datapunkter hamna','Då väntas i genomsnitt %3$.2f datapunkter hamna')
   if old!=e.msgstr:rows.append(dict(catalog=name,source=e.msgid,before=old,after=e.msgstr))
 p.save(name+'-sv.po')
Path('changes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print('Ändrade poster',len(rows))
