"""Export reviewed Fluent catalogs as a patch against the pinned Luft revision."""
from pathlib import Path
import difflib
import json
import subprocess

root = Path(__file__).resolve().parent
source = Path('/tmp/luft-source')
revision = '8f8003c74176ba182f045b71d187eccc0b66a580'
assert subprocess.check_output(['git', '-C', str(source), 'rev-parse', 'HEAD'], text=True).strip() == revision
manifest = json.loads((root / 'supplements/manifest.json').read_text())
patch = []
for slug, en in sorted(manifest.items()):
    target = en.replace('/en/', '/sv/')
    assert target != en
    oldpath = source / target
    old = oldpath.read_text() if oldpath.exists() else ''
    new = (root / 'reviewed/supplements' / slug / 'locales/sv/messages.ftl').read_text()
    if old == new:
        continue
    patch.append(f'diff --git a/{target} b/{target}\n')
    if not oldpath.exists():
        patch.append('new file mode 100644\n')
    patch.extend(difflib.unified_diff(old.splitlines(keepends=True), new.splitlines(keepends=True),
        fromfile=f'a/{target}' if oldpath.exists() else '/dev/null', tofile=f'b/{target}'))
out = root / 'luft-sv.patch'
out.write_text(''.join(patch))
subprocess.run(['git', '-C', str(source), 'apply', '--check', str(out)], check=True)
print(out, len(manifest), 'catalogs; git apply --check passed')
