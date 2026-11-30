from pathlib import Path
import shutil,difflib,json
import polib
root=Path('/home/yeager/Dokument/ChatGPT/l10n/github-sync/translations/GNOME-granskning')
items=[
 ('gimp-help/master/using','gimp-help.master.using.sv.reviewed.po',
  'och ange dig själv som författare med <ulink','och ange ditt namn som upphovsperson till insticksmodulen med <ulink'),
 ('gstreamer/main/plugins-good','gstreamer.main.plugins-good.sv.reviewed.po',
  'det rätta GStreamer-tillägget för RTSP.','den rätta RTSP-insticksmodulen för GStreamer.'),
 ('networkmanager/main/po','networkmanager.main.sv.reviewed.po',
  'via inställningstillägget','via insticksmodulen för inställningar'),
]
for rel,name,old,new in items:
 d=root/rel;po=d/name;snap=d/(name+'.pre-insticksmodul-2026-11-29.po')
 if not snap.exists():shutil.copy2(po,snap)
 raw=po.read_text();
 if old not in raw:raise SystemExit(f'Missing phrase in {po}: {old}')
 po.write_text(raw.replace(old,new),encoding='utf-8')
 parsed=polib.pofile(str(po),encoding='utf-8')
 print(rel,len(parsed),parsed.metadata.get('Last-Translator'))
 original=next(iter(d.glob('*.original.po')))
 diff=''.join(difflib.unified_diff(original.read_text().splitlines(keepends=True),po.read_text().splitlines(keepends=True),fromfile=original.name,tofile=po.name))
 established=next(iter(d.glob('*.review.diff')),None)
 if established:(d/established.name).write_text(diff)
 termdiff=''.join(difflib.unified_diff(snap.read_text().splitlines(keepends=True),po.read_text().splitlines(keepends=True),fromfile=snap.name,tofile=po.name))
 (d/(name.replace('.reviewed.po','.insticksmodul-correction.diff'))).write_text(termdiff)
# Update progress correction and status audit files.
base=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/reviews/gnome-progress/plugin-term-sweep')
cor=base/'corrections.json'; rows=json.loads(cor.read_text())
new_entries=[
 ('gimp-help','master','gimp-help/master/using','gimp-help.master.using.sv.reviewed.po',[
  {'msgid':'If you like you can also add an extra help tip, by using <ulink url="https://developer.gimp.org/api/3.0/libgimp/method.Procedure.set_documentation.html">procedure.set_documentation</ulink>, and you can set your name as author of the plug-in by using <ulink url="https://developer.gimp.org/api/3.0/libgimp/method.Procedure.set_attribution.html">procedure.set_attribution</ulink>. ','context':None,'before':'Du kan också lägga till ett hjälptips med <ulink url="https://developer.gimp.org/api/3.0/libgimp/method.Procedure.set_documentation.html">procedure.set_documentation</ulink> och ange dig själv som författare med <ulink url="https://developer.gimp.org/api/3.0/libgimp/method.Procedure.set_attribution.html">procedure.set_attribution</ulink>.','after':'Du kan också lägga till ett hjälptips med <ulink url="https://developer.gimp.org/api/3.0/libgimp/method.Procedure.set_documentation.html">procedure.set_documentation</ulink> och ange ditt namn som upphovsperson till insticksmodulen med <ulink url="https://developer.gimp.org/api/3.0/libgimp/method.Procedure.set_attribution.html">procedure.set_attribution</ulink>.'}]),
 ('gstreamer','main','gstreamer/main/plugins-good','gstreamer.main.plugins-good.sv.reviewed.po',[
  {'msgid':'No supported stream was found. You might need to allow more transport protocols or may otherwise be missing the right GStreamer RTSP extension plugin.','context':None,'before':'Ingen ström som stöds hittades. Du kanske behöver tillåta fler transportprotokoll eller så saknar du kanske det rätta GStreamer-tillägget för RTSP.','after':'Ingen ström som stöds hittades. Du kanske behöver tillåta fler transportprotokoll eller så saknar du kanske den rätta RTSP-insticksmodulen för GStreamer.'}]),
 ('NetworkManager','main','networkmanager/main/po','networkmanager.main.sv.reviewed.po',[
  {'msgid':'The device is unmanaged by user decision via settings plugin ("unmanaged-devices" for keyfile or "NM_CONTROLLED=no" for ifcfg-rh)','context':None,'before':'Enheten hanteras inte av användaren via inställningstillägget ("unmanaged-devices" för nyckelfil eller "NM_CONTROLLED=no" för ifcfg-rh)','after':'Enheten har markerats som ohanterad av användaren via insticksmodulen för inställningar ("unmanaged-devices" för nyckelfil eller "NM_CONTROLLED=no" för ifcfg-rh)'}])]
for module,branch,path,reviewed,changes in new_entries:
 old=next((r for r in rows if r['path']==path and r['reviewed']==reviewed),None)
 if old:
  known={(c['msgid'],c.get('context')) for c in old['changes']}
  old['changes'].extend(c for c in changes if (c['msgid'],c.get('context')) not in known);old['changed']=len(old['changes'])
 else:rows.append({'module':module,'branch':branch,'path':path,'reviewed':reviewed,'changed':len(changes),'changes':changes})
cor.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
stp=base/'status.json';sts=json.loads(stp.read_text())
extra=[
 {'path':'gimp-help/master/using','reviewed':'gimp-help.master.using.sv.reviewed.po','module':'gimp-help','branch':'master','activity':'https://l10n.gnome.org/vertimus/gimp-help/master/using/sv/','latest_pot_sha256':'not refreshed in terminology-only sweep','pot_messages':1105,'upstream':{'percent':'100%','translated':1105,'fuzzy':0,'untranslated':0},'local_missing':0,'local_fuzzy':0,'local_empty':0,'nontranslatable_blank':0,'local_complete':True,'changed_total_vs_original':631,'plugin_term_changes':1,'upstream_translation_differences':1,'external_reservation':'','current_actions':'Previously uploaded 2026-11-26; local terminology correction not uploaded.','status':'Klar lokalt — lokal korrigering ej inskickad'},
 {'path':'gstreamer/main/plugins-good','reviewed':'gstreamer.main.plugins-good.sv.reviewed.po','module':'gstreamer','branch':'main','activity':'https://l10n.gnome.org/vertimus/gstreamer/main/plugins-good/sv/','latest_pot_sha256':'not refreshed in terminology-only sweep','pot_messages':104,'upstream':{'percent':'100%','translated':104,'fuzzy':0,'untranslated':0},'local_missing':0,'local_fuzzy':0,'local_empty':0,'nontranslatable_blank':0,'local_complete':True,'changed_total_vs_original':9,'plugin_term_changes':1,'upstream_translation_differences':1,'external_reservation':'','current_actions':'No current actions recorded in review archive.','status':'Klar lokalt'},
]
for x in extra:
 if not any(r['path']==x['path'] for r in sts):sts.append(x)
for x in sts:
 if x['path']=='networkmanager/main/po':x['plugin_term_changes']=6;x['changed_total_vs_original']=13;x['upstream_translation_differences']=26
stp.write_text(json.dumps(sts,ensure_ascii=False,indent=2)+'\n')
print('unique corrections',sum(r['changed'] for r in {(r['path'],r['reviewed']):r for r in rows}.values()),'catalogs',len({(r['path'],r['reviewed']) for r in rows}))
