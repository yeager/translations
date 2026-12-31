#!/usr/bin/env python3
"""Correct flagged or locally compared drafts against signed English sources."""
import json,re,textwrap
from ddtp_offline_review import connect,ROOT,sha,candidate_sha,structure_issues,triage
from ddtp_autonomous_intake import write_json
REVIEWS={
 'git-cvs':('Snabbt, skalbart, distribuerat versionshanteringssystem (CVS-interoperabilitet)',[
  'Git är ett populärt versionshanteringssystem som är utformat för att hantera mycket stora projekt snabbt och effektivt. Det används av många välkända projekt med öppen källkod, framför allt Linuxkärnan.',
  'Git hör till de distribuerade verktygen för källkodshantering. Varje arbetskatalog i Git är ett fullvärdigt arkiv med fullständiga möjligheter att spåra revisioner, oberoende av nätverksåtkomst eller en central server.',
  'Detta paket innehåller verktygen git cvsimport, cvsexportcommit och cvsserver. De gör det möjligt för Git att läsa från och skriva till CVS-arkiv och att ge åtkomst till Git-arkiv via CVS-protokollet.',
  'Verktyget git cvsimport kan importera stegvis från ett arkiv som utvecklas aktivt och bara kräver fjärråtkomst via CVS-protokollet. I många situationer leder importen tyvärr till felaktiga resultat. För tillförlitliga engångsimporter kan cvs2git från paketet cvs2svn eller parsecvs passa bättre.'
 ],'Corrected repository terminology and the meaning of one-shot imports.'),
 'r-cran-segmented':('Skattning av regressionsmodeller med brytpunkter eller förändringspunkter (eventuellt med slumpmässiga effekter)',[
  'Anpassning av regressionsmodeller där en eller flera kovariater, utöver eventuella linjära termer, har segmenterade (det vill säga styckvis linjära med knäckta linjer) eller stegvisa (det vill säga styckvis konstanta) effekter. Flera brytpunkter för samma variabel är tillåtna. Skattningsmetoden diskuteras i Muggeo (2003, <doi:10.1002/sim.1545>) och illustreras i Muggeo (2008, <https://www.r-project.org/doc/Rnews/Rnews_2008-1.pdf>). En metod för hypotestestning presenteras i Muggeo (2016, <doi:10.1080/00949655.2016.1149855>), och intervallskattning för brytpunkten diskuteras i Muggeo (2017, <doi:10.1111/anzs.12200>). Segmenterade blandade modeller, det vill säga slumpmässiga effekter i förändringspunkten, diskuteras i Muggeo (2014, <doi:10.1177/1471082X13504721>). Skattning av styckvis konstanta samband och förändringspunkter (modeller med medelvärdesskiften) diskuteras i Fasola et al. (2018, <doi:10.1007/s00180-017-0740-4>).'
 ],'Corrected statistical terminology and retained all references.')
}

def main():
 db=connect(); changed=[]
 with db:
  for name,(short,paras,note) in REVIEWS.items():
   row=db.execute("SELECT source,candidate,release,item FROM jobs WHERE package=? AND status IN ('model_pending','needs_check','qa_pending','local_compared') ORDER BY rank LIMIT 1",(name,)).fetchone()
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
 write_json(ROOT/'DDTP-offline-priority-corrections-007.json',changed)
 print('Corrected',len(changed),'local drafts')
if __name__=='__main__':main()
