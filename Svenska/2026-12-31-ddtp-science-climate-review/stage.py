import fcntl
import json
import time
from pathlib import Path
from ddtp_send_parallel import verify_description, dc
from ddtp_workbench_semantic_stage import ROOT, EVIDENCE, stage, source_held

root = Path(__file__).resolve().parent
rows = json.loads((root / "draft.json").read_text())
pending = {x["package"] for x in dc.DDTSSClient("sv").get_package_statuses()["pending_review"]}
eligible = []
for row in rows:
    if row["package"] in pending:
        print("Already pending:", row["package"], flush=True)
        continue
    description, published = verify_description(row, delay=2, with_publication=True)
    assert description == row["description_id"]
    if published:
        print("Already published:", row["package"], flush=True)
        continue
    eligible.append(row)
notes = {'python3-qmix': 'Compared English source and corrected Swedish scientific and product terminology.', 'python3-qpid-proton': 'Compared English source and corrected Swedish scientific and product terminology.', 'python3-rabbitair': 'Compared English source and corrected Swedish scientific and product terminology.', 'python3-rapt-ble': 'Compared English source and corrected Swedish scientific and product terminology.', 'python3-regenmaschine': 'Compared English source and corrected Swedish scientific and product terminology.', 'python3-renault-api': 'Compared English source and corrected Swedish scientific and product terminology.', 'python3-renson-endura-delta': 'Compared English source and corrected Swedish scientific and product terminology.'}
with (ROOT / ".ddtp-workbench-stage.lock").open("a") as lock:
    fcntl.flock(lock, fcntl.LOCK_EX)
    existing = {x["package"] for x in json.loads(EVIDENCE.read_text())}
    eligible = [r for r in eligible if r["package"] not in existing and not source_held(r)]
    stage([(r, dict(manual_note=notes[r["package"]], compared_at=time.time())) for r in eligible])
print("Staged", len(eligible), "source-compared revisions")
