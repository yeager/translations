from pathlib import Path
import polib,json,hashlib,re,html,subprocess,difflib
from collections import Counter
root=Path(__file__).parent;work=root/'gimp-help.master.dialogs.sv.working-2026-11-28.po';pot_path=root/'latest-confirmed-2026-11-29.pot'
translations={
'When checked, ICT (Irreversible Color Transform) compression will be used instead of RCT (Reversible Color Transform). ICT can cause rounding errors, which means it is lossy, contrary to RCT.':'När alternativet är markerat används ICT-komprimering (irreversibel färgtransformering) i stället för RCT (reversibel färgtransformering). ICT kan orsaka avrundningsfel och är därför en förstörande komprimeringsmetod, till skillnad från RCT.',
'Set this to the number of resolutions you want to be stored in your image. This adds reduced size images for faster loading.':'Ange hur många upplösningsnivåer som ska lagras i bilden. Då läggs även bilder med lägre upplösning till, så att bilden kan läsas in snabbare.',
'This defines how image data is organized in the JPEG 2000 codestream, allowing you to prioritize progressive viewing by quality, resolution or component. The letters stand for Layer, Resolution, Component, Position.':'Det här anger hur bilddata ordnas i JPEG 2000-kodströmmen och låter dig prioritera den progressiva visningen efter kvalitet, upplösning eller komponent. Bokstäverna anger ordningen lager, upplösningsnivå, komponent och position.',
'LRCP':'LRCP',
'The default. Shows quality layers first, then resolution, then components, then spatial positions (good for gradual quality increase).':'Standardalternativet. Visar först kvalitetslager, sedan upplösning, därefter komponenter och sist positioner i bilden. Det passar när kvaliteten ska förbättras gradvis.',
'RLCP':'RLCP',
'Shows all data for the lowest resolution, then adds layers, then moves to the next resolution level.':'Visar alla data för den lägsta upplösningen, lägger sedan till lager och går därefter vidare till nästa upplösningsnivå.',
'PCRL':'PCRL',
'Shows full resolution tiles first, then fills in layers, good for fast preview.':'Visar först bildblock med full upplösning och fyller sedan på med lager. Det passar för snabb förhandsvisning.',
'RPCL':'RPCL',
'Focuses on spatial detail within a tile first.':'Prioriterar först rumsliga detaljer inom ett bildblock.',
'CPRL':'CPRL',
'Focuses on full data for one component before moving to the next.':'Visar först alla data för en komponent och går sedan vidare till nästa.',
'Select the compliance profile you require for your image.':'Välj den kompatibilitetsprofil som du behöver för bilden.',
'The default conforms to the basic standard functionality for JPEG 2000 images.':'Standardprofilen uppfyller de grundläggande funktionskraven för JPEG 2000-bilder.',
'Cinema2K (24 FPS)':'Cinema2K (24 bilder/s)',
'Generates a codestream compliant with the Digital Cinema Specifications for 2K resolution content at 24 FPS.':'Skapar en kodström som uppfyller Digital Cinema Specifications för 2K-innehåll med 24 bilder/s.',
'Cinema2K (48 FPS)':'Cinema2K (48 bilder/s)',
'Generates a codestream compliant with the Digital Cinema Specifications for 2K resolution content at 48 FPS.':'Skapar en kodström som uppfyller Digital Cinema Specifications för 2K-innehåll med 48 bilder/s.',
'Cinema4K (24 FPS)':'Cinema4K (24 bilder/s)',
'Generates a codestream compliant with the Digital Cinema Specifications for 4K resolution content at 24 FPS.':'Skapar en kodström som uppfyller Digital Cinema Specifications för 4K-innehåll med 24 bilder/s.',
}
p=polib.pofile(str(work));pot=polib.pofile(str(pot_path));b=polib.POFile();b.metadata=p.metadata.copy();r=polib.POFile();r.metadata=pot.metadata.copy()
for m,t in translations.items():
 e=p.find(m);src=pot.find(m)
 if e is None or src is None:raise SystemExit('missing current source '+m[:90])
 if e.msgstr and 'fuzzy' not in e.flags:raise SystemExit('already translated '+m[:90])
 e.msgstr=t;e.flags=[f for f in e.flags if f!='fuzzy'];b.append(e);r.append(src)
p.save(str(work));bp=root/'gimp-help-master-dialogs-2026-11-29-batch-66.po';b.save(str(bp));rp=root/'batch-66-reference.pot';r.save(str(rp))
pat=re.compile(r'<[^>]+>|%\([^)]+\)[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|%[0-9]*\$?[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|&(?:amp|lt|gt|quot|apos);')
bad=[m for m,t in translations.items() if Counter(pat.findall(m))!=Counter(pat.findall(t))]
(root/'structure-check-batch-66-2026-11-29.json').write_text(json.dumps({'entries':len(b),'mismatches':bad},ensure_ascii=False,indent=2)+'\n')
if bad:raise SystemExit('protected tokens differ '+repr(bad))
hin=root/'hunspell-input-batch-66-2026-11-29.txt';hin.write_text('\n'.join(html.unescape(re.sub(r'<[^>]+>',' ',e.msgstr)).strip() for e in b)+'\n')
h=subprocess.run(['hunspell','-d','sv_SE','-l',str(hin)],capture_output=True,text=True);unknown=sorted(set(h.stdout.splitlines()));(root/'hunspell-unknown-batch-66-2026-11-29.txt').write_text(h.stdout)
l=subprocess.run(['l10n-lint','--language','sv','--reference',str(rp),'--format','json',str(bp)],capture_output=True,text=True);lr=json.loads(l.stdout);(root/'l10n-lint-batch-66-2026-11-29.json').write_text(json.dumps({'returncode':l.returncode,'stdout':l.stdout,'stderr':l.stderr},ensure_ascii=False,indent=2)+'\n')
if l.returncode or lr.get('errors') or lr.get('warnings'):raise SystemExit(l.stdout)
active=[e for e in p if e.msgid and not e.obsolete];tr=sum(bool(e.msgstr) and not e.fuzzy for e in active);fu=sum('fuzzy' in e.flags for e in active);empty=sum(not e.msgstr for e in active);sha=hashlib.sha256(pot_path.read_bytes()).hexdigest()
meta={'created_at':'2026-11-29','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs','status':'progress batch; component not complete','latest_pot_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot','latest_pot_sha256':sha,'reviewed_entries_included_in_tm':len(b),'new_translations_in_batch':len(b),'corrected_existing_translations':0,'fuzzy_entries_reviewed':0,'upstream_activity':{'translated':271,'fuzzy':834,'untranslated':2302,'checked_at':'2026-11-29'},'local_work_catalog':{'active':len(active),'translated':tr,'fuzzy':fu,'empty':empty,'visible_untranslated':empty-62,'nontranslatable_image_metadata':62},'validation':{'format_mismatches':0,'l10n_lint_errors':lr.get('errors',0),'l10n_lint_warnings':lr.get('warnings',0),'hunspell_unknown_terms':unknown,'markup':'Placeholders, markup and identifiers preserved; no mismatches.','hunspell':'See documented terminology exceptions if any.'},'hunspell_exceptions':unknown,'remaining_untranslated_in_work_catalog':empty-62,'nontranslatable_metadata_remaining':62,'note':'Batch 66 fyllde 21 strängar om JPEG 2000-komprimering och profiler. Ingen GNOME-inskickning.','reviewed_batch_file':'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-29-batch-66.po','reviewed_pairs':len(b),'reviewed_batch_sha256':hashlib.sha256(bp.read_bytes()).hexdigest()}
(root/'gimp-help-master-dialogs-2026-11-29-batch-66.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
(root/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-28.po').write_text(work.read_text());orig=(root/'upstream-current-2026-11-29.sv.po').read_text().splitlines(True);new=work.read_text().splitlines(True);(root/'progress.diff').write_text(''.join(difflib.unified_diff(orig,new,fromfile='GNOME aktuell 2026-11-29',tofile='sv granskad 2026-11-29')))
(root/'stats-current-2026-11-29.json').write_text(json.dumps({'active':len(active),'translated':tr,'fuzzy':fu,'untranslated':empty,'visible_untranslated':empty-62,'nontranslatable_image_metadata':62,'latest_pot_sha256':sha},ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(b),'translated',tr,'fuzzy',fu,'empty',empty,'visible_remaining',empty-62,'lint',lr,'hunspell',unknown)
