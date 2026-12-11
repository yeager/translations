"""Apply reviewed Astro Marines translations to identical empty techtree entries."""
from __future__ import annotations

import concurrent.futures
import json
import time
from collections import defaultdict
from pathlib import Path

import requests

D = Path(__file__).parent
BASE = "https://rest.api.transifex.com/"
PROJECT = "o:megaglest:p:megaglest-mods-techtrees"
TOKEN_FILE = Path.home() / ".config/l10n/transifex.env"
TOKEN = next(line.split("=", 1)[1].strip() for line in TOKEN_FILE.read_text().splitlines() if line.startswith("TRANSIFEX_TOKEN="))
HEADERS = {"Authorization": f"Bearer {TOKEN}", "Accept": "application/vnd.api+json"}
BULK_HEADERS = {**HEADERS, "Content-Type": 'application/vnd.api+json;profile="bulk"'}

rows = json.loads((D / "live-rows.json").read_text())
proposals = json.loads((D / "proposal-astro-marines.json").read_text())
astro_blanks = [r for r in rows if r["resource"] == "astro_marines" and not r["translated"]]
pairs = {(r["key"], r["source_forms"].get("other")) for r in astro_blanks}
assert len(proposals) == len({source for _, source in pairs}) == 204
assert all(target.strip() for target in proposals.values())
candidates = [
    r for r in rows
    if not r["translated"] and (r["key"], r["source_forms"].get("other")) in pairs
]
assert len(astro_blanks) == 205 and len(candidates) == 3354
assert all(r["translation_id"] for r in candidates)
assert all(r["source_forms"].get("other") in proposals for r in candidates)


def get_all(endpoint: str, params: dict) -> list[dict]:
    url = BASE + endpoint
    result: list[dict] = []
    while url:
        response = requests.get(url, headers=HEADERS, params=params, timeout=60)
        response.raise_for_status()
        body = response.json()
        result.extend(body["data"])
        url = body.get("links", {}).get("next")
        params = {}
    return result


def live_resource(resource_id: str) -> list[dict]:
    return get_all("resource_translations", {"filter[resource]": resource_id, "filter[language]": "l:sv"})

# Read current API state again before mutating; do not overwrite new work.
resource_ids = sorted({r["resource_id"] for r in candidates})
live_by_resource: dict[str, list[dict]] = {}
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
    futures = {pool.submit(live_resource, rid): rid for rid in resource_ids}
    for future in concurrent.futures.as_completed(futures):
        live_by_resource[futures[future]] = future.result()
live = {t["id"]: t for group in live_by_resource.values() for t in group}
pending = []
for candidate in candidates:
    current = live.get(candidate["translation_id"])
    if current is None:
        raise RuntimeError(f"Translation disappeared: {candidate['translation_id']}")
    attrs = current["attributes"]
    expected = proposals[candidate["source_forms"]["other"]]
    actual = (attrs.get("strings") or {}).get("other")
    if attrs.get("reviewed") is True:
        raise RuntimeError(f"Refusing to touch reviewed row: {candidate['translation_id']}")
    if actual == expected:
        continue
    if actual:
        raise RuntimeError(f"Refusing to overwrite non-empty differing row: {candidate['translation_id']}")
    rel = current["relationships"]["resource_string"]["data"]["id"]
    assert rel == candidate["source_id"]
    pending.append(candidate)

by_resource: dict[str, list[dict]] = defaultdict(list)
for r in pending:
    by_resource[r["resource_id"]].append(r)

# Persist intent so an interrupted run can be resumed safely from live API state.
plan = [{"translation_id": r["translation_id"], "resource_id": r["resource_id"],
         "key": r["key"], "source": r["source_forms"]["other"],
         "target": proposals[r["source_forms"]["other"]]} for r in candidates]
(D / "apply-plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2) + "\n")


def patch_batch(batch: list[dict]) -> None:
    body = {"data": [
        {"id": r["translation_id"], "type": "resource_translations",
         "attributes": {"strings": {"other": proposals[r["source_forms"]["other"]]}}}
        for r in batch
    ]}
    response = requests.patch(BASE + "resource_translations", headers=BULK_HEADERS, json=body, timeout=90)
    if response.status_code in {429, 500, 502, 503, 504}:
        raise requests.HTTPError(f"Retryable Transifex error {response.status_code}", response=response)
    response.raise_for_status()

batches = [batch for group in by_resource.values() for start in range(0, len(group), 50) if (batch := group[start:start + 50])]
for index, batch in enumerate(batches, 1):
    for attempt in range(6):
        try:
            patch_batch(batch)
            break
        except requests.RequestException:
            if attempt == 5:
                raise
            time.sleep(min(2 ** attempt, 30))
    if index % 10 == 0 or index == len(batches):
        print(f"PATCH batch {index}/{len(batches)} ({sum(map(len, batches[:index]))}/{len(candidates)})", flush=True)

# Read back every candidate and verify exact form values before saving receipt.
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
    futures = {pool.submit(live_resource, rid): rid for rid in resource_ids}
    for future in concurrent.futures.as_completed(futures):
        live_by_resource[futures[future]] = future.result()
live = {t["id"]: t for group in live_by_resource.values() for t in group}
receipt = []
for candidate in candidates:
    tr = live[candidate["translation_id"]]
    actual = (tr["attributes"].get("strings") or {}).get("other")
    expected = proposals[candidate["source_forms"]["other"]]
    if actual != expected:
        raise RuntimeError(f"Readback mismatch for {candidate['translation_id']}: {actual!r} != {expected!r}")
    receipt.append({"translation_id": candidate["translation_id"], "key": candidate["key"],
                    "source": candidate["source_forms"]["other"], "target": actual,
                    "reviewed": tr["attributes"].get("reviewed")})
(D / "apply-receipt.json").write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"project": PROJECT, "verified_total": len(receipt), "newly_patched": len(pending), "resources": len(resource_ids),
                  "astro_marines_rows": len(astro_blanks), "batches": len(batches),
                  "readback_exact": True, "reviewed_flags": sum(x["reviewed"] is True for x in receipt)}, ensure_ascii=False))
