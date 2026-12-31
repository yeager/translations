#!/usr/bin/env python3
"""Correct offline drafts after comparing signed English descriptions."""
import json,re,textwrap
from ddtp_offline_review import connect,ROOT,sha,candidate_sha,structure_issues,triage
from ddtp_autonomous_intake import write_json
REVIEWS={
 'libgit2-1.9':('Git-bibliotek på låg nivå',[
  'libgit2 är en portabel implementation i ren C av kärnmetoderna i det distribuerade versionskontrollsystemet Git. De tillhandahålls i ett återanropssäkert bibliotek som kan länkas in och har ett stabilt API.'
 ],'Corrected low-level, re-entrant and API terminology.'),
 'qml6-module-org-kde-kquickcontrols':('Integrering av QML och KDE-ramverken – kquickcontrols',[
  'Denna import innehåller KDE-tillägg som visuellt liknar Qt Quick Controls.'
 ],'Preserved QML and Qt Quick Controls names.'),
 'g++':('GNU C++-kompilator',[
  'Detta är GNU C++-kompilatorn, en förhållandevis portabel optimerande kompilator för C++.',
  'Detta är ett beroendepaket som tillhandahåller standardkompilatorn GNU C++.'
 ],'Corrected compiler compound and agreement.'),
 'libktextaddons-data':('KDE-tillägg för texthantering – datafiler',[
  'KTextAddons är en samling bibliotek med texttillägg som utvecklas av KDE-gemenskapen.',
  'Dessa bibliotek erbjuder bland annat automatisk korrigering, textuppläsning, grammatikkontroll, textöversättning och stöd för uttryckssymboler.',
  'Detta paket tillhandahåller de datafiler som KTextAddons behöver.'
 ],'Corrected compounds and preserved the feature list.'),
 'libgfortran5':('Körbibliotek för GNU Fortran-program',[
  'Bibliotek som behövs för GNU Fortran-program som har länkats mot det delade biblioteket.'
 ],'Translated runtime and clarified the linking relationship.'),
 'libkpim6pimcommonakonadi6':('Gemensamt bibliotek för KDE PIM Akonadi',[
  'Detta bibliotek tillhandahåller gemensamma delar som används av olika KDE PIM Akonadi-komponenter.',
  'Detta paket innehåller de delade biblioteken.'
 ],'Preserved KDE PIM Akonadi and corrected compounds.')
}

def main():
 db=connect(); changed=[]
 with db:
  for name,(short,paras,note) in REVIEWS.items():
   row=db.execute("SELECT source,candidate,release,item FROM jobs WHERE package=? AND status IN ('model_pending','needs_check','qa_pending','local_compared','assistant_compared') ORDER BY rank LIMIT 1",(name,)).fetchone()
   if not row:continue
   source,old,release,raw=row;r=json.loads(raw)
   assert sha(r['original_short'],r['original_long'])==source
   assert len(re.split(r'\n[ \t]*\.[ \t]*\n',r['original_long'].strip()))==len(paras)
   long='\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',
       break_long_words=False,break_on_hyphens=False) for p in paras)
   r.update(candidate_short=short,candidate_long=long,local_source_comparison_note=note,
            advisory_only=True,language_checked=False,second_pass_checked=False)
   new=candidate_sha(r)
   if new==old or structure_issues(r['original_long'],long):raise ValueError(name)
   flags=triage(r)['issues']
   if flags:raise ValueError((name,flags))
   db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=?",(name,source,old))
   db.execute('INSERT OR IGNORE INTO jobs(package,source,candidate,rank,release,item,status) VALUES(?,?,?,?,?,?,?)',
      (name,source,new,r['popcon_rank'],release,json.dumps(r,ensure_ascii=False),'qa_pending'))
   changed.append(dict(package=name,source_sha256=source,previous_candidate_sha256=old,
                       candidate_sha256=new,note=note))
 write_json(ROOT/'DDTP-offline-priority-corrections-013.json',changed)
 print('Corrected',len(changed),'local drafts')
if __name__=='__main__':main()
