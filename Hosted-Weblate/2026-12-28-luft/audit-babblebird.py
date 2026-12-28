"""Read-only inventory of Luft's public Babblebird translation state."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess,json,datetime
root=Path(__file__).resolve().parent
base='https://babblebird.dev/api/projects/lantharos/luft'
def get(url):
 return json.loads(subprocess.check_output(['curl','-fsS','--retry','3','--max-time','35',url]))
areas=get(base+'/areas?lang=sv')
def area_rows(a):
 rows=[];url=base+'/areas/'+a['slug']+'/strings?lang=sv&filter=all'
 while url:
  d=get(url);rows.extend({k:r[k] for k in ['key','file','body','translation']} for r in d['rows'])
  for r in rows[-len(d['rows']):]:
   if r['translation']:r['translation']={k:r['translation'][k] for k in ['body','state','stale']}
  url=base+'/areas/'+a['slug']+'/strings?lang=sv&filter=all&after='+d['next'] if d['next'] else None
 return a['slug'],rows
with ThreadPoolExecutor(max_workers=4) as pool:
 snapshots=dict(pool.map(area_rows,areas))
out=Path('/tmp/luft-babblebird-live.json');out.write_text(json.dumps(snapshots,ensure_ascii=False))
report=[]
for a in areas:
 rows=snapshots[a['slug']]
 report.append({'area':a['slug'],'total':len(rows),'missing':sum(not r['translation'] for r in rows),'review':sum(bool(r['translation']) and r['translation']['state']=='review' for r in rows),'stale':sum(bool(r['translation']) and r['translation']['stale'] for r in rows)})
outdir=root/'qa/babblebird';outdir.mkdir(parents=True,exist_ok=True)
(outdir/'inventory.json').write_text(json.dumps({'checked_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'areas':report},ensure_ascii=False,indent=2)+'\n')
print(len(report),'areas',sum(x['total'] for x in report),'strings',sum(x['missing'] for x in report),'missing')
