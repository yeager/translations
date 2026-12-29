import json,collections,re,polib,subprocess,hashlib
from pathlib import Path
b=Path(__file__).parent;o=b/'darktable-user-491';o.mkdir(exist_ok=True)
original=subprocess.check_output(['git','-C','/tmp/translations-weblate-20261228','show','origin/main:Weblate/darktable/2026-12-22/2026-12-22-darktable-sv-reviewed.po'])
(o/'user-original.po').write_bytes(original)
u=polib.pofile(str(o/'user-original.po'))
v=polib.pofile(str(b/'darktable-followup-489/darktable-sv.po'))
key=lambda e:(e.msgctxt or '',e.msgid,e.msgid_plural)
d={key(e):e for e in v}
assert len(d)==len(v)==len(u) and all(key(e) in d for e in u)
keyword_fixes={
'tone mapping|view transform|display transform':'tonmappning|vytransformering|visningstransformering',
'diffusion|deconvolution|blur|sharpening|bloom|clarity|dehaze|denoise|inpaint|watercolor':'spridning|dekonvolution|oskärpa|skärpa|blomning|klarhet|avdimning|brusreducering|inmålning|vattenfärg',
'layer|stack|overlay':'lager|stack|överlagring',
'sat vs sat|saturation versus saturation|brilliance curve|satcurve':'mättnad mot mättnad|mättnad mot mättnad|briljanskurva|mättnadskurva',
}
changes=[];delta=polib.POFile();delta.metadata=u.metadata
for e in u:
 f=d[key(e)];new=keyword_fixes.get(e.msgid,f.msgstr);newplural=f.msgstr_plural
 if e.msgid=='false color' and new=='färger i falsk färgskala':new='falskfärg'
 if (e.msgstr,e.msgstr_plural)==(new,newplural):continue
 assert not e.msgid_plural,(e.msgid,e.msgstr_plural,newplural)
 changes.append({'context':e.msgctxt,'source':e.msgid,'before':e.msgstr,'after':new})
 e.msgstr=new
 delta.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=new,flags=e.flags))
u.save(str(o/'darktable-sv-merged.po'));delta.save(str(o/'darktable-sv-delta.po'))
(o/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(o/'provenance.json').write_text(json.dumps({'source':'https://github.com/yeager/translations/tree/main/Weblate/darktable/2026-12-22','original_sha256':hashlib.sha256(original).hexdigest(),'matched':len(u),'changed':len(changes),'untranslated':sum(not e.translated() for e in u),'fuzzy':sum(e.fuzzy for e in u)},ensure_ascii=False,indent=2)+'\n')
print(len(u),len(changes))
