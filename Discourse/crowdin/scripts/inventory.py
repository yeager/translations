#!/usr/bin/env python3
"""Fetch a reproducible read-only inventory of Swedish Discourse Crowdin data."""
from __future__ import annotations

import concurrent.futures
import csv
import json
import os
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORIGINAL = ROOT / "original"
API = "https://discourse.api.crowdin.com/api/v2"
LIMIT = 500


def request(path: str) -> dict:
    token = os.environ.get("CROWDIN_TOKEN")
    if not token:
        raise RuntimeError("CROWDIN_TOKEN is not set")
    url = API + path
    for attempt in range(6):
        req = urllib.request.Request(
            url,
            headers={"Authorization": "Bearer " + token, "Accept": "application/json"},
        )
        try:
            with urllib.request.urlopen(req, timeout=45) as response:
                return json.load(response)
        except urllib.error.HTTPError as exc:
            if exc.code == 429 or 500 <= exc.code < 600:
                wait = min(int(exc.headers.get("Retry-After", "2")), 90)
                time.sleep(max(wait, 2 ** attempt))
                continue
            raise RuntimeError(f"Crowdin API HTTP {exc.code} for {path}") from None
    raise RuntimeError(f"Crowdin API retries exhausted for {path}")


def all_rows(path: str) -> tuple[list[dict], list[dict]]:
    rows: list[dict] = []
    pages: list[dict] = []
    offset = 0
    while True:
        page = request(f"{path}{'&' if '?' in path else '?'}limit={LIMIT}&offset={offset}")
        pages.append(page)
        data = page.get("data", [])
        rows.extend(item.get("data", item) for item in data)
        if len(data) < LIMIT:
            break
        offset += LIMIT
    return rows, pages


def save_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def project_data(project: dict) -> dict:
    project_id = project["id"]
    branches, branch_pages = all_rows(f"/projects/{project_id}/branches")
    files, file_pages = all_rows(f"/projects/{project_id}/files")
    progress = {}
    for branch in branches:
        _, pages = all_rows(
            f"/projects/{project_id}/branches/{branch['id']}/languages/progress"
        )
        rows = [item.get("data", item) for page in pages for item in page.get("data", [])]
        progress[str(branch["id"])] = rows
        save_json(
            ORIGINAL / "progress" / f"project-{project_id}-branch-{branch['id']}.json",
            {"project": project, "branch": branch, "pages": pages},
        )
    save_json(ORIGINAL / "branches" / f"project-{project_id}.json", branch_pages)
    save_json(ORIGINAL / "files" / f"project-{project_id}.json", file_pages)
    return {"project": project, "branches": branches, "files": files, "progress": progress}


def summarize(item: dict) -> list[dict]:
    project = item["project"]
    branch_rows = []
    for branch in item["branches"]:
        status = next(
            (row for row in item["progress"].get(str(branch["id"]), []) if row.get("languageId") == "sv"),
            None,
        )
        if status is None:
            branch_rows.append({"project": project, "branch": branch, "status": None})
            continue
        branch_file_ids = {
            f["id"] for f in item["files"] if f.get("branchId") == branch["id"]
        }
        branch_rows.append(
            {"project": project, "branch": branch, "status": status, "file_count": len(branch_file_ids)}
        )
    return branch_rows


def main() -> None:
    ORIGINAL.mkdir(parents=True, exist_ok=True)
    projects, pages = all_rows("/projects")
    save_json(ORIGINAL / "projects.json", pages)
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        rows = list(pool.map(project_data, projects))
    save_json(ORIGINAL / "project-snapshots.json", rows)
    branches = [record for row in rows for record in summarize(row)]
    inventory = {
        "retrieved_at": datetime.now(timezone.utc).isoformat(),
        "crowdin_api": API,
        "target_language": "sv",
        "project_count": len(projects),
        "branch_count": len(branches),
        "projects": [
            {
                "id": row["project"]["id"],
                "name": row["project"]["name"],
                "identifier": row["project"].get("identifier"),
                "source_language_id": row["project"].get("sourceLanguageId"),
                "target_language_ids": row["project"].get("targetLanguageIds", []),
                "files": [
                    {k: f.get(k) for k in ("id", "branchId", "name", "path", "type", "status")}
                    for f in row["files"]
                ],
            }
            for row in rows
        ],
        "branches": [],
    }
    for record in branches:
        project, branch, status = record["project"], record["branch"], record["status"]
        inventory["branches"].append(
            {
                "project_id": project["id"],
                "project": project["name"],
                "branch_id": branch["id"],
                "branch": branch["name"],
                "file_count": record.get("file_count", 0),
                "status": status,
            }
        )
    save_json(ROOT / "inventory.json", inventory)
    with (ROOT / "component-status.csv").open("w", encoding="utf-8", newline="") as stream:
        fields = [
            "project_id", "component", "branch_id", "branch", "file_count",
            "target_language_present", "translation_progress", "approval_progress",
            "words_total", "words_translated", "words_approved", "words_untranslated",
            "phrases_total", "phrases_translated", "phrases_approved", "phrases_untranslated",
            "qa_total", "qa_failed",
        ]
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for record in branches:
            project, branch, status = record["project"], record["branch"], record["status"]
            words = (status or {}).get("words", {})
            phrases = (status or {}).get("phrases", {})
            qa = (status or {}).get("qaChecksStatus", {})
            writer.writerow(
                {
                    "project_id": project["id"], "component": project["name"],
                    "branch_id": branch["id"], "branch": branch["name"],
                    "file_count": record.get("file_count", 0),
                    "target_language_present": status is not None,
                    "translation_progress": (status or {}).get("translationProgress", ""),
                    "approval_progress": (status or {}).get("approvalProgress", ""),
                    "words_total": words.get("total", 0),
                    "words_translated": words.get("translated", 0),
                    "words_approved": words.get("approved", 0),
                    "words_untranslated": words.get("total", 0) - words.get("translated", 0),
                    "phrases_total": phrases.get("total", 0),
                    "phrases_translated": phrases.get("translated", 0),
                    "phrases_approved": phrases.get("approved", 0),
                    "phrases_untranslated": phrases.get("total", 0) - phrases.get("translated", 0),
                    "qa_total": qa.get("total", 0), "qa_failed": qa.get("failed", 0),
                }
            )
    print(f"projects={len(projects)} branches={len(branches)} rows={ROOT / 'component-status.csv'}")


if __name__ == "__main__":
    main()
