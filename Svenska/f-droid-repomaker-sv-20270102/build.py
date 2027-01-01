from pathlib import Path
import polib,re,collections,json
p=Path(__file__).parent
report={}
for name,dest in [('django','django'),('djangojs','djangojs')]:
 po=polib.pofile(str(p/(name+'.pot')))
 mapping={}
 for line in (p/(name+'.tsv')).read_text().splitlines():
  k,v=line.split('|',1);mapping[int(k)]=v
 entries=[e for e in po if e.msgid and not e.obsolete]
 assert set(mapping)==set(range(len(entries))),(name,len(mapping),len(entries))
 po.metadata.update({'Language':'sv','Language-Team':'Swedish','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=n != 1;','PO-Revision-Date':'2027-01-02 00:00+0000','Last-Translator':'Swedish localization contributors'})
 pat=re.compile(r'%\([^)]+\)[a-z]|%[sd]|\{[^{}]+\}')
 for i,e in enumerate(entries):
  v=mapping[i].replace(r"\t", "\t")
  assert collections.Counter(pat.findall(e.msgid))==collections.Counter(pat.findall(v)),(name,i,e.msgid,v)
  if e.msgid_plural:
   if name=='django':forms={0:v,1:'Du har <span>%(app_count)s appar</span> i ditt förråd. Dela dem!'}
   else:
    plural={12:'%(sel)s av %(cnt)s valda',16:'Observera att du ligger %s timmar före servertiden.',17:'Observera att du ligger %s timmar efter servertiden.',51:'%s appar tillagda',63:'Laddar upp %s filer …'}
    forms={0:v,1:plural[i]}
   e.msgstr_plural=forms
  else:e.msgstr=v
 po.save(str(p/(dest+'.sv.po')))
 report[name]={'translated':len(entries),'plural':sum(bool(e.msgid_plural) for e in entries)}
(p/'structure-check.json').write_text(json.dumps(report,indent=2)+'\n')
print(report)
