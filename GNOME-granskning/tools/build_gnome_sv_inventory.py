#!/usr/bin/env python3
"""Build a self-contained, sortable GNOME Swedish translation inventory."""

from __future__ import annotations

from datetime import datetime, timezone
from copy import deepcopy
from functools import lru_cache
from html import escape
import fcntl
import json
import os
from pathlib import Path
import re
from urllib.request import urlopen

from bs4 import BeautifulSoup
import polib


BASE = "https://l10n.gnome.org"
SOURCES = {
    "Gränssnitt": f"{BASE}/languages/sv/all/ui/",
    "Dokumentation": f"{BASE}/languages/sv/all/doc/",
}
_SCRIPT_DIR = Path(__file__).resolve().parent
_REPO_REVIEW_ROOT = _SCRIPT_DIR.parent if (_SCRIPT_DIR.parent / "index.json").exists() else Path(__file__).resolve().parents[1] / "translations" / "GNOME-granskning"
REVIEW_ROOT = Path(os.environ.get("GNOME_REVIEW_ROOT", _REPO_REVIEW_ROOT)).expanduser()
OUTPUT = REVIEW_ROOT / "gnome-sv-inventory.html"
MARKDOWN_OUTPUT = REVIEW_ROOT / "gnome-sv-inventory.md"
REVIEW_INDEX = REVIEW_ROOT / "index.json"
CACHE_PATH = REVIEW_ROOT / "inventory-source-cache.json"
SUPPORTED_BRANCHES = {"main", "master", "gnome-51"}


def number(text: str) -> int:
    return int("".join(character for character in text if character.isdigit()) or "0")


@lru_cache(maxsize=2048)
def cached_po(path: str) -> polib.POFile:
    """Parse each reviewed PO/POT once while rendering the large inventory."""
    return polib.pofile(path, encoding="utf-8")


def is_supported_branch(branch: str, module: str = "") -> bool:
    """Include current development, GNOME 51, and reviewed GIMP 3.2 catalogs."""
    branch = branch.strip().casefold()
    return branch in SUPPORTED_BRANCHES or (module.strip().casefold() == "gimp" and branch == "gimp-3-2")


def parse_catalogs(kind: str, url: str) -> list[dict[str, object]]:
    with urlopen(url, timeout=60) as response:
        soup = BeautifulSoup(response.read(), "html.parser")
    catalogs: list[dict[str, object]] = []
    category = "Övrigt"
    for row in soup.select("#stats-table tbody tr"):
        if "subheader" in row.get("class", []):
            category = row.get_text(" ", strip=True)
            continue
        cells = row.find_all("td", recursive=False)
        if len(cells) < 3:
            continue
        link = cells[0].find("a", href=True)
        if not link:
            continue
        branch = cells[1].get_text(" ", strip=True)
        module = link.get_text(" ", strip=True)
        if not is_supported_branch(branch, module):
            continue
        stats = cells[2]
        translated = number(" ".join(element.get_text(" ", strip=True) for element in stats.select(".translated")))
        fuzzy = number(" ".join(element.get_text(" ", strip=True) for element in stats.select(".fuzzy")))
        untranslated = number(" ".join(element.get_text(" ", strip=True) for element in stats.select(".untranslated")))
        total = translated + fuzzy + untranslated
        percent = (translated / total * 100) if total else 100.0
        status = "Klar" if fuzzy == untranslated == 0 else "Behöver arbete"
        catalogs.append({
            "kind": kind,
            "category": category,
            "module": module,
            "branch": branch,
            "translated": translated,
            "fuzzy": fuzzy,
            "untranslated": untranslated,
            "total": total,
            "percent": percent,
            "status": status,
            "url": BASE + link["href"],
        })
    return catalogs


def load_fresh_inventory_cache() -> list[dict[str, object]] | None:
    """Reuse the complete GNOME inventory snapshot for the current UTC day."""
    try:
        cached = json.loads(CACHE_PATH.read_text(encoding="utf-8"))
        fetched_at = datetime.fromisoformat(cached["fetched_at"])
        if fetched_at.tzinfo is None:
            fetched_at = fetched_at.replace(tzinfo=timezone.utc)
        # Fetch the complete UI + documentation inventory no more than once
        # per UTC calendar day. A 24-hour TTL can accidentally skip an update
        # after midnight when yesterday's snapshot was fetched late in the day.
        if fetched_at.astimezone(timezone.utc).date() != datetime.now(timezone.utc).date():
            return None
        catalogs = cached.get("catalogs")
        return catalogs if isinstance(catalogs, list) and catalogs else None
    except (OSError, ValueError, KeyError, TypeError):
        return None


def save_inventory_cache(catalogs: list[dict[str, object]]) -> None:
    payload = {
        "fetched_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "source": f"{BASE}/languages/sv/",
        "branches": sorted(SUPPORTED_BRANCHES),
        "catalogs": catalogs,
    }
    atomic_write(CACHE_PATH, json.dumps(payload, ensure_ascii=False, indent=2) + "\n")


def format_timestamp(value: str) -> str:
    """Format the source inventory timestamp, not the report build time."""
    try:
        fetched_at = datetime.fromisoformat(value)
        if fetched_at.tzinfo is None:
            fetched_at = fetched_at.replace(tzinfo=timezone.utc)
        return fetched_at.astimezone(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    except (TypeError, ValueError):
        return "okänd tid"


def load_tm_coverage_summary() -> tuple[int, int, str, str, str]:
    """Read the newest dated GNOME TM coverage report."""
    coverage_files = sorted(REVIEW_ROOT.glob("GNOME-TM-coverage-????-??-??.json"))
    if not coverage_files:
        return 0, 0, "", "", ""
    coverage_path = coverage_files[-1]
    try:
        coverage = json.loads(coverage_path.read_text(encoding="utf-8"))
        return (
            int(coverage["approved_catalogs"]),
            int(coverage["in_progress_catalogs"]),
            coverage_path.name,
            str(coverage.get("catalog_coverage_snapshot_as_of", "okänt datum")),
            str(coverage.get("tmx_totals_updated_on", "okänt datum")),
        )
    except (OSError, ValueError, KeyError, TypeError):
        return 0, 0, coverage_path.name, "okänt datum", "okänt datum"


def cell(value: object, key: str) -> str:
    return f'<td data-sort="{escape(str(value))}" data-key="{key}">{escape(str(value))}</td>'


def load_reviews() -> dict[tuple[str, str, str, str], dict[str, str]]:
    if not REVIEW_INDEX.exists():
        return {}
    data = json.loads(REVIEW_INDEX.read_text(encoding="utf-8"))
    # A catalog can have a stale duplicate entry under its display name and a
    # newer entry under its Damned Lies slug. Resolve those by URL so the
    # newest review state wins and a single activity cannot be classified
    # differently depending on which alias the inventory used.
    status_rank = {
        "Klar och inskickad": 9,
        "Klar lokalt": 8,
        "Klar utan ändringar": 7,
        "Externt blockerad": 6,
        "Aktuell uppladdning verifierad – lokal granskning ofullständig": 5,
        "Nyligen uppladdad – lokal granskning avvaktar 14 dagar": 5,
        "Granskning pågår": 4,
        "Kräver omgranskning": 3,
        "Behöver arbete": 2,
        "Validering återstår": 1,
        "Blockerad": 0,
    }
    selected: dict[tuple[str, str, str], dict[str, str]] = {}
    for item in data.get("reviews", []):
        merged = item.get("verified_merged_stats")
        if item.get("complete_current_pot") and item.get("merged_matches_reviewed") and isinstance(merged, dict):
            item["verified_current_pot"] = True
            item["verified_statistics"] = {
                "translated": int(merged["translated"]),
                "fuzzy": int(merged["fuzzy"]),
                "untranslated": int(merged["untranslated"]),
            }
            item["verified_total"] = sum(item["verified_statistics"].values())
        elif item.get("verified_current_pot") and not isinstance(item.get("verified_statistics"), dict):
            if all(key in item for key in ("translated", "fuzzy", "untranslated")):
                item["verified_statistics"] = {
                    "translated": int(item["translated"]),
                    "fuzzy": int(item["fuzzy"]),
                    "untranslated": int(item["untranslated"]),
                }
                item["verified_total"] = sum(item["verified_statistics"].values())
        activity = item.get("activity", "")
        key = (item.get("branch", ""), item.get("kind", ""), activity.casefold())
        if not activity:
            key = (item.get("branch", ""), item.get("kind", ""),
                   f"{item.get('module', '').casefold()}|{item.get('path', '')}")
        match = re.search(r"/vertimus/([^/]+)/", activity)
        slug_match = bool(match and item.get("module", "").casefold() == match.group(1).casefold())
        rank = (item.get("date", ""), int(slug_match), status_rank.get(item.get("status", ""), 0))
        previous = selected.get(key)
        if previous is None:
            selected[key] = item
            continue
        previous_match = re.search(r"/vertimus/([^/]+)/", previous.get("activity", ""))
        previous_slug_match = bool(
            previous_match
            and previous.get("module", "").casefold() == previous_match.group(1).casefold()
        )
        previous_rank = (
            previous.get("date", ""),
            int(previous_slug_match),
            status_rank.get(previous.get("status", ""), 0),
        )
        if rank > previous_rank:
            selected[key] = item
    return {
        (item["module"], item["branch"], item["kind"], item.get("activity", "")): item
        for item in selected.values()
    }


def find_review(reviews: dict[tuple[str, str, str, str], dict[str, str]], item: dict[str, object]) -> dict[str, str] | None:
    """Match the exact activity URL; a module can have several catalogs."""
    key = (str(item["module"]), str(item["branch"]), str(item["kind"]), str(item["url"]))
    direct = reviews.get(key)
    if direct is not None:
        return direct
    # The inventory may decorate a module's display name (for example,
    # ``nostalgia — Set historic GNOME wallpapers``), while the review index
    # stores the repository module name.  The activity URL identifies the
    # exact catalog and is therefore the authoritative fallback.
    module, branch, kind, url = key
    for (review_module, review_branch, review_kind, review_url), review in reviews.items():
        if (review_branch, review_kind, review_url.casefold()) == (branch, kind, url.casefold()):
            return review
    # A handful of historical inventory rows only point to the module landing
    # page rather than an individual Vertimus catalog.  Use the module name in
    # that case, but never for a real catalog URL where the domain is known.
    if "/module/" in url:
        for (review_module, review_branch, review_kind, review_url), review in reviews.items():
            if (review_module.casefold(), review_branch, review_kind) == (
                module.casefold(), branch, kind
            ):
                return review
    # Damned Lies preserves display capitalization for a few modules while the
    # inventory normalizes its link slug.  Match the catalog identity without
    # making a capitalization-only difference hide a completed review.
    for (review_module, review_branch, review_kind, review_url), review in reviews.items():
        if (review_module.casefold(), review_branch, review_kind, review_url.casefold()) == (
            module.casefold(), branch, kind, url.casefold()
        ):
            return review
    return None


def review_display_state(
    review: dict[str, str] | None,
    expected_total: int | None = None,
    current_stats: dict[str, int] | None = None,
) -> str:
    if review is None:
        return "Ej granskad"
    complete_statuses = {"Klar lokalt", "Klar och inskickad", "Klar utan ändringar", "Externt blockerad"}
    if review.get("status") in complete_statuses and not review_is_complete(review, expected_total, current_stats):
        return "Kräver verifiering mot aktuell POT"
    return str(review.get("status", "Okänd status"))


def review_links(
    review: dict[str, str] | None,
    expected_total: int | None = None,
    current_stats: dict[str, int] | None = None,
) -> str:
    if review is None:
        return '<td data-sort="Ej granskad" class="review-cell">Ej granskad</td>'
    if review.get("status") in {"Blockerad", "Externt blockerad"}:
        note = escape(review.get("note", ""))
        date = escape(review.get("date", ""))
        if "path" not in review:
            return f'<td data-sort="Blockerad" class="review-cell">Blockerad · {date}<br><small>{note}</small></td>'
        base = review["path"] + "/"
        links = " · ".join(
            f'<a href="{escape(base + review[key])}">{escape(label)}</a>'
            for key, label in (("original", "original"), ("reviewed", "granskad"), ("diff", "diff"), ("report", "rapport"))
            if key in review
        )
        return f'<td data-sort="Blockerad" class="review-cell">Blockerad · {date}<br><small>{note}<br>{links}</small></td>'
    state = review_display_state(review, expected_total, current_stats)
    note_text = display_note(review)
    if review.get("status") == "Klar och inskickad" and state != "Klar och inskickad":
        note_text = f"Historisk inskickning; aktuell katalog är inte verifierad mot POT. {note_text}"
    if "path" not in review:
        note = escape(note_text)
        date = escape(review.get("date", ""))
        return f'<td data-sort="{escape(state)}" class="review-cell">{escape(state)} · {date}<br><small>{note}</small></td>'
    base = review["path"] + "/"
    links = " · ".join(
        f'<a href="{escape(base + review[key])}">{escape(review.get("reviewed_label", label) if key == "reviewed" else label)}</a>'
        for key, label in (("original", "original"), ("reviewed", "granskad"), ("diff", "diff"), ("report", "rapport"))
        if review.get(key)
    )
    note = escape(note_text)
    date = escape(review.get("date", ""))
    return f'<td data-sort="{escape(state)}" class="review-cell">{escape(state)} · {date}<br><small>{note}<br>{links}</small></td>'


def display_note(review: dict[str, str]) -> str:
    """Show recorded review and submission facts without inferring an upload."""
    return review.get("note", "")


def review_change_count(review: dict[str, str] | None) -> int | None:
    """Return the number of active PO entries changed by a local review."""
    if review is None:
        return None
    if "change_count" in review:
        return int(review["change_count"])
    try:
        base = REVIEW_ROOT / review["path"]
        original = cached_po(str(base / review["original"]))
        reviewed = cached_po(str(base / review["reviewed"]))
    except (OSError, KeyError):
        return None
    before = {(entry.msgctxt, entry.msgid): entry for entry in original if entry.msgid and not entry.obsolete}
    after = {(entry.msgctxt, entry.msgid): entry for entry in reviewed if entry.msgid and not entry.obsolete}
    return sum(
        key not in before or key not in after
        or before[key].msgstr != after[key].msgstr
        or before[key].msgstr_plural != after[key].msgstr_plural
        for key in before.keys() | after.keys()
    )


def review_is_complete(
    review: dict[str, str] | None,
    expected_total: int | None = None,
    current_stats: dict[str, int] | None = None,
) -> bool:
    """Whether the reviewed PO is explicitly verified against the current POT."""
    if review is None or review.get("status") not in {
        "Klar lokalt",
        "Klar och inskickad",
        "Klar utan ändringar",
        "Externt blockerad",
    }:
        return False
    # Historical completeness is not proof that the current catalog is complete.
    if not review.get("verified_current_pot"):
        return False
    if review.get("verified_current_pot") and "path" not in review:
        stats = review.get("verified_statistics", {})
        complete = (
            expected_total is not None
            and int(review.get("verified_total", -1)) == expected_total
            and int(stats.get("fuzzy", -1)) == 0
            and int(stats.get("untranslated", -1)) == 0
        )
        if current_stats is not None and review.get("status") not in {"Klar lokalt", "Externt blockerad"}:
            complete = complete and all(
                int(stats.get(key, -1)) == int(current_stats.get(key, -2))
                for key in ("translated", "fuzzy", "untranslated")
            )
        return complete
    try:
        reviewed = cached_po(str(REVIEW_ROOT / review["path"] / review["reviewed"]))
    except (OSError, KeyError):
        return False
    active = [entry for entry in reviewed if not entry.obsolete and entry.msgid]
    # A full translation file can still have only a partial line review. Keep
    # that progress count separate from catalog completeness so blocked or
    # in-progress reviews never receive the "Klar lokalt" X prematurely.
    reviewed_count = review.get("reviewed_unique_entries")
    if reviewed_count is not None and expected_total is not None:
        if int(reviewed_count) != expected_total:
            return False
    pot_name = review.get("pot") or review.get("latest_pot")
    if pot_name:
        try:
            pot = cached_po(str(REVIEW_ROOT / review["path"] / pot_name))
        except (OSError, KeyError):
            return False
        reviewed_keys = {(entry.msgctxt, entry.msgid) for entry in active}
        pot_keys = {(entry.msgctxt, entry.msgid) for entry in pot if not entry.obsolete and entry.msgid}
        if reviewed_keys != pot_keys:
            return False
    verified_stats = review.get("verified_statistics")
    if isinstance(verified_stats, dict):
        verified_total = int(review.get("verified_total", -1))
        if expected_total is not None and verified_total != expected_total:
            return False
        if sum(int(verified_stats.get(key, 0)) for key in ("translated", "fuzzy", "untranslated")) != verified_total:
            return False
        if int(verified_stats.get("fuzzy", -1)) != 0 or int(verified_stats.get("untranslated", -1)) != 0:
            return False
        activity_merge_verified = (
            review.get("verified_activity_merge") is True
            and review.get("verified_merged_matches_reviewed") is True
            and bool(review.get("activity_action_id"))
        )
        if current_stats is not None and review.get("status") not in {"Klar lokalt", "Externt blockerad"} and not activity_merge_verified and any(
            int(verified_stats.get(key, -1)) != int(current_stats.get(key, -2))
            for key in ("translated", "fuzzy", "untranslated")
        ):
            return False
    elif expected_total is not None and len(active) != expected_total:
        return False
    elif current_stats is not None:
        return False
    allowed = review.get("nontranslatable_blank", {})
    prefix = allowed.get("prefix") if isinstance(allowed, dict) else None
    expected_blanks = int(allowed.get("count", 0)) if isinstance(allowed, dict) else 0
    actual_blanks = []
    for entry in active:
        if "fuzzy" in entry.flags:
            return False
        if entry.msgid_plural:
            if not all(entry.msgstr_plural.get(i, "") for i in range(2)):
                return False
        elif not entry.msgstr:
            if not prefix or not entry.msgid.startswith(prefix):
                return False
            actual_blanks.append(entry)
    # Permit only explicitly documented, source-marked nontranslatable entries.
    # The count guard makes the exception expire when the latest POT changes.
    if len(actual_blanks) != expected_blanks:
        return False
    return True


def display_status(item: dict[str, object], review: dict[str, str] | None) -> str:
    """Show GNOME status, honoring a verified complete uploaded merge.

    Damned Lies' component API can lag behind a successful upload. If the
    current review was verified against today's POT and the activity page's
    merged PO matches it completely, show that effective uploaded status and
    let the review note disclose any stale API counters.
    """
    if review and review.get("status") == "Klar och inskickad":
        merged = review.get("verified_merged_stats")
        if (
            review.get("verified_current_pot") is True
            and review.get("verified_activity_merge") is True
            and review.get("verified_merged_matches_reviewed") is True
            and isinstance(merged, dict)
            and int(merged.get("fuzzy", -1)) == 0
            and int(merged.get("untranslated", -1)) == 0
            and sum(int(merged.get(key, 0)) for key in ("translated", "fuzzy", "untranslated"))
                == int(item.get("total", -1))
        ):
            return "Klar"
    return str(item["status"])


def submitted_review_paths() -> set[str]:
    """Read successful DL uploads from the maintained submission log."""
    paths: set[str] = set()
    for log in REVIEW_ROOT.glob("DL-INSKICK-*.md"):
        for line in log.read_text(encoding="utf-8").splitlines():
            fields = [field.strip() for field in line.strip().strip("|").split("|")]
            if len(fields) != 4 or fields[0] in {"Modul", "---"}:
                continue
            module, branch, domain, _changes = fields
            paths.add(f"{module.casefold()}/{branch}/{domain}")
    return paths


def review_is_submitted(review: dict[str, str] | None) -> bool:
    if review is None:
        return False
    # The archive status is authoritative.  The historic submission log also
    # contains some locally prepared entries from before their upload state was
    # reconciled, so it must not promote a "Klar lokalt" review into the
    # submitted section of the public report.
    return review.get("status") == "Klar och inskickad"


def markdown_cell(value: object) -> str:
    return str(value).replace("|", "\\|").replace("\n", " ")


def review_markdown(
    review: dict[str, str] | None,
    expected_total: int | None = None,
    current_stats: dict[str, int] | None = None,
) -> str:
    if review is None:
        return "Ej granskad"
    if review.get("status") in {"Blockerad", "Externt blockerad"}:
        note = review.get("note", "")
        if "path" not in review:
            return f"Blockerad ({review.get('date', '')}): {note}"
        base = review["path"] + "/"
        links = ", ".join(
            f"[{review.get('reviewed_label', label) if key == 'reviewed' else label}]({base + review[key]})"
            for key, label in (("original", "original"), ("reviewed", "granskad"), ("diff", "diff"), ("report", "notering"))
            if key in review
        )
        return f"Blockerad ({review.get('date', '')}): {note} {links}"
    state = review_display_state(review, expected_total, current_stats)
    note = display_note(review)
    if review.get("status") == "Klar och inskickad" and state != "Klar och inskickad":
        note = f"Historisk inskickning; aktuell katalog är inte verifierad mot POT. {note}"
    if "path" not in review:
        return f"{state} ({review.get('date', '')}): {note}"
    base = review["path"] + "/"
    links = ", ".join(
        f"[{review.get('reviewed_label', label) if key == 'reviewed' else label}]({base + review[key]})"
        for key, label in (("original", "original"), ("reviewed", "granskad"), ("diff", "diff"), ("report", "notering"))
    )
    return f"{state} ({review['date']}): {note} {links}"


def catalog_sort_key(item: dict[str, object]) -> tuple[bool, int, int, str]:
    """Keep the most urgent external work first within each report section."""
    return (
        item["untranslated"] + item["fuzzy"] == 0,
        -int(item["untranslated"]),
        -int(item["fuzzy"]),
        str(item["module"]).casefold(),
    )


def apply_verified_statistics(
    catalogs: list[dict[str, object]],
    reviews: dict[tuple[str, str, str, str], dict[str, str]],
) -> None:
    """Use current merged-PO statistics when the daily overview is stale.

    Review records were written with two names for the merge-verification flag
    over time.  The counts themselves are useful when the reviewed file is
    complete against the current POT and the merged-PO total matches the
    catalog, even when an older record lacks the explicit equality flag.
    """
    for item in catalogs:
        review = find_review(reviews, item)
        if (
            review is None
            or review.get("status") != "Klar och inskickad"
            or not review.get("verified_current_pot")
        ):
            continue
        total = int(review.get("verified_total", -1))
        if total != int(item["total"]) or not review_is_complete(review, total):
            continue
        stats = review.get("verified_merged_stats") or review.get("verified_statistics")
        if not isinstance(stats, dict):
            continue
        live_stats = review.get("live_po_statistics")
        activity_merge_verified = (
            review.get("verified_activity_merge") is True
            and review.get("verified_merged_matches_reviewed") is True
            and bool(review.get("activity_action_id"))
        )
        if isinstance(live_stats, dict) and any(
            int(live_stats.get(key, -1)) != int(stats.get(key, -2))
            for key in ("translated", "fuzzy", "untranslated")
        ) and not activity_merge_verified:
            # Without an activity-confirmed merge, an action preview alone does not
            # prove that the current PO endpoint contains the reviewed catalog.
            continue
        if sum(int(stats.get(key, 0)) for key in ("translated", "fuzzy", "untranslated")) != total:
            continue
        for key in ("translated", "fuzzy", "untranslated"):
            if key in stats:
                item[key] = int(stats[key])
        item["percent"] = (int(item["translated"]) / total * 100) if total else 100.0
        if int(item["fuzzy"]) == 0 and int(item["untranslated"]) == 0:
            item["status"] = "Klar"


def split_catalogs(
    catalogs: list[dict[str, object]],
    reviews: dict[tuple[str, str, str, str], dict[str, str]],
) -> tuple[list[dict[str, object]], list[dict[str, object]], list[dict[str, object]], list[dict[str, object]], list[dict[str, object]], list[dict[str, object]]]:
    """Separate verified work, historical reviews, and catalogs needing work."""
    locally_complete = [
        item for item in catalogs
        if (find_review(reviews, item) or {}).get("status") != "Blockerad"
        and review_is_complete(
            find_review(reviews, item), int(item["total"]),
            {key: int(item[key]) for key in ("translated", "fuzzy", "untranslated")},
        )
    ]
    submitted = [
        item for item in locally_complete
        if review_is_submitted(find_review(reviews, item))
        and review_change_count(find_review(reviews, item)) != 0
    ]
    unchanged = [
        item for item in locally_complete
        if find_review(reviews, item).get("status") != "Externt blockerad"
        and review_change_count(find_review(reviews, item)) == 0
    ]
    queued = [
        item for item in locally_complete
        if find_review(reviews, item).get("status") == "Klar lokalt"
        and review_change_count(find_review(reviews, item)) not in (None, 0)
    ]
    blocked = [
        item for item in catalogs
        if (review := find_review(reviews, item)) is not None
        and review.get("status") in {"Blockerad", "Externt blockerad"}
        and (review.get("status") == "Blockerad" or item in locally_complete)
    ]
    needs_verification = [
        item for item in catalogs
        if (review := find_review(reviews, item)) is not None
        and review.get("status") in {"Klar lokalt", "Klar och inskickad", "Klar utan ändringar", "Externt blockerad"}
        and not review_is_complete(
            review, int(item["total"]),
            {key: int(item[key]) for key in ("translated", "fuzzy", "untranslated")},
        )
    ]
    remaining = [
        item for item in catalogs
        if item not in submitted and item not in unchanged and item not in queued and item not in blocked
        and item not in needs_verification
    ]
    return (
        sorted(submitted, key=catalog_sort_key),
        sorted(unchanged, key=catalog_sort_key),
        sorted(queued, key=catalog_sort_key),
        sorted(blocked, key=catalog_sort_key),
        sorted(needs_verification, key=catalog_sort_key),
        sorted(remaining, key=catalog_sort_key),
    )


def markdown_rows(
    catalogs: list[dict[str, object]],
    reviews: dict[tuple[str, str, str, str], dict[str, str]],
) -> list[str]:
    rows = []
    for item in catalogs:
        review = find_review(reviews, item)
        changes = review_change_count(review)
        current_stats = {key: int(item[key]) for key in ("translated", "fuzzy", "untranslated")}
        done = "X" if review and review.get("status") != "Blockerad" and review_is_complete(review, int(item["total"]), current_stats) else ""
        rows.append("| " + " | ".join((
            markdown_cell(item["kind"]), markdown_cell(item["category"]),
            f"[{markdown_cell(item['module'])}]({item['url']})", markdown_cell(item["branch"]),
            str(item["translated"]), str(item["fuzzy"]), str(item["untranslated"]),
            markdown_cell(display_status(item, review)), done, "—" if changes is None else str(changes), review_markdown(review, int(item["total"]), current_stats),
        )) + " |")
    return rows


def render_markdown(catalogs: list[dict[str, object]], fetched_at: str) -> str:
    reviews = load_reviews()
    tm_complete, tm_in_progress, tm_coverage_file, tm_snapshot, tmx_date = load_tm_coverage_summary()
    inventory_open = sum(1 for item in catalogs if item["status"] != "Klar")
    apply_verified_statistics(catalogs, reviews)
    submitted, unchanged, queued, blocked, needs_verification, unreviewed = split_catalogs(catalogs, reviews)
    uploadable_now = sum(
        1 for item in queued
        if (find_review(reviews, item) or {}).get("upload_available") is True
    )
    verified_open = sum(1 for item in catalogs if item["status"] != "Klar")
    translated = sum(int(item["translated"]) for item in catalogs)
    untranslated = sum(int(item["untranslated"]) for item in catalogs)
    fuzzy = sum(int(item["fuzzy"]) for item in catalogs)
    reviewed = [item for item in catalogs if find_review(reviews, item) is not None]
    change_counts = [review_change_count(find_review(reviews, item)) for item in catalogs]
    changed_modules = sum(count is not None and count > 0 for count in change_counts)
    changed_strings = sum(count or 0 for count in change_counts)
    generated = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    table_header = "| Typ | Kategori | Modul | Gren | Översatta | Fuzzy | Oöversatta | GNOME-status / statistik | Klar lokalt | Ändringar | Lokal granskning |"
    table_rule = "|---|---|---|---|---:|---:|---:|---|:---:|---:|---|"
    lines = [
        "# GNOME – svensk översättningsinventering", "",
        f"Källa: [GNOME Damned Lies, svenska]({BASE}/languages/sv/). Inventering hämtad {format_timestamp(fetched_at)}; rapport uppdaterad {generated}. Inventeringen omfattar `main`, `master` och `gnome-51`; GIMP `gimp-3-2` visas separat med aktuell grenstatistik.", "",
        f"Terminologistöd: [Svenska GNOME-termer](TERMINOLOGI.md). GNOME-TM: [täckningsrapport]({tm_coverage_file}) — {tm_complete} kompletta kataloger samt granskade rättelser i {tm_in_progress} pågående kataloger (full täckningsaudit {tm_snapshot}; aktuell TMX-statistik {tmx_date}).", "",
        f"## GNOME:s översättningsstatus", "",
        f"- Kataloger totalt: {len(catalogs)}", f"- Kataloger med öppna poster i den hämtade GNOME-inventeringen: {inventory_open}",
        f"- Kataloger med öppna poster efter verifierade inskickningar: {verified_open}",
        f"- Översatta strängar efter verifierade inskickningar: {translated:,}",
        f"- Fuzzy-strängar efter verifierade inskickningar: {fuzzy:,}",
        f"- Oöversatta strängar efter verifierade inskickningar: {untranslated:,}", "",
        "## Granskningsstatistik", "",
        f"Talet 107 på raden för Pika Backup Help är katalogens strängantal, inte antalet poster i inskickningskön. Den tidigare inskickningen är verifierad mot senaste POT och visas som inskickad; kataloger som saknar aktuell POT-verifiering ligger separat. Nuvarande kö: {len(queued)} komplett(e) katalog(er), varav {uploadable_now} insändningsbara just nu.", "",
        f"- Kataloger med granskningspost: {len(reviewed)}", f"- Helt klara och inskickade: {len(submitted)}",
        f"- Helt klara utan ändringar: {len(unchanged)}", f"- Granskade och klara i inskickningskö: {len(queued)}",
        f"- Insändningsbara ur kön just nu: {uploadable_now}",
        f"- Kataloger blockerade eller arkiverade: {len(blocked)}", f"- Kataloger med ändringar i granskningsarkivet: {changed_modules}",
        f"- Tidigare granskade, statistik avviker från dagens inventering eller aktuell POT-verifiering saknas: {len(needs_verification)}",
        f"- Ändrade PO-poster i granskningsarkivet: {changed_strings:,}",
        f"- Kataloger där lokal radgranskning återstår: {len(unreviewed)}",
        f"- Strängar totalt: {translated + fuzzy + untranslated:,}", "",
        "Rapportens bas är den dagliga GNOME-inventeringen vid den angivna hämtningstiden. När en senare inskickning har verifierats mot aktuell POT och sammanslagen PO används dess statistik för katalogen. Historiska gransknings- eller inskickningsnoteringar vars statistik inte matchar dagens inventering eller som saknar verifiering mot aktuell POT listas separat under **Aktuell POT-verifiering eller statistikmatchning saknas**; de räknas inte som klara och får inget `X`. Arkiverade moduler och andra blockerade kataloger listas separat och räknas inte som lokalt granskningsarbete. **Klar lokalt** visar `X` endast när den aktuella katalogen har verifierats komplett och fuzzy-fri. **Ändringar** är antalet ändrade aktiva PO-poster i den arkiverade granskningen.", "",
        f"## Helt klara och inskickade ({len(submitted)})", "",
        table_header,
        table_rule,
    ]
    lines.extend(markdown_rows(submitted, reviews))
    lines.extend(("", f"## Helt klara men utan ändringar ({len(unchanged)})", "", table_header, table_rule))
    lines.extend(markdown_rows(unchanged, reviews))
    lines.extend(("", f"## Granskade och klara — väntar på inskickning ({len(queued)})", "", table_header, table_rule))
    lines.extend(markdown_rows(queued, reviews))
    lines.extend(("", f"## Blockerade eller arkiverade ({len(blocked)})", "", table_header, table_rule))
    lines.extend(markdown_rows(blocked, reviews))
    lines.extend(("", f"## Aktuell POT-verifiering eller statistikmatchning saknas ({len(needs_verification)})", "", table_header, table_rule))
    lines.extend(markdown_rows(needs_verification, reviews))
    lines.extend(("", f"## Lokal radgranskning återstår ({len(unreviewed)})", "", table_header, table_rule))
    lines.extend(markdown_rows(unreviewed, reviews))
    return "\n".join(lines) + "\n"


def render(catalogs: list[dict[str, object]], fetched_at: str) -> str:
    reviews = load_reviews()
    tm_complete, tm_in_progress, tm_coverage_file, tm_snapshot, tmx_date = load_tm_coverage_summary()
    inventory_open = sum(1 for item in catalogs if item["status"] != "Klar")
    apply_verified_statistics(catalogs, reviews)
    submitted, unchanged, queued, blocked, needs_verification, unreviewed = split_catalogs(catalogs, reviews)
    uploadable_now = sum(
        1 for item in queued
        if (find_review(reviews, item) or {}).get("upload_available") is True
    )
    total = len(catalogs)
    verified_open = sum(1 for item in catalogs if item["status"] != "Klar")
    translated = sum(int(item["translated"]) for item in catalogs)
    untranslated = sum(int(item["untranslated"]) for item in catalogs)
    fuzzy = sum(int(item["fuzzy"]) for item in catalogs)
    reviewed = [item for item in catalogs if find_review(reviews, item) is not None]
    change_counts = [review_change_count(find_review(reviews, item)) for item in catalogs]
    changed_modules = sum(count is not None and count > 0 for count in change_counts)
    changed_strings = sum(count or 0 for count in change_counts)
    def html_rows(section_catalogs: list[dict[str, object]]) -> str:
        rows = []
        for item in section_catalogs:
            review = find_review(reviews, item)
            changes = review_change_count(review)
            if item in unchanged:
                classes = "fully-complete-unchanged"
            elif item in submitted:
                classes = "fully-complete"
            elif item in queued:
                classes = "locally-queued"
            elif item in blocked:
                classes = "locally-ready"
            elif item in needs_verification:
                classes = "needs-verification"
            else:
                classes = "needs-work" if item["status"] != "Klar" else "upstream-complete"
            current_stats = {key: int(item[key]) for key in ("translated", "fuzzy", "untranslated")}
            done = "X" if review and review.get("status") != "Blockerad" and review_is_complete(review, int(item["total"]), current_stats) else ""
            rows.append(
                f'<tr class="{classes}">'
                f'{cell(item["kind"], "type")}'
                f'{cell(item["category"], "category")}'
                f'<td data-sort="{escape(str(item["module"]))}" data-key="module"><a href="{escape(str(item["url"]))}">{escape(str(item["module"]))}</a></td>'
                f'{cell(item["branch"], "branch")}'
                f'{cell(f"{float(item["percent"]):.1f}%", "percent")}'
                f'{cell(item["translated"], "translated")}'
                f'{cell(item["fuzzy"], "fuzzy")}'
                f'{cell(item["untranslated"], "untranslated")}'
                f'{cell(item["total"], "total")}'
                f'{cell(display_status(item, review), "status")}'
                f'{cell(done, "complete")}'
                f'{cell("—" if changes is None else changes, "changes")}'
                f'{review_links(review, int(item["total"]), current_stats)}'
                "</tr>"
            )
        return "".join(rows)
    generated = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    return f"""<!doctype html>
<html lang="sv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>GNOME – svensk översättningsinventering</title>
<style>
body{{font:15px system-ui,sans-serif;margin:1rem;color:#1f2937;background:#f8fafc}}main{{width:100%;max-width:none;margin:0 auto}}h1{{margin-bottom:.25rem}}.meta{{color:#475569}}.cards{{display:flex;gap:1rem;flex-wrap:wrap;margin:1.5rem 0}}.card{{background:white;border:1px solid #cbd5e1;border-radius:.5rem;padding:.8rem 1rem;min-width:150px}}.card b{{display:block;font-size:1.4rem}}.review-cards{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr))}}.review-cards .card{{min-width:0;overflow-wrap:anywhere}}.filters{{display:flex;gap:1rem;flex-wrap:wrap;align-items:end}}input,select{{min-width:16rem;padding:.65rem;border:1px solid #94a3b8;border-radius:.35rem;background:white}}.table-wrap{{overflow-x:auto;background:white;border:1px solid #cbd5e1}}table{{border-collapse:collapse;width:100%;table-layout:fixed}}th,td{{padding:.55rem .65rem;border-bottom:1px solid #e2e8f0;text-align:left;white-space:normal;overflow-wrap:anywhere;vertical-align:top}}th{{position:sticky;top:0;background:#e2e8f0;cursor:pointer}}th.num,td.num{{text-align:right}}th:nth-child(1){{width:6%}}th:nth-child(2){{width:9%}}th:nth-child(3){{width:8%}}th:nth-child(4){{width:5%}}th:nth-child(5),th:nth-child(6),th:nth-child(7),th:nth-child(8),th:nth-child(9),th:nth-child(11),th:nth-child(12){{width:4%}}th:nth-child(10){{width:8%}}th:nth-child(13){{width:26%}}.review-cell{{overflow-wrap:anywhere}}tr.needs-work{{background:#fff7ed}}tr.locally-ready{{background:#eff6ff}}tr.locally-queued{{background:#fef3c7}}tr.needs-verification{{background:#f3e8ff}}tr.fully-complete{{background:#00FF00}}tr.fully-complete-unchanged{{background:#dbeafe}}tr.upstream-complete{{background:#f8fafc}}a{{color:#075985}}.legend{{font-size:.9rem;color:#475569}}@media(max-width:900px){{.review-cards{{grid-template-columns:repeat(auto-fit,minmax(150px,1fr))}}}}
</style></head><body><main>
<h1>GNOME – svensk översättningsinventering</h1>
<p class="meta">Källa: <a href="{BASE}/languages/sv/">GNOME Damned Lies, svenska</a>. Inventering hämtad {format_timestamp(fetched_at)}; rapport uppdaterad {generated}. Inventeringen omfattar <code>main</code>, <code>master</code> och <code>gnome-51</code>; GIMP <code>gimp-3-2</code> visas separat med aktuell grenstatistik.</p>
<p class="meta">Terminologistöd: <a href="TERMINOLOGI.md">Svenska GNOME-termer</a>. GNOME-TM: <a href="{tm_coverage_file}">täckningsrapport</a> — {tm_complete} kompletta kataloger samt granskade rättelser i {tm_in_progress} pågående kataloger (full täckningsaudit {tm_snapshot}; aktuell TMX-statistik {tmx_date}).</p>
<h2>GNOME:s översättningsstatus</h2>
<div class="cards"><div class="card"><b>{total}</b>kataloger totalt</div><div class="card"><b>{len(unreviewed)}</b>lokal radgranskning återstår</div><div class="card"><b>{len(needs_verification)}</b>äldre granskningar behöver POT-verifiering</div><div class="card"><b>{inventory_open}</b>öppna enligt hämtad GNOME-inventering</div><div class="card"><b>{verified_open}</b>öppna efter verifierade inskickningar</div><div class="card"><b>{untranslated:,}</b>oöversatta strängar efter verifierade inskickningar</div><div class="card"><b>{fuzzy:,}</b>fuzzy-strängar efter verifierade inskickningar</div></div>
<h2>Granskningsstatistik</h2>
<div class="cards review-cards"><div class="card"><b>{len(reviewed)}</b>kataloger med granskningspost</div><div class="card"><b>{len(submitted)}</b>klara och inskickade, aktuellt verifierade</div><div class="card"><b>{len(unchanged)}</b>klara utan ändringar</div><div class="card"><b>{len(queued)}</b>klara i inskickningskö</div><div class="card"><b>{uploadable_now}</b>insändningsbara just nu</div><div class="card"><b>{len(blocked)}</b>blockerade eller arkiverade</div><div class="card"><b>{len(needs_verification)}</b>behöver aktuell POT-verifiering</div><div class="card"><b>{changed_modules} / {changed_strings:,}</b>kataloger / strängar ändrade i arkivet</div></div>
<p class="legend">Strängstatus efter verifierade inskickningar: {translated:,} översatta · {fuzzy:,} fuzzy · {untranslated:,} oöversatta · {translated + fuzzy + untranslated:,} totalt.</p>
<div class="filters"><label>Sök i alla kolumner<br><input id="filter" placeholder="Exempel: Settings, 51, dokumentation"></label><label>Filtrera efter status<br><select id="status-filter"><option value="all">Alla statusar</option><option value="submitted">Helt klara och inskickade</option><option value="unchanged">Helt klara utan ändringar</option><option value="queued">Granskade och klara, väntar på inskickning</option><option value="blocked">Blockerade eller arkiverade</option><option value="needs-verification">Aktuell POT-verifiering eller statistikmatchning saknas</option><option value="needs-work">Lokal radgranskning återstår</option></select></label></div><p id="filtered-count" class="legend" aria-live="polite">Visar {total} av {total} kataloger</p>
<p class="legend">Helt klara och inskickade kataloger visas med grön bakgrund (<code>#00FF00</code>), färdiga utan ändringar med blå, färdiggranskade kataloger som väntar på inskickning med gul, saknad aktuell POT-verifiering med lila och blockerade eller arkiverade kataloger med ljusblå bakgrund. Kolumnerna GNOME-status och statistik visar dagens inventering och verifierade sammanslagna inskickningar. Kolumnen Lokal granskning visar granskningspostens ålder och verifieringsläge. Ett äldre inskickat resultat utan aktuell POT-verifiering får inget `X` och listas separat. Klicka på en kolumnrubrik för sortering inom respektive avsnitt.</p>
<h2 data-status="submitted">Helt klara och inskickade ({len(submitted)})</h2>
<div class="table-wrap"><table class="inventory" data-status="submitted"><thead><tr>
<th>Typ</th><th>Kategori</th><th>Modul</th><th>Gren</th><th class="num">Andel</th><th class="num">Översatta</th><th class="num">Fuzzy</th><th class="num">Oöversatta</th><th class="num">Totalt</th><th>GNOME-status / statistik</th><th>Klar lokalt</th><th class="num">Ändringar</th><th>Lokal granskning</th>
</tr></thead><tbody>{html_rows(submitted)}</tbody></table></div>
<h2 data-status="unchanged">Helt klara men utan ändringar ({len(unchanged)})</h2>
<div class="table-wrap"><table class="inventory" data-status="unchanged"><thead><tr>
<th>Typ</th><th>Kategori</th><th>Modul</th><th>Gren</th><th class="num">Andel</th><th class="num">Översatta</th><th class="num">Fuzzy</th><th class="num">Oöversatta</th><th class="num">Totalt</th><th>GNOME-status / statistik</th><th>Klar lokalt</th><th class="num">Ändringar</th><th>Lokal granskning</th>
</tr></thead><tbody>{html_rows(unchanged)}</tbody></table></div>
<h2 data-status="queued">Granskade och klara — väntar på inskickning ({len(queued)})</h2>
<div class="table-wrap"><table class="inventory" data-status="queued"><thead><tr>
<th>Typ</th><th>Kategori</th><th>Modul</th><th>Gren</th><th class="num">Andel</th><th class="num">Översatta</th><th class="num">Fuzzy</th><th class="num">Oöversatta</th><th class="num">Totalt</th><th>GNOME-status / statistik</th><th>Klar lokalt</th><th class="num">Ändringar</th><th>Lokal granskning / köstatus</th>
</tr></thead><tbody>{html_rows(queued)}</tbody></table></div>
<h2 data-status="blocked">Blockerade eller arkiverade ({len(blocked)})</h2>
<div class="table-wrap"><table class="inventory" data-status="blocked"><thead><tr>
<th>Typ</th><th>Kategori</th><th>Modul</th><th>Gren</th><th class="num">Andel</th><th class="num">Översatta</th><th class="num">Fuzzy</th><th class="num">Oöversatta</th><th class="num">Totalt</th><th>GNOME-status / statistik</th><th>Klar lokalt</th><th class="num">Ändringar</th><th>Lokal granskning / blockerare</th>
</tr></thead><tbody>{html_rows(blocked)}</tbody></table></div>
<h2 data-status="needs-verification">Aktuell POT-verifiering saknas ({len(needs_verification)})</h2>
<div class="table-wrap"><table class="inventory" data-status="needs-verification"><thead><tr>
<th>Typ</th><th>Kategori</th><th>Modul</th><th>Gren</th><th class="num">Andel</th><th class="num">Översatta</th><th class="num">Fuzzy</th><th class="num">Oöversatta</th><th class="num">Totalt</th><th>GNOME-status / statistik</th><th>Klar lokalt</th><th class="num">Ändringar</th><th>Lokal granskning</th>
</tr></thead><tbody>{html_rows(needs_verification)}</tbody></table></div>
<h2 data-status="needs-work">Lokal radgranskning återstår ({len(unreviewed)})</h2>
<div class="table-wrap"><table class="inventory" data-status="needs-work"><thead><tr>
<th>Typ</th><th>Kategori</th><th>Modul</th><th>Gren</th><th class="num">Andel</th><th class="num">Översatta</th><th class="num">Fuzzy</th><th class="num">Oöversatta</th><th class="num">Totalt</th><th>GNOME-status / statistik</th><th>Klar lokalt</th><th class="num">Ändringar</th><th>Lokal granskning</th>
</tr></thead><tbody>{html_rows(unreviewed)}</tbody></table></div></main>
<script>
const tables=[...document.querySelectorAll('table.inventory')];
const search=document.querySelector('#filter');
const statusFilter=document.querySelector('#status-filter');
const countLabel=document.querySelector('#filtered-count');
function applyFilters(){{const q=search.value.toLocaleLowerCase('sv');const selected=statusFilter.value;let visible=0;for(const table of tables){{const matchesStatus=selected==='all'||table.dataset.status===selected;const wrap=table.closest('.table-wrap');const heading=wrap.previousElementSibling;wrap.hidden=!matchesStatus;heading.hidden=!matchesStatus;for(const row of table.tBodies[0].rows){{row.hidden=!matchesStatus||!row.innerText.toLocaleLowerCase('sv').includes(q);if(!row.hidden)visible++}}}}countLabel.textContent='Visar '+visible+' av '+{total}+' kataloger';}}
search.addEventListener('input',applyFilters);
statusFilter.addEventListener('change',applyFilters);
for(const table of tables){{const body=table.tBodies[0];for(const [i,h] of [...table.tHead.rows[0].cells].entries())h.addEventListener('click',()=>{{const asc=h.dataset.asc!=='1';[...body.rows].sort((a,b)=>{{let x=a.cells[i].dataset.sort,y=b.cells[i].dataset.sort;const nx=Number(x.replace('%','')),ny=Number(y.replace('%',''));if(!Number.isNaN(nx)&&!Number.isNaN(ny))return asc?nx-ny:ny-nx;return asc?x.localeCompare(y,'sv'):y.localeCompare(x,'sv')}}).forEach(r=>body.append(r));for(const x of table.tHead.rows[0].cells)delete x.dataset.asc;h.dataset.asc=asc?'1':'0'}})}};
applyFilters();
</script></body></html>"""


def atomic_write(path: Path, content: str) -> None:
    """Replace a report in one operation so parallel builds cannot interleave."""
    temporary = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    temporary.write_text(content, encoding="utf-8")
    os.replace(temporary, path)


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    lock_path = OUTPUT.parent / ".gnome-inventory.lock"
    with lock_path.open("w", encoding="utf-8") as lock:
        fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
        catalogs = load_fresh_inventory_cache()
        fetched_live = catalogs is None
        if fetched_live:
            catalogs = [catalog for kind, url in SOURCES.items() for catalog in parse_catalogs(kind, url)]
        # GIMP 3.2 was explicitly added as an exception to the daily branch
        # inventory. Use its already-fetched branch statistics from the review
        # index, so building this report never triggers another inventory fetch.
        review_data = json.loads(REVIEW_INDEX.read_text(encoding="utf-8")) if REVIEW_INDEX.exists() else {"reviews": []}
        for review in review_data.get("reviews", []):
            if str(review.get("module", "")).casefold() != "gimp" or review.get("branch") != "gimp-3-2":
                continue
            stats = review.get("current_damned_lies_statistics") or {}
            total = int(stats.get("total", 0))
            translated = int(stats.get("translated", 0))
            fuzzy = int(stats.get("fuzzy", 0))
            untranslated = int(stats.get("untranslated", 0))
            url = str(review.get("activity", ""))
            catalogs.append({
                "kind": "Gränssnitt", "category": "GIMP 3.2", "module": "gimp",
                "branch": "gimp-3-2", "translated": translated, "fuzzy": fuzzy,
                "untranslated": untranslated, "total": total,
                "percent": (translated / total * 100) if total else 100.0,
                "status": "Klar" if fuzzy == untranslated == 0 else "Behöver arbete",
                "url": url,
            })
        unique: dict[tuple[str, str, str, str], dict[str, object]] = {}
        for catalog in catalogs:
            key = (
                str(catalog["kind"]), str(catalog["module"]),
                str(catalog["branch"]), str(catalog["url"]),
            )
            unique[key] = catalog
        catalogs = list(unique.values())
        if fetched_live:
            save_inventory_cache(catalogs)
        cached = json.loads(CACHE_PATH.read_text(encoding="utf-8"))
        fetched_at = str(cached.get("fetched_at", ""))
        atomic_write(OUTPUT, render(deepcopy(catalogs), fetched_at))
        atomic_write(MARKDOWN_OUTPUT, render_markdown(deepcopy(catalogs), fetched_at))
        source_note = "fresh GNOME fetch" if fetched_live else "current UTC day cache"
        print(f"Wrote {OUTPUT} with {len(catalogs)} catalog rows ({source_note})")


if __name__ == "__main__":
    main()
