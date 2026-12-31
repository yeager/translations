"""Classify generic API-key findings without emitting their matched text."""
import subprocess,json,re
from pathlib import Path
r=Path(__file__).resolve().parent
p=subprocess.run(['gitleaks','dir',str(r),'--no-banner','--redact=0','--report-format','json','--report-path','/dev/stdout'],capture_output=True,check=False)
findings=json.loads(p.stdout)
keys={x['key'] for x in json.loads((r/'ledger.json').read_text())}
known=[f for f in findings if f['RuleID']=='generic-api-key' and f['Secret'] in keys and re.fullmatch(r'wmo\.\d+-(?:day|night)',f['Secret'])]
report={'findings':len(findings),'public_weather_locale_keys':len(known),'unclassified':len(findings)-len(known)}
(r/'gitleaks-triage.json').write_text(json.dumps(report,indent=2)+'\n')
print(report)
assert len(known)==len(findings)
