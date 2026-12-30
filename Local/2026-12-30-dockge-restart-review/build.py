from pathlib import Path
import csv,difflib,json,sys,polib
r=Path(__file__).resolve().parent
repo=Path(sys.argv[1])
en=json.loads((repo/'frontend/src/lang/en.json').read_text())
sv=json.loads((r/'baseline.sv-SE.json').read_text())
live=(repo/'frontend/src/lang/sv-SE.json').read_text()
fix={
'restartPolicyAlways':'Starta alltid om automatiskt',
'restartPolicyUnlessStopped':'Starta om utom vid manuellt stopp',
'restartPolicyOnFailure':'Starta om automatiskt vid fel',
'restartPolicyNo':'Starta inte om automatiskt',
'currentEndpoint':'Den här instansen',
}
p=polib.POFile();p.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
with (r/'changes.tsv').open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t');w.writerow(['key','english','before','after'])
    for k,v in fix.items():
        w.writerow([k,en[k],sv[k],v]);sv[k]=v
        p.append(polib.POEntry(msgctxt=k,msgid=en[k],msgstr=v))
p.save(str(r/'delta.po'))
text=json.dumps(sv,ensure_ascii=False,indent=2)+'\n'
(r/'sv-SE.json').write_text(text)
(r/'review.patch').write_text(''.join(difflib.unified_diff(live.splitlines(True),text.splitlines(True),fromfile='a/frontend/src/lang/sv-SE.json',tofile='b/frontend/src/lang/sv-SE.json')))
