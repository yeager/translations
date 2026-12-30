#!/usr/bin/env python3
"""Prepare a source-compared correction for the published Xinerama description."""
import json
import textwrap
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

ROOT=Path(__file__).resolve().parent
NOTES={'libxinerama1':'Compared X protocol extension, monitor layout, X.Org and repository URLs.'}

def main():
 records, rows=current_submitted_index(ROOT)
 old=rows['libxinerama1']
 assert records['libxinerama1']['status']=='saved_verified'
 assert sha(old['original_short'],old['original_long'])==old['source_sha256']
 paras=[
  'libXinerama tillhandahåller ett klientgränssnitt för X Window System till XINERAMA-tillägget till X-protokollet.',
  'Xinerama (även kallat panoramiX) gör det möjligt att behandla flera skärmar som är anslutna till en enda bildskärm som en enhet och ger skrivbordsprogram en bättre bild av bildskärmarnas placering.',
  'Mer information om X.Org finns på: <URL:http://www.X.org>',
  'Denna modul finns på git://anongit.freedesktop.org/git/xorg/lib/libXinerama']
 long='\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',
                    break_long_words=False,break_on_hyphens=False) for p in paras)
 row=dict(old,candidate_short='X11-bibliotek för Xinerama-tillägget',candidate_long=long,
          previous_sha256=candidate_sha(old),review_note=NOTES['libxinerama1'])
 validate(row)
 assert not structure_issues(row['original_long'],long) and not issues(row)
 proof=dict(package=row['package'],source_sha256=row['source_sha256'],
            previous_candidate_sha256=candidate_sha(old),candidate_sha256=candidate_sha(row),
            method='local_assistant_source_comparison',note=row['review_note'])
 for filename,value in [('DDTP-xinerama-public-corrections.json',[row]),
                        ('DDTP-xinerama-public-correction-evidence.json',[proof])]:
  path=ROOT/filename
  if path.exists(): raise ValueError('Refusing to overwrite '+filename)
  path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':main()
