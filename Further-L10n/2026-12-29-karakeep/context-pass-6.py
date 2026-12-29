from pathlib import Path
import json
p=Path(__file__).resolve().parent
for rel in ['apps/web/lib/i18n/locales/sv/translation.json','apps/mobile/lib/i18n/locales/sv.json']:
 f=p/'proposed'/rel
 d=json.loads(f.read_text())
 d['onboarding']['smart_lists_body']='Du väljer själv vad som hamnar i en manuell lista. En smart lista fylls automatiskt med allt som matchar ett filter, till exempel #ramen.'
 f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
