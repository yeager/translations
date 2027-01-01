from pathlib import Path
import polib,json
r=Path(__file__).parent
p=polib.pofile(str(r/'original.po'))
fix={
'app_name_basic_nightly':'F-Nightly Basic',
'onboarding_intro':'Din pålitliga källa till fria mobilappar med öppen källkod',
'onboarding_permission_doze_summary':'Kontrollera och installera uppdateringar när appen är stängd',
'my_apps_empty':'Endast appar som finns i förråd som tillhör %1$s visas här',
'repo_error_adding_archive':'Arkivförråd kan inte läggas till direkt. Tryck på förrådet i listan och aktivera arkivet där.',
'has_disallow_install_unknown_sources':'Den här användaren får inte lägga till okända källor. Det gäller även nya förråd',
}
changes=[];f=polib.POFile();f.metadata=p.metadata
for e in p:
 if e.msgctxt not in fix:continue
 v=fix[e.msgctxt];assert v!=e.msgstr
 changes.append(dict(context=e.msgctxt,source=e.msgid,before=e.msgstr,after=v))
 e.msgstr=v;f.append(e)
assert len(changes)==len(fix)
p.save(str(r/'submitted.po'));f.save(str(r/'focused.po'))
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
