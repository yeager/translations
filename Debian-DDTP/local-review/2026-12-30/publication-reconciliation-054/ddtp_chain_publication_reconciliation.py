#!/usr/bin/env python3
"""Separate live DDTSS publication evidence from signed archive availability."""
import json
import time
from collections import Counter
from pathlib import Path
from ddtp_autonomous_intake import write_json

ROOT=Path(__file__).resolve().parent

def reconcile(signed, audit):
    statuses={}
    for row in signed['rows']:
        key=tuple(row.get(k) for k in ('package','source_sha256','candidate_sha256'))
        if all(key):
            statuses[key]=row['status']
    keys={tuple(k) for k in audit.get('verified_keys',[])
          if isinstance(k,list) and len(k)==3 and all(isinstance(v,str) and v for v in k)}
    counts=Counter(statuses.get(k,'not_in_signed_audit') for k in keys)
    return dict(ordered_live_public_exact=len(keys),
        signed_exact_after_ordered_live=counts['signed_exact'],
        signed_no_swedish=counts['signed_no_swedish'],
        signed_other_translation=counts['signed_other_translation'],
        source_not_in_signed_english=counts['source_not_in_signed_english'],
        not_in_signed_audit=counts['not_in_signed_audit'],
        other_statuses={k:v for k,v in counts.items() if k not in (
            'signed_exact','signed_no_swedish','signed_other_translation',
            'source_not_in_signed_english','not_in_signed_audit')})

def main():
    signed=json.loads((ROOT/'DDTP-signed-exact-publication.json').read_text())
    audit=json.loads((ROOT/'DDTP-assistant-chain-audit.json').read_text())
    result=reconcile(signed,audit)
    result.update(checked_at=time.time(),release_sha256=signed['release_sha256'],
        scope='Exact ordered live-public revisions compared with the signed Forky index. Live receipts do not imply signed archive inclusion.')
    write_json(ROOT/'DDTP-chain-publication-reconciliation.json',result)
    print(json.dumps(result,ensure_ascii=False))

if __name__=='__main__':main()
