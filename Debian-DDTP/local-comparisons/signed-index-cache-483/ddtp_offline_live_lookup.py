"""Resumable, paced DDTP source lookup for offline-reviewed drafts."""
import hashlib
import html
import json
import re
import sqlite3
import time
import urllib.parse
import urllib.request
from functools import lru_cache
from pathlib import Path
from ddtp_send_parallel import DescriptionUnavailable, normalized

ROOT = Path(__file__).resolve().parent
CACHE = ROOT / '.ddtp-offline-review/live-lookups.sqlite3'
TTL = 6 * 3600


class LookupDeferred(RuntimeError):
    """More historical IDs remain; continue on a later pass."""


@lru_cache(maxsize=1)
def signed_swedish():
    """Load Swedish text only after verifying the signed archive indexes."""
    from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
    from ddtp_verify_signed_publications import text_key
    verify_indexes()
    result = {}
    for md5, _, lines in descriptions(INDEX / 'Translation-sv.bz2'):
        if lines and lines[0].startswith('Description-sv: '):
            result.setdefault(md5, set()).add(
                text_key(lines[0].split(': ', 1)[1], '\n'.join(lines[1:])))
    return result


def existing_translation_status(entry):
    """A live Swedish link alone cannot prove this candidate was published."""
    from ddtp_verify_signed_publications import text_key
    md5 = hashlib.md5((entry['original_short'] + '\n' +
                       entry['original_long'] + '\n').encode()).hexdigest()
    if md5 != entry.get('description_md5'):
        return 'needs_check'
    translations = signed_swedish().get(md5, set())
    candidate = text_key(entry['candidate_short'], entry['candidate_long'])
    return 'already_published' if candidate in translations else 'needs_check'


def parse_page(body):
    if 'This Description was in forky' not in body and 'This Description is in forky' not in body:
        return None
    pre = re.search(r'<pre>\s*Source:.*?Description: ([^\n]*)\n(.*?)\n</pre>', body, re.S)
    if not pre:
        return None
    short, long = (html.unescape(re.sub(r'<[^>]+>', '', part)) for part in pre.groups())
    published = bool(re.search(r'This Description is translated to\s*<a[^>]*>sv</a>', body))
    return normalized(short), normalized(long), published


def parse_description(body, entry):
    parsed = parse_page(body)
    if parsed is None or parsed[:2] != (normalized(entry['original_short']), normalized(entry['original_long'])):
        return None
    return parsed[2]


def lookup(entry, delay=8, max_ids=3, cache=CACHE):
    if not 1 <= max_ids <= 10:
        raise ValueError('Invalid lookup budget')
    package = entry['package']
    source = entry['source_sha256']
    cache.parent.mkdir(exist_ok=True)
    db = sqlite3.connect(cache)
    try:
        db.execute('CREATE TABLE IF NOT EXISTS lookups (package TEXT, source TEXT, '
                   'ids TEXT, cursor INTEGER, fetched REAL, PRIMARY KEY(package,source))')
        row = db.execute('SELECT ids,cursor,fetched FROM lookups WHERE package=? AND source=?',
                         (package, source)).fetchone()
        if row and time.time() - row[2] < TTL:
            ids, cursor, fetched = json.loads(row[0]), row[1], row[2]
        else:
            time.sleep(delay)
            query = urllib.parse.urlencode({'package': package})
            with urllib.request.urlopen('https://ddtp.debian.org/ddt.cgi?' + query, timeout=30) as r:
                body = r.read().decode('utf-8', 'replace')
            ids = list(dict.fromkeys(re.findall(r'ddt\.cgi\?desc_id=(\d+)', body)))
            if entry.get('description_id'):
                ids = [str(entry['description_id'])] if str(entry['description_id']) in ids else []
            cursor, fetched = 0, time.time()
            with db:
                db.execute('INSERT OR REPLACE INTO lookups VALUES(?,?,?,?,?)',
                           (package, source, json.dumps(ids), cursor, fetched))
        # Prefer an exact known ID if one was supplied after the cache was created.
        if entry.get('description_id'):
            ids = [str(entry['description_id'])] if str(entry['description_id']) in ids else []
            cursor = 0
        if not ids:
            raise DescriptionUnavailable(package + ': no DDTP description ID')
        db.execute('CREATE TABLE IF NOT EXISTS description_pages '
                   '(id TEXT PRIMARY KEY, parsed TEXT, fetched REAL)')
        requests = 0
        target = (normalized(entry['original_short']), normalized(entry['original_long']))
        while cursor < len(ids) and requests < max_ids:
            desc = ids[cursor]
            cached = db.execute('SELECT parsed,fetched FROM description_pages WHERE id=?', (desc,)).fetchone()
            parsed = json.loads(cached[0]) if cached and time.time() - cached[1] < TTL else None
            # A matching page must be fetched again to check its current publication state.
            usable = bool(cached and time.time() - cached[1] < TTL and
                          (parsed is None or tuple(parsed[:2]) != target))
            if not usable:
                time.sleep(delay)
                with urllib.request.urlopen('https://ddtp.debian.org/ddt.cgi?desc_id=' + desc,
                                            timeout=30) as r:
                    body = r.read().decode('utf-8', 'replace')
                requests += 1
                parsed = parse_page(body)
                with db:
                    db.execute('INSERT OR REPLACE INTO description_pages VALUES(?,?,?)',
                               (desc, json.dumps(parsed), time.time()))
            if parsed is not None and tuple(parsed[:2]) == target:
                return int(desc), bool(parsed[2])
            cursor += 1
            with db:
                db.execute('UPDATE lookups SET cursor=? WHERE package=? AND source=?',
                           (cursor, package, source))
        if cursor < len(ids):
            raise LookupDeferred(package + ': remaining historical IDs')
        raise DescriptionUnavailable(package + ': no matching active Forky description')
    finally:
        db.close()
