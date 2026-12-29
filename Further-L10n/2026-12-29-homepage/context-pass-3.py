from pathlib import Path
import json
p=Path(__file__).resolve().parent/'proposed/public/locales/sv/common.json'
d=json.loads(p.read_text())
d['resources']['uptime']='Upptid'
d['glances']['uptime']='Upptid'
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
