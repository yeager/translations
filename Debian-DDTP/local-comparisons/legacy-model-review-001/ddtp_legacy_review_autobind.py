#!/usr/bin/env python3
"""Bind completed independent legacy reviews locally, without DDTSS writes."""
import fcntl
import json
import re
import time
from pathlib import Path

from ddtp_legacy_review_batch import ROOT, bind, digest


def main():
    with (ROOT/'.ddtp-legacy-autobind.lock').open('a') as lock:
        try: fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError: return
        log=ROOT/'DDTP-legacy-autobind-receipts.jsonl'
        done=set()
        if log.exists():
            for line in log.read_text().splitlines():
                try: done.add(tuple(json.loads(line)['identity']))
                except (ValueError, KeyError, TypeError): continue
        for batch in sorted(ROOT.glob('DDTP-legacy-independent-*.json')):
            match=re.fullmatch(r'DDTP-legacy-independent-(\d{3})\.json',batch.name)
            if not match: continue
            human=ROOT/f'malin-independent-legacy-{match[1]}.json'
            review=(human if human.is_file() else
                    ROOT/f'model-local-legacy-{match[1]}.json')
            qa=batch.with_name(batch.stem+'-alla-granskningar.json')
            manifest=batch.with_suffix('.manifest.json')
            if not all(p.is_file() for p in (review,qa,manifest)): continue
            identity=(digest(batch),digest(qa),digest(manifest),digest(review))
            if identity in done: continue
            try: count=bind(batch,review,apply=True)
            except (OSError,ValueError,KeyError,TypeError) as exc:
                print(batch.name,'deferred:',str(exc)[:160],flush=True)
                continue
            with log.open('a') as stream:
                stream.write(json.dumps(dict(batch=batch.name,identity=identity,
                    bound=count,timestamp=time.time()))+'\n')
            done.add(identity)
            print(batch.name,'locally bound or held',count,flush=True)
            break  # Bound archive and source-verification work per invocation.


if __name__ == '__main__': main()
