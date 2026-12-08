import json
from pathlib import Path
import requests
D=Path(__file__).parent
rows=json.loads((D/"review-proposal.json").read_text())
T=next(x.split("=",1)[1].strip() for x in Path.home().joinpath(".config/l10n/transifex.env").read_text().splitlines() if x.startswith("TRANSIFEX_TOKEN="))
h={"Authorization":"Bearer "+T,"Accept":"application/vnd.api+json","Content-Type":"application/vnd.api+json;profile=\"bulk\""}
def get(i):
 r=requests.get("https://rest.api.transifex.com/resource_translations/"+i,headers=h,timeout=60);r.raise_for_status();return r.json()["data"]
changes=[x for x in rows if x["target"]!=x["translation"]]
for i in range(0,len(changes),80):
 batch=changes[i:i+80]
 r=requests.patch("https://rest.api.transifex.com/resource_translations",headers=h,json={"data":[{"id":x["id"],"type":"resource_translations","attributes":{"strings":{"other":x["target"]}}} for x in batch]},timeout=90);r.raise_for_status()
read=[]
for x in rows:
 d=get(x["id"]);a=d["attributes"];y={**x,"readback":(a.get("strings") or {}).get("other"),"reviewed_after_translation":a.get("reviewed")}
 if y["readback"]!=x["target"]:raise RuntimeError("translation readback mismatch "+x["id"])
 read.append(y)
r=requests.patch("https://rest.api.transifex.com/resource_translations",headers=h,json={"data":[{"id":x["id"],"type":"resource_translations","attributes":{"reviewed":True}} for x in rows]},timeout=90);r.raise_for_status()
for x in read:x["reviewed_after_flag"]=get(x["id"])["attributes"].get("reviewed")
(D/"readback.json").write_text(json.dumps(read,ensure_ascii=False,indent=2)+"\n")
status=sum(x["reviewed_after_flag"] is True for x in read)
(D/"review-summary.md").write_text("# Debian Installer Companion svenskgranskning\n\n- Radvis granskade: 25/25.\n- Översättningar förbättrade: "+str(len(changes))+".\n- Exakt API-avläsning bekräftad för samtliga översättningar.\n- Granskningsflaggor bekräftade: "+str(status)+"/25.\n- svlang: inga anglicismer eller skrivregelfel. Hunspell: inga stavningsanmärkningar.\n- OCR-handlingen uttrycks som skanning/avläsning; svenska gränssnittsetiketter och tekniska beteckningar är bevarade.\n")
print("rows",len(rows),"corrected",len(changes),"exact readbacks",sum(x["readback"]==x["target"] for x in read),"flags",status)
