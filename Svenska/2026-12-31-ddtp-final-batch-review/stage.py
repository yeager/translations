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
notes = {'python3-unifi-discovery': 'Compared supplied package descriptions and corrected Swedish terminology while preserving identifiers and caveats.', 'ragout-examples': 'Compared supplied package descriptions and corrected Swedish terminology while preserving identifiers and caveats.', 'sibelia-examples': 'Compared supplied package descriptions and corrected Swedish terminology while preserving identifiers and caveats.', 'sideretro': 'Compared supplied package descriptions and corrected Swedish terminology while preserving identifiers and caveats.', 'vt-examples': 'Compared supplied package descriptions and corrected Swedish terminology while preserving identifiers and caveats.', 'wtdbg2-examples': 'Compared supplied package descriptions and corrected Swedish terminology while preserving identifiers and caveats.'}
with (ROOT / ".ddtp-workbench-stage.lock").open("a") as lock:
    fcntl.flock(lock, fcntl.LOCK_EX)
    existing = {x["package"] for x in json.loads(EVIDENCE.read_text())}
    eligible = [r for r in eligible if r["package"] not in existing and not source_held(r)]
    stage([(r, dict(manual_note=notes[r["package"]], compared_at=time.time())) for r in eligible])
print("Staged", len(eligible), "source-compared revisions")
