#!/usr/bin/env python3
"""Read-only comparison of selected existing DDTP Swedish descriptions."""
import hashlib
import html
import json
import re
import time
import urllib.request
from pathlib import Path
from ddtp_offline_review import connect
from ddtp_send_parallel import normalized

REVIEW = {
 'libgarcon-gtk3-1-0': (251733, 'The Swedish preserves the freedesktop menu specification and GTK 3 support library.'),
 'python3-debianbts': (234220, 'The Swedish preserves the module, SOAP interface and native Python return types.'),
 'gnome-themes-extra-data': (293554, 'The Swedish preserves the GTK 2 files, GTK 3 equivalent, dark variant and Appearance settings.'),
}

def main():
 db=connect()
 out=Path('DDTP-live-existing-audit-002.json')
 rows=[]
 for package,(desc,note) in REVIEW.items():
  row=db.execute("SELECT item FROM jobs WHERE package=? AND status IN ('needs_check','assistant_compared','model_pending') ORDER BY rank LIMIT 1",(package,)).fetchone()
  if not row:
   raise RuntimeError('Missing current job: '+package)
  item=json.loads(row[0])
  time.sleep(8)
  url=f'https://ddtp.debian.org/ddt.cgi?desc_id={desc}&language=sv'
  with urllib.request.urlopen(url,timeout=30) as response:
   body=response.read().decode('utf-8')
  source=re.search(r'<pre>\s*Source:.*?Description: ([^\n]*)\n(.*?)\n</pre>',body,re.S)
  if not source:
   raise RuntimeError('Missing source: '+package)
  short_source,long_source=(html.unescape(re.sub(r'<[^>]+>', '', part)) for part in source.groups())
  if normalized(short_source)!=normalized(item['original_short']) or normalized(long_source)!=normalized(item['original_long']):
   raise RuntimeError('Source mismatch: '+package)
  m=re.search(r'<pre>\s*Description-sv: ([\s\S]*?)\n</pre>',body)
  if not m:raise RuntimeError('Missing Swedish text: '+package)
  lines=html.unescape(m.group(1)).splitlines()
  short=lines[0]
  long='\n'.join(line[1:] if line.startswith(' ') else line for line in lines[1:])
  rows.append(dict(package=package,description_id=desc,source_sha256=item['source_sha256'],
    original_short=item['original_short'],original_long=item['original_long'],
    live_short=short,live_long=long,url=url,checked_at=time.time(),
    review_method='assistant_source_comparison',review_note=note,
    independent_approval=False,signed_publication_verified=False))
  print(package,'read and source matched',flush=True)
 tmp=out.with_suffix('.tmp')
 tmp.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 tmp.replace(out)

if __name__=='__main__':main()
