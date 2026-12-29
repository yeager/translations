import json,glob
from pathlib import Path
out=[]
for project,needle,targets in [
 ('curvemole--plugin-spe-manager','Warning: {count} converted spectrum has fit functions or a fit range',
 ['Varning: {count} konverterat spektrum har anpassningsfunktioner eller ett anpassningsintervall i den tidigare enheten. Ångra konverteringen eller kontrollera lägen, bredder, gränser och anpassningsintervallet innan du anpassar igen.',
 'Varning: {count} konverterade spektra har anpassningsfunktioner eller anpassningsintervall i den tidigare enheten. Ångra konverteringen eller kontrollera lägen, bredder, gränser och anpassningsintervallen innan du anpassar igen.']),
 ('nextcloud-budget--budget','All %n transaction on this page is selected.',
 ['%n transaktion på den här sidan är markerad.','Alla %n transaktioner på den här sidan är markerade.']),
 ('openexpress--openexpress','Dry run: nothing was written. Add --apply to write it.',
 ['Provkörning: inget skrevs. Lägg till --apply för att skriva det.','Provkörning: inget skrevs. Lägg till --apply för att skriva dem.'])
]:
 a=json.load(open('live-full-review-393/'+project+'.json'))
 u=next(x for x in a if x['source'][0].startswith(needle))
 assert len(u['source'])==len(u['target'])==len(targets)==2
 assert not u['approved']
 out.append(dict(url=u['url'],project=project,source=u['source'],before=u['target'],after=targets))
Path('plural-394-plan.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
