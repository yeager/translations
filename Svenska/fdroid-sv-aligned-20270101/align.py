from pathlib import Path
import copy,json,subprocess,polib
root=Path(__file__).resolve().parent
repo=Path.home()/'.cache/fdroid-activation-rebase-20261231/source'
base=root.parent/'fdroid-conditional-review-20261231'
page_changes=root.parent/'fdroid-pages-language-review-20261231/changes.json'
changes=json.loads(page_changes.read_text())
key=lambda e:(e.msgctxt,e.msgid,e.msgid_plural)
report={}
for name in ['docs','pages','posts']:
 source=subprocess.check_output(['git','-C',str(repo),'show',f'origin/master:po/_{name}.pot'],text=True)
 template=polib.pofile(source)
 candidate=polib.pofile(str(base/f'website-{name}.sv.po'))
 lookup={key(e):e for e in candidate if not e.obsolete}
 assert len(lookup)==len([e for e in candidate if not e.obsolete])
 out=polib.POFile();out.metadata=copy.deepcopy(candidate.metadata)
 applied=0
 for e in template:
  assert key(e) in lookup,(name,e.msgid[:100])
  old=lookup[key(e)]
  n=copy.deepcopy(e);n.msgstr=old.msgstr;n.msgstr_plural=dict(old.msgstr_plural)
  n.flags=[x for x in old.flags if x!='fuzzy']
  if name=='pages':
   for change in changes:
    if n.msgid==change['source']:
     assert n.msgstr in (change['before'],change['after']),(n.msgid[:60],n.msgstr)
     if n.msgstr!=change['after']:applied+=1
     n.msgstr=change['after']
  n.msgstr=n.msgstr.replace('appprojekt','app-projekt')
  n.msgstr_plural={k:v.replace('appprojekt','app-projekt') for k,v in n.msgstr_plural.items()}
  assert n.msgstr or n.msgstr_plural,(name,n.msgid[:100])
  out.append(n)
 out.save(root/f'website-{name}.sv.po')
 report[name]={'template_entries':len(template),'aligned_entries':len(out),'candidate_entries':len(candidate),'excluded_old_entries':len(set(lookup)-{key(e) for e in template}),'page_corrections_applied':applied}
(root/'alignment.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(report))
