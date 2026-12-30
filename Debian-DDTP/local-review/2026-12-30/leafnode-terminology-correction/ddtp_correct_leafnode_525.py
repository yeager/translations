"""Refine the Swedish rendering of NNTP leaf sites."""
import fcntl,json,time
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_package_flags import flag
from ddtp_queue_correct_worker import candidate_sha
from ddtp_source_comparisons_446 import wrap
root=Path(__file__).resolve().parent
with (root/'.ddtp-workbench-stage.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 e=next(r for r in json.loads(s.EVIDENCE.read_text()) if r['package']=='leafnode')
 old=next(r for r in json.loads((root/e['batch']).read_text()) if r['package']=='leafnode')
 assert candidate_sha(old)==e['candidate_sha256']
 row=dict(old)
 row['candidate_short']='NNTP-server för små installationer'
 row['candidate_long']='\n .\n'.join(map(wrap,[
 'Leafnode är en nyhetsserver som passar små installationer med begränsad bandbredd och bara några få användare (så kallade leaf-installationer). Den håller reda på vilka grupper som läses och hämtar bara artiklar i dessa grupper. Leafnode har utformats för att inte kräva underhåll och för att vara enkelt att installera.',
 'Perl krävs för att använda vissa valfria funktioner i paketet för att hantera diskussionsgrupper med mycket låg trafik.']))
 flag('leafnode','manual_hold','Correct site terminology',old['source_sha256'],candidate_sha(old))
 s.stage([(row,dict(manual_note='Refined NNTP site terminology against source.',compared_at=time.time()))])
