import json
from pathlib import Path
rows=json.loads(Path('live-rows.json').read_text()); rows=[r for r in rows if r['resource'].endswith(':admin-manual')][550:600]
for i,r in enumerate(rows,551):print(f"\n{i}\t{r['translation_id']}\nEN: {r['source_forms'].get('other')}\nSV: {r['target_forms'].get('other')}")
