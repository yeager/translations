import json
from pathlib import Path
import requests
D=Path(__file__).parent
rows=json.loads((D/"review-proposal.json").read_text())
x=next(x for x in rows if x["source"].startswith("Manage translation glossaries"))
token=next(v.split("=",1)[1].strip() for v in Path.home().joinpath(".config/l10n/transifex.env").read_text().splitlines() if v.startswith("TRANSIFEX_TOKEN="))
h={"Authorization":"Bearer "+token,"Accept":"application/vnd.api+json","Content-Type":"application/vnd.api+json;profile=\"bulk\""}
u="https://rest.api.transifex.com/resource_translations/"+x["id"]
r=requests.patch("https://rest.api.transifex.com/resource_translations",headers=h,json={"data":[{"id":x["id"],"type":"resource_translations","attributes":{"strings":{"other":x["target"]},"reviewed":True}}]},timeout=60);r.raise_for_status()
r=requests.get(u,headers=h,timeout=60);r.raise_for_status();a=r.json()["data"]["attributes"]
assert a["strings"]["other"]==x["target"] and a["reviewed"] is True
print("corrected term read back; reviewed=True")
