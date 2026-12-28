import pathlib,polib,re,collections
D=pathlib.Path(__file__).parent
for key,fn in [('plugin-fityk-importer','curve-fityk-sv.tsv'),('plugin-x-axis-calibration','curve-calibration-sv.tsv'),('plugin-spe-manager','curve-spe-sv.tsv')]:
 p=polib.pofile(str(D/'live-sources/curvemole'/key/'source.po'))
 vals={int(x.split('|',1)[0]):x.split('|',1)[1].replace('\\n','\n') for x in (D/fn).read_text().splitlines()}
 assert len(p)==len(vals),(key,len(p),len(vals))
 for i,e in enumerate(p):
  t=vals[i]
  pat=r'\$?\{[^{}]+\}|https?://[^\s]+'
  assert collections.Counter(re.findall(pat,e.msgid))==collections.Counter(re.findall(pat,t)),(key,i)
  if e.msgid_plural:
   changes={
    ('plugin-fityk-importer',33):('datapunkt saknas','datapunkter saknas'),
    ('plugin-fityk-importer',38):('punkt utan','punkter utan'),
    ('plugin-x-axis-calibration',43):('spektrum sträcker','spektra sträcker'),
    ('plugin-x-axis-calibration',57):('referens,','referenser,'),
    ('plugin-spe-manager',15):('{count} spektrum','{count} spektra'),
    ('plugin-spe-manager',54):('{count} spektrum visas','{count} spektra visas'),
    ('plugin-spe-manager',66):('{count} spektrum lämnades oförändrat','{count} spektra lämnades oförändrade'),
    ('plugin-spe-manager',90):('{count} spektrum','{count} spektra'),
    ('plugin-spe-manager',91):('{count} spektrum saknar laservåglängd och förblir','{count} spektra saknar laservåglängd och förblir'),
    ('plugin-spe-manager',92):('{count} spektrum','{count} spektra'),
    ('plugin-spe-manager',93):('{count} spektrum','{count} spektra'),
    ('plugin-spe-manager',104):('{count} fil saknar','{count} filer saknar')}
   if (key,i) in changes:
    a,b=changes[key,i];assert a in t,(key,i,t);plural=t.replace(a,b)
   else:plural=t
   e.msgstr='';e.msgstr_plural={0:t,1:plural}
  else:e.msgstr=t
  e.flags=[x for x in e.flags if x!='fuzzy']
 p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
 out=D/'manual-reviewed/curvemole';out.mkdir(parents=True,exist_ok=True);p.save(str(out/(key+'.po')))
p=polib.pofile(str(D/'live-sources/curvemole/plugin-cosmic-ray-removal/source.po'))
vals={int(x.split('|',1)[0]):x.split('|',1)[1] for x in (D/'curve-cosmic-sv.tsv').read_text().splitlines()}
assert len(p)==len(vals)
for i,e in enumerate(p):
 t=vals[i]
 assert collections.Counter(re.findall(r'\{[^{}]+\}',e.msgid))==collections.Counter(re.findall(r'\{[^{}]+\}',t)),i
 if e.msgid_plural:
  plural={48:t.replace('punkt utan','punkter utan').replace('den först','dem först'),64:t.replace('{count} kandidat:','{count} kandidater:'),77:t.replace('{count} korrigering','{count} korrigeringar').replace('godkänd.','godkända.')}.get(i)
  assert plural
  e.msgstr='';e.msgstr_plural={0:t,1:plural}
 else:e.msgstr=t
 e.flags=[x for x in e.flags if x!='fuzzy']
p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
p.save(str(D/'manual-reviewed/curvemole/plugin-cosmic-ray-removal.po'))
p=polib.pofile(str(D/'live-sources/curvemole/plugin-ruby-fluorescence-pressure-monitor/source.po'))
vals={int(x.split('|',1)[0]):x.split('|',1)[1].replace('\\n','\n') for x in (D/'curve-ruby-sv.tsv').read_text().splitlines()}
assert len(p)==len(vals)
for i,e in enumerate(p):
 t=vals[i]
 assert collections.Counter(re.findall(r'\{[^{}]+\}',e.msgid))==collections.Counter(re.findall(r'\{[^{}]+\}',t)),i
 if e.msgid_plural:
  assert i==177
  e.msgstr='';e.msgstr_plural={0:t,1:t.replace('replikat slutfört','replikat slutförda')}
 else:e.msgstr=t
 e.flags=[x for x in e.flags if x!='fuzzy']
p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
p.save(str(D/'manual-reviewed/curvemole/plugin-ruby-fluorescence-pressure-monitor.po'))
