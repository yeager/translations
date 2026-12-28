import json,pathlib,copy,re
from lxml import etree as E
import yaml,polib
D=pathlib.Path(__file__).parent
def catalog(f, translations=None):
 fmt=f.suffix
 vals={}
 def take(key,s):
  if not isinstance(s,str) or not s.strip():return s
  vals[key]=s
  return translations.get(s,'') if translations is not None else s
 if fmt=='.json':
  obj=json.loads(f.read_text())
  def walk(x,p=()):
   if isinstance(x,dict):
    if 'message' in x and isinstance(x['message'],str):
     y=copy.deepcopy(x);y['message']=take(repr(p),x['message']);return y
    if 'defaultMessage' in x and isinstance(x['defaultMessage'],str):
     y=copy.deepcopy(x);y['defaultMessage']=take(repr(p),x['defaultMessage']);return y
    return {k:(v if k in ('$schema','description','translation_version') else walk(v,p+(k,))) for k,v in x.items()}
   if isinstance(x,list):return [walk(v,p+(i,)) for i,v in enumerate(x)]
   return take(repr(p),x) if isinstance(x,str) else x
  out=walk(obj)
  render=lambda:json.dumps(out,ensure_ascii=False,indent=2)+'\n'
 elif fmt in ('.yml','.yaml'):
  obj=yaml.safe_load(f.read_text())
  if not isinstance(obj,dict) or 'translations' not in obj:raise ValueError('unsupported YAML')
  out=copy.deepcopy(obj);out['locale']='sv'
  out['translations']={k:take(k,k) for k in obj['translations']}
  render=lambda:yaml.safe_dump(out,allow_unicode=True,sort_keys=False)
 elif fmt in ('.po','.pot'):
  obj=polib.pofile(str(f));out=copy.deepcopy(obj)
  out.metadata.update({'Language':'sv','Language-Team':'Swedish','Plural-Forms':'nplurals=2; plural=(n != 1);','Content-Type':'text/plain; charset=UTF-8'})
  for i,e in enumerate(out):
   if e.obsolete:continue
   if e.msgid_plural:
    e.msgstr_plural={0:take(str(i)+':0',e.msgid),1:take(str(i)+':1',e.msgid_plural)}
   else:e.msgstr=take(str(i),e.msgid)
   e.flags=list(dict.fromkeys([x for x in e.flags if x!='fuzzy']+(['fuzzy'] if translations is not None else [])))
  render=lambda:str(out)
 elif fmt=='.ts':
  out=E.parse(str(f));out.getroot().set('language','sv');out.getroot().set('sourcelanguage','en')
  for i,m in enumerate(out.xpath('//message')):
   src=m.findtext('source') or ''
   tr=m.find('translation')
   if tr is None:tr=E.SubElement(m,'translation')
   if tr.get('type') in ('vanished','obsolete'):continue
   tr.clear()
   if m.get('numerus')=='yes':
    for n in range(2):E.SubElement(tr,'numerusform').text=take(str(i)+':'+str(n),src)
   else:tr.text=take(str(i),src)
  render=lambda:E.tostring(out,encoding='utf-8',xml_declaration=True,doctype='<!DOCTYPE TS>').decode()
 elif fmt=='.xml':
  out=E.parse(str(f))
  for i,e in enumerate(out.getroot()):
   if e.get('translatable')=='false':continue
   if e.tag=='string' and len(e)==0:e.text=take(str(i),e.text or '')
   elif e.tag in ('plurals','string-array'):
    for j,item in enumerate(e):
     if len(item)==0:item.text=take(str(i)+':'+str(j),item.text or '')
  render=lambda:E.tostring(out,encoding='utf-8',xml_declaration=True).decode()
 else:raise ValueError(fmt)
 return vals,render
if __name__=='__main__':
 total=0;unique=set()
 for f in D.glob('sources/*/*/source.*'):
  v,_=catalog(f);total+=len(v);unique.update(v.values())
  print(f.parent.parent.name,f.parent.name,len(v))
 print('TOTAL',total,'unique',len(unique))
