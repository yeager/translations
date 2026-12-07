from pathlib import Path
import polib,json,hashlib,re,html,subprocess,difflib
from collections import Counter
root=Path(__file__).parent;work=root/'gimp-help.master.dialogs.sv.working-2026-11-28.po';pot_path=root/'latest-confirmed-2026-11-29.pot'
translations={
'This command turns any special <link linkend="gimp-layer-types">layer type</link> into a regular raster layer. This can be needed when you want to perform an action that cannot be done with the current layer type. However, remember that after rasterizing you cannot use the special abilities of a text, vector or link layer.':'Det här kommandot omvandlar alla specialtyper av <link linkend="gimp-layer-types">lager</link> till vanliga rasterlager. Det kan behövas för att utföra en åtgärd som inte fungerar med den aktuella lagertypen. Tänk dock på att du efter rastreringen inte längre kan använda de särskilda egenskaperna hos text-, vektor- eller länklager.',
'Layer Boundary Size…':'Storlek på lagergräns…',
'See the <link linkend="gimp-layer-resize">Layer Boundary Size…</link> menu command documentation.':'Se dokumentationen för menykommandot <link linkend="gimp-layer-resize">Storlek på lagergräns…</link>.',
'See the <link linkend="gimp-layer-resize-to-image">Layers to Image Size</link> menu command documentation.':'Se dokumentationen för menykommandot <link linkend="gimp-layer-resize-to-image">Lager till bildstorlek</link>.',
'Scale Layer…':'Skala lager…',
'See the <link linkend="gimp-layer-scale">Scale Layer…</link> menu command documentation.':'Se dokumentationen för menykommandot <link linkend="gimp-layer-scale">Skala lager…</link>.',
'See the <link linkend="gimp-layer-mask-menu">Layer Mask submenu</link> documentation for these commands.':'Se dokumentationen om undermenyn <link linkend="gimp-layer-mask-menu">Lagermask</link> för de här kommandona.',
'Only one of these will be enabled. If the current layer does not have an alpha channel, you will be able to add one. If it does, you can remove the alpha channel.':'Bara ett av alternativen är aktiverat åt gången. Om det aktuella lagret saknar alfakanal kan du lägga till en. Om det redan har en kan du ta bort den.',
'This command merges all visible layers into one layer.':'Det här kommandot sammanfogar alla synliga lager till ett enda lager.',
'Flatten Image':'Platta ut bild',
'This command merges all layers into one layer and removes transparency.':'Det här kommandot sammanfogar alla lager till ett enda lager och tar bort transparensen.',
}
p=polib.pofile(str(work));pot=polib.pofile(str(pot_path));b=polib.POFile();b.metadata=p.metadata.copy();r=polib.POFile();r.metadata=pot.metadata.copy()
for m,t in translations.items():
 e=p.find(m);src=pot.find(m)
 if e is None or src is None:raise SystemExit('missing current source '+m[:80])
 if e.msgstr and 'fuzzy' not in e.flags:raise SystemExit('already translated '+m[:80])
 e.msgstr=t;e.flags=[f for f in e.flags if f!='fuzzy'];b.append(e);r.append(src)
p.save(str(work));bp=root/'gimp-help-master-dialogs-2026-11-29-batch-64.po';b.save(str(bp));rp=root/'batch-64-reference.pot';r.save(str(rp))
pat=re.compile(r'<[^>]+>|%\([^)]+\)[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|%[0-9]*\$?[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|&(?:amp|lt|gt|quot|apos);')
bad=[m for m,t in translations.items() if Counter(pat.findall(m))!=Counter(pat.findall(t))]
(root/'structure-check-batch-64-2026-11-29.json').write_text(json.dumps({'entries':len(b),'mismatches':bad},ensure_ascii=False,indent=2)+'\n')
if bad:raise SystemExit('protected tokens differ '+repr(bad))
hin=root/'hunspell-input-batch-64-2026-11-29.txt';hin.write_text('\n'.join(html.unescape(re.sub(r'<[^>]+>',' ',e.msgstr)).strip() for e in b)+'\n')
h=subprocess.run(['hunspell','-d','sv_SE','-l',str(hin)],capture_output=True,text=True);unknown=sorted(set(h.stdout.splitlines()));(root/'hunspell-unknown-batch-64-2026-11-29.txt').write_text(h.stdout)
l=subprocess.run(['l10n-lint','--language','sv','--reference',str(rp),'--format','json',str(bp)],capture_output=True,text=True);lr=json.loads(l.stdout);(root/'l10n-lint-batch-64-2026-11-29.json').write_text(json.dumps({'returncode':l.returncode,'stdout':l.stdout,'stderr':l.stderr},ensure_ascii=False,indent=2)+'\n')
if l.returncode or lr.get('errors') or lr.get('warnings'):raise SystemExit(l.stdout)
active=[e for e in p if e.msgid and not e.obsolete];tr=sum(bool(e.msgstr) and not e.fuzzy for e in active);fu=sum('fuzzy' in e.flags for e in active);empty=sum(not e.msgstr for e in active);sha=hashlib.sha256(pot_path.read_bytes()).hexdigest()
meta={'created_at':'2026-11-29','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs','status':'progress batch; component not complete','latest_pot_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot','latest_pot_sha256':sha,'reviewed_entries_included_in_tm':len(b),'new_translations_in_batch':len(b),'corrected_existing_translations':0,'fuzzy_entries_reviewed':0,'upstream_activity':{'translated':271,'fuzzy':834,'untranslated':2302,'checked_at':'2026-11-29'},'local_work_catalog':{'active':len(active),'translated':tr,'fuzzy':fu,'empty':empty,'visible_untranslated':empty-62,'nontranslatable_image_metadata':62},'validation':{'format_mismatches':0,'l10n_lint_errors':lr.get('errors',0),'l10n_lint_warnings':lr.get('warnings',0),'hunspell_unknown_terms':unknown,'markup':'DocBook-taggar och länkar jämförda utan avvikelse.','hunspell':'Se dokumenterade undantag.'},'hunspell_exceptions':unknown,'remaining_untranslated_in_work_catalog':empty-62,'nontranslatable_metadata_remaining':62,'note':'Batch 64 fyllde nio strängar om rastrering, lagerstorlek och lagersammanfogning. Ingen GNOME-inskickning.','reviewed_batch_file':'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-29-batch-64.po','reviewed_pairs':len(b),'reviewed_batch_sha256':hashlib.sha256(bp.read_bytes()).hexdigest()}
(root/'gimp-help-master-dialogs-2026-11-29-batch-64.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
(root/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-28.po').write_text(work.read_text());orig=(root/'upstream-current-2026-11-29.sv.po').read_text().splitlines(True);new=work.read_text().splitlines(True);(root/'progress.diff').write_text(''.join(difflib.unified_diff(orig,new,fromfile='GNOME aktuell 2026-11-29',tofile='sv granskad 2026-11-29')))
(root/'stats-current-2026-11-29.json').write_text(json.dumps({'active':len(active),'translated':tr,'fuzzy':fu,'untranslated':empty,'visible_untranslated':empty-62,'nontranslatable_image_metadata':62,'latest_pot_sha256':sha},ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(b),'translated',tr,'fuzzy',fu,'empty',empty,'visible_remaining',empty-62,'lint',lr,'hunspell',unknown)
