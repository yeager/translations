import json
from pathlib import Path
fixes = json.loads(Path(__file__).with_name('fixes.json').read_text())
print(f'{len(fixes)} reviewed messages in fixes.json')
