#!/usr/bin/env python3
"""Exact-source translation of nested NFFT3 list; separate local review only."""
import json
from pathlib import Path
from ddtp_correct_fallback_lists_001 import para
from ddtp_structure_gate import structure_issues
from ddtp_queue_correct_worker import sha
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'DDTP-fallback-structured-advisory-007.json'
NAME='libnfft3-double4'
SHORT='Bibliotek för icke-likformiga Fouriertransformer (dubbel precision)'
PARAGRAPHS=[
 para('NFFT3 är ett C-bibliotek för beräkning av snabba Fouriertransformer med ojämnt fördelade sampelpunkter samt besläktade transformer. Det implementerar följande:'),
 ' 1) Den snabba Fouriertransformen med ojämnt fördelade sampelpunkter (NFFT)\n  - den framåtriktade transformen (NFFT)\n  - den adjungerade transformen (adjoint NFFT)',
 ' 2) Generaliseringar av NFFT\n  - till godtyckliga noder i tids- och frekvensdomänerna (NNFFT)\n  - till sfären S^2 (NFSFT)\n  - till det hyperboliska korset (NSFFT)\n  - till reella data, det vill säga (ko)sinustransformer (NFCT, NFST)\n  - till rotationsgruppen (NFSOFT)',
 para('3) Generaliserade inverser baserade på iterativa metoder, till exempel CGNR och CGNE'),
 ' 4) Tillämpningar inom\n  - medicinsk bildbehandling\n       (i) magnetresonanstomografi\n      (ii) datortomografi\n  - summeringsmetoder\n       (i) snabb Gausstransform (FGT)\n      (ii) singulära kärnor\n     (iii) zonala kärnor\n  - polär FFT, diskret Radontransform och ridgelettransform',
 para('Paketet innehåller det delade biblioteket kompilerat med dubbel precision.'),
]
def build():
 row=next(r for r in json.loads(SOURCE.read_text()) if r['package']==NAME)
 long='\n .\n'.join(PARAGRAPHS)
 issues=structure_issues(row['original_long'],long)
 if issues:raise ValueError(issues)
 return dict(row,local_short=SHORT,local_paragraphs=PARAGRAPHS,candidate_short=SHORT,
             candidate_long=long,structured_candidate_long=long,
             structured_source_sha256=row['source_sha256'],structured_candidate_sha256=sha(SHORT,long),
             language_checked=True,second_pass_checked=False,advisory_only=True,
             provenance='manual exact-source nested-list comparison; independent review pending')
if __name__=='__main__':
 out=ROOT/'DDTP-fallback-structured-reviewed-nfft-001.json'
 out.write_text(json.dumps([build()],ensure_ascii=False,indent=2)+'\n')
 print(out,1)
