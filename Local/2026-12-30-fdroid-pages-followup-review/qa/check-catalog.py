from pathlib import Path
from collections import Counter
import re, polib

root = Path(__file__).resolve().parents[1]
catalog = polib.pofile(str(root / '_pages.sv.po'))

def tags(text):
    return Counter(re.sub(r'\balt="[^"]*"', 'alt=""', tag)
                   for tag in re.findall(r'<[^>]+>', text))

issues = []
for i, entry in enumerate(catalog):
    for pattern in (r'https?://[^\s"<>)]+' , r'\{%.*?%\}', r'\{\{.*?\}\}'):
        if Counter(re.findall(pattern, entry.msgid)) != Counter(re.findall(pattern, entry.msgstr)):
            issues.append((i, pattern))
    if tags(entry.msgid) != tags(entry.msgstr):
        issues.append((i, 'HTML tags'))
print(f'{len(catalog)} entries, {len(issues)} structural issues')
for issue in issues:
    print(issue)
raise SystemExit(bool(issues))
