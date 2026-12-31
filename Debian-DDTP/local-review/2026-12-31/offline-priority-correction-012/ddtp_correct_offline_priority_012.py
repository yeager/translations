#!/usr/bin/env python3
"""Correct high-priority offline drafts against their signed English source."""
import json,re,textwrap
from ddtp_offline_review import connect,ROOT,sha,candidate_sha,structure_issues,triage
from ddtp_autonomous_intake import write_json
REVIEWS={
 'libisl23':('Hanterar mängder och relationer av heltalspunkter med linjära villkor',[
  'isl är ett bibliotek för att hantera mängder och relationer av heltalspunkter begränsade av linjära villkor. Operationer på mängder omfattar snitt, union, mängddifferens, kontroll av tomhet, konvext hölje, (heltaligt) affint hölje, heltalsprojektion och beräkning av lexikografiskt minimum med parametrisk heltalsprogrammering. Det innehåller också en ILP-lösare baserad på generaliserad basreduktion.',
  'Detta paket innehåller biblioteket för körning.'
 ],'Corrected integer programming terminology and shortened the title.'),
 'libigdgmm12':('Intel Graphics Memory Management Library – delat bibliotek',[
  'Intel Graphics Memory Management Library tillhandahåller enhetsspecifik hantering och buffertadministration för Intel Graphics Compute Runtime för OpenCL och Intel Media Driver för VAAPI.',
  'Detta bibliotek är bara användbart för Broadwell och nyare processorer.',
  'Detta paket innehåller det delade biblioteket.'
 ],'Clarified device and buffer management and preserved product names.'),
 'libkf6kcmutils-data':('Extra API:er för att skriva KConfig-moduler',[
  'KCMUtils tillhandahåller olika klasser för att arbeta med KCModules. KCModules kan skapas med ramverket KConfigWidgets.',
  'Detta paket innehåller datafilerna.'
 ],'Corrected API and framework compounds.'),
 'gir1.2-handy-1':('GObject-introspektionsfiler för libhandy',[
  'libhandy tillhandahåller GTK-widgetar och GObjects för att underlätta utveckling av program för mobiltelefoner.',
  'Detta paket innehåller GObject-introspektionsdata i binärt typelib-format.'
 ],'Corrected introspection and typelib terminology.'),
 'liblayershellqtinterface6':('Bibliotek för Wayland-protokollet wl-layer-shell – körbibliotek',[
  'En Qt-komponent som gör det möjligt för program att använda Waylands wl-layer-shell-protokoll.',
  'Detta paket innehåller biblioteket.'
 ],'Preserved the protocol identifier and corrected the runtime wording.'),
 'libkf6kcmutils-bin':('Körfiler för kcmutils',[
  'KCMUtils tillhandahåller olika klasser för att arbeta med KCModules. KCModules kan skapas med ramverket KConfigWidgets.',
  'Innehåller körfiler för kcmutils.'
 ],'Corrected runtime file and framework terminology.')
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
 write_json(ROOT/'DDTP-offline-priority-corrections-012.json',changed)
 print('Corrected',len(changed),'local drafts')
if __name__=='__main__':main()
