"""Short-lived, source-bound DDTP read-only preflight cache."""
from contextlib import closing
import hashlib
import sqlite3
import time
from pathlib import Path

DB=Path(__file__).with_name('.ddtp-preflight-cache.sqlite3')
# The writer checks the exact description ID and English text again on the live form.
TTL=600

def connect():
    db=sqlite3.connect(DB,timeout=10)
    db.execute('CREATE TABLE IF NOT EXISTS checks (package TEXT, source TEXT, suite TEXT, '
               'description_id INTEGER, published INTEGER, checked REAL, '
               'PRIMARY KEY(package,source,suite))')
    return db

def key(row):
    source=hashlib.sha256((row['original_short']+'\n'+row['original_long']).encode()).hexdigest()
    if source!=row['source_sha256']:raise ValueError('Source hash mismatch')
    return row['package'],source,row.get('archive_suite','forky')

def get(row,now=None,allow_published=False):
    now=time.time() if now is None else now
    with closing(connect()) as db, db:
        found=db.execute('SELECT description_id,published,checked FROM checks '
                         'WHERE package=? AND source=? AND suite=?',key(row)).fetchone()
    if not found or not 0<=now-found[2]<TTL:return None
    if row.get('description_id') and int(row['description_id'])!=found[0]:return None
    # A cached positive is rechecked by the writer before it is treated as final.
    if found[1] and not allow_published:return None
    return found[0],bool(found[1])

def put(row,description_id,published,now=None):
    with closing(connect()) as db, db:
        db.execute('INSERT OR REPLACE INTO checks VALUES (?,?,?,?,?,?)',
                   (*key(row),int(description_id),int(published),time.time() if now is None else now))
        db.execute('DELETE FROM checks WHERE checked < ?',((time.time() if now is None else now)-86400,))
