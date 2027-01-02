"""Identify equivalent DDTP sources without conflating different MD5s."""
import hashlib
import json
import re


def paragraphs(text):
    return tuple(' '.join(part.split()) for part in
                 re.split(r'\n[ \t]*\.[ \t]*\n', text.replace('\r\n', '\n').strip()))


def source_identity(row):
    md5 = row.get('description_md5')
    short, long = row.get('original_short'), row.get('original_long')
    if not md5 or not isinstance(short, str) or not isinstance(long, str):
        return None
    content = json.dumps((' '.join(short.split()), paragraphs(long)),
                         ensure_ascii=False, separators=(',', ':'))
    return 'description:' + md5 + ':' + hashlib.sha256(content.encode()).hexdigest()
