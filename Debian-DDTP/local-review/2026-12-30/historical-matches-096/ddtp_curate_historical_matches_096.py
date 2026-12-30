#!/usr/bin/env python3
"""Review signed Forky drafts whose DDTP IDs currently lack active Forky membership."""
import hashlib
import html
import json
import re
import textwrap
import time
import urllib.request
from pathlib import Path
from ddtp_build_debian_fallback import INDEX, verify_indexes, descriptions
from ddtp_send_parallel import digest, validate
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

ROOT=Path(__file__).resolve().parent
TEXT={
 'golang-github-dunglas-go-urlpattern-dev':(
  335157,'Specifikationsenlig implementation av WHATWG:s URL Pattern Living Standard (bibliotek)',
  'go-urlpattern är en specifikationsenlig implementation av WHATWG:s URL Pattern Living Standard, skriven i Go.'),
 'librust-accesskit-atspi-common-dev':(
  335249,'AccessKit-infrastruktur för gränssnittstillgänglighet: kärnan i AT-SPI-översättningslagret – Rust-källkod',
  'Källkod för det Debian-anpassade Rust-paketet "accesskit_atspi_common"'),
 'librust-accesskit-unix-dev':(
  335250,'AccessKit-infrastruktur för gränssnittstillgänglighet: Linux-adapter – Rust-källkod',
  'Källkod för det Debian-anpassade Rust-paketet "accesskit_unix"'),
}

def main():
 verify_indexes()
 draft={r['package']:r for r in json.loads((ROOT/'DDTP-debian-fallback-076-utkast.json').read_text())}
 signed={}
 for file in ('Translation-en.xz','Translation-contrib-en.xz'):
  for md5,name,lines in descriptions(INDEX/file):
   if name in TEXT and lines and lines[0].startswith('Description-en: '):
    short=lines[0].split(': ',1)[1]
    long='\n'.join(lines[1:])
    if hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest()==md5:
     signed[name]=(md5,short,long)
 out=[]
 for name,(desc,short_sv,long_sv) in TEXT.items():
  md5,short,long=signed[name]
  assert md5==draft[name]['description_md5'] and short==draft[name]['original_short']
  assert not requires_scope_review(short,long) and not RISK.search(short+' '+long)
  time.sleep(2)
  with urllib.request.urlopen(f'https://ddtp.debian.org/ddt.cgi?package={name}',timeout=30) as f:
   listing=f.read().decode()
  assert re.search(r'ddt\.cgi\?desc_id='+str(desc)+r'\b',listing)
  time.sleep(2)
  with urllib.request.urlopen(f'https://ddtp.debian.org/ddt.cgi?desc_id={desc}',timeout=30) as f:
   page=f.read().decode()
  match=re.search(r'<pre>\s*Source:.*?Description: ([^\n]*)\n(.*?)\n</pre>',page,re.S)
  assert match
  live_short,live_long=[html.unescape(re.sub(r'<[^>]+>','',s)) for s in match.groups()]
  assert (live_short,live_long)==(short,long)
  candidate=textwrap.fill(long_sv,75,initial_indent=' ',subsequent_indent=' ',break_on_hyphens=False)
  row=dict(package=name,description_id=desc,description_md5=md5,
    popcon_rank=draft[name]['popcon_rank'],original_short=short,original_long=long,
    source_sha256=digest(short,long),candidate_short=short_sv,candidate_long=candidate,
    language_checked=True,second_pass_checked=True,live_source_checked=False,
    review_stage='local_historical_match',submission_hold='No active Forky membership on DDTP page',
    review_note='Compared signed Forky English and exact DDTP historical text; Swedish reviewed locally.')
  assert not structure_issues(long,candidate) and not issues(row)
  out.append(row)
 path=ROOT/'DDTP-historical-local-review-096.json'
 if path.exists(): raise FileExistsError(path)
 path.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 print('Locally reviewed historical matches:',len(out))
if __name__=='__main__':main()
