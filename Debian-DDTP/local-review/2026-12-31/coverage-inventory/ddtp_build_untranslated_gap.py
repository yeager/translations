#!/usr/bin/env python3
"""Build a source-only advisory batch for descriptions without Swedish candidates."""
import hashlib,json,re
from pathlib import Path
from ddtp_build_debian_fallback import ROOT,INDEX,descriptions,verify_indexes
from ddtp_autonomous_intake import write_json

def main():
    verify_indexes()
    inv=json.loads((ROOT/'DDTP-coverage-inventory.json').read_text())
    wanted={r['description_md5']:r for r in inv['without_swedish_candidate']}
    result={}
    for file in ('Translation-en.xz','Translation-contrib-en.xz'):
        for md5,name,lines in descriptions(INDEX/file):
            if md5 not in wanted or not lines[0].startswith('Description-en: '):continue
            short=lines[0].split(': ',1)[1]
            long='\n'.join(lines[1:])
            if hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest()!=md5:continue
            target=wanted[md5]
            if name!=target['package']:continue
            paragraphs=[re.sub(r'\s+',' ',p).strip() for p in re.split(r'\n[ \t]*\.[ \t]*\n',long)]
            result[md5]=dict(package=name,description_md5=md5,popcon_rank=target['popcon_rank'],
                original_short=short,original_paragraphs=paragraphs,
                provenance='signed Debian Forky English index',language_checked=False,
                second_pass_checked=False,live_source_checked=False)
    rows=sorted(result.values(),key=lambda r:(r['popcon_rank'] or 2**31,r['package']))
    path=ROOT/'DDTP-untranslated-gap-001.json'
    if path.exists():raise RuntimeError('Output exists; preserve prior batch')
    write_json(path,rows)
    print('Source-only gap batch:',len(rows),'unmatched:',len(wanted)-len(rows))

if __name__=='__main__':main()
