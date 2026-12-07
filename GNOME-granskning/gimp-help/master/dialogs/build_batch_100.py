from copy import deepcopy
from pathlib import Path
from collections import Counter
import hashlib,json,re,subprocess,html,polib
root=Path(__file__).parent;catalog=root/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po';upstream=root/'source/gimp-help.master.dialogs.2026-11-29-before-batch-100.sv.po';pot_path=root/'source/gimp-help.master.dialogs.2026-11-29-before-batch-100.pot'
t={
'Box':'Ruta',
'This is a polyphase box filter. Outside of the <guilabel>Lanczos</guilabel> and <guilabel>Kaiser</guilabel> filters, it’s a good choice for most cases and also much faster than other filters.':'Det här är ett polyfasfilter med rektangulär kärna. Bortsett från <guilabel>Lanczos</guilabel> och <guilabel>Kaiser</guilabel> är det ett bra val i de flesta fall och dessutom mycket snabbare än andra filter.',
'This uses a triangle filter. The kernel has a larger width and thus produces blurrier results than the <guilabel>Box</guilabel> filter.':'Det här använder ett triangelfilter. Kärnan är bredare och ger därför mer oskärpa än filtret <guilabel>Ruta</guilabel>.',
'Quadratic':'Kvadratisk',
'This is a gaussian type filter.':'Det här är ett gaussiskt filter.',
'B-Spline':'B-spline',
'This is a trilinear filter.':'Det här är ett trilineärt filter.',
'Mitchell':'Mitchell',
'This filter is used primarily to reduce loss of detail while upsampling.':'Filtret används främst för att minska detaljförlust vid uppskalning.',
'Catmull-Rom':'Catmull-Rom',
'Lanczos':'Lanczos',
'This is similar to the <guilabel>Kaiser</guilabel> filter. The results are usually indistinguishable between the two. Lanczos may handle ringing and artifacts better. This filter can be further tweaked using the <guilabel>Wrap mode</guilabel> setting.':'Det här liknar filtret <guilabel>Kaiser</guilabel> och resultaten går oftast inte att skilja åt. Lanczos kan hantera ringningar och artefakter bättre. Filtret kan finjusteras med inställningen <guilabel>Övergångsläge</guilabel>.',
'Kaiser':'Kaiser',
'This filter is generally considered the best choice for downsampling, but in order to obtain best results it is advisable to experiment with the <guilabel>Wrap mode</guilabel> setting. Otherwise the resulting images could suffer from fringing artifacts or the result may not be as sharp as desired.':'Det här filtret anses i allmänhet vara bäst för nedskalning. Prova gärna olika värden för <guilabel>Övergångsläge</guilabel> för att få bästa resultat. Annars kan bilderna få fransartefakter eller bli mindre skarpa än önskat.',
'When evaluating the color of texels that are near the border, most of the filters usually sample outside of the texture. This setting determines how these samples are handled.':'När färgen på texlar nära kanten beräknas hämtar de flesta filter vanligtvis färgdata utanför texturen. Den här inställningen avgör hur sådana sampel hanteras.',
'This generally looks good enough. Often better results can be achieved by explicitly specifying one of the next modes.':'Det här ser oftast tillräckligt bra ut. Ofta blir resultatet bättre om du uttryckligen väljer något av de följande lägena.',
'Mirroring is used for many other image processing operations, like normal map generation, and is generally considered the best option. It takes the data from the other side of the image.':'Spegelvändning används även i många andra bildbehandlingsoperationer, till exempel när normalkartor skapas, och anses i allmänhet vara det bästa alternativet. Bilddata hämtas då från den motsatta sidan.',
'Repeat':'Upprepa',
'This takes the data outside the edges from the value just inside it.':'Utanför kanterna används värdet från bildpunkten precis innanför kanten.',
'Clamp':'Begränsa',
'This clamps the data outside the edges to the values at the edges.':'Utanför kanterna används värdena från själva kanterna.',
'Apply gamma correction':'Tillämpa gammakorrigering',
'When checked, uses gamma correction for mipmap filtering. This adjusts the reflectiveness of an object while also making the entire image lighter or darker, depending on the value used below.':'Om det här är markerat används gammakorrigering vid filtrering av mipmap-bilder. Den justerar objektets reflektionsförmåga och gör samtidigt hela bilden ljusare eller mörkare, beroende på värdet nedan.',
'Use sRGB colorspace for gamma correction':'Använd sRGB-färgrymd för gammakorrigering',
'When checked, uses the sRGB color space for gamma correction of mipmaps.':'Om det här är markerat används sRGB-färgrymden för gammakorrigering av mipmap-bilder.',
'Gamma':'Gamma',
'You can set the desired <guilabel>Gamma</guilabel> value to be used for gamma correction here.':'Här kan du ange önskat värde för <guilabel>Gamma</guilabel> vid gammakorrigeringen.',
'Preserve alpha test coverage':'Behåll alfatesttäckning',
'When checked, this preserves alpha test coverage for alpha channel maps, based on a threshold set below.':'Om det här är markerat bevaras alfatesttäckningen för alfakanalmappningar utifrån tröskelvärdet nedan.',
'Alpha test threshold':'Tröskelvärde för alfatest',
'The threshold value to be used for preserving test coverage of alpha channels.':'Tröskelvärdet som används för att bevara alfatesttäckningen för alfakanaler.',
}
full=polib.pofile(str(catalog));u=polib.pofile(str(upstream));pot=polib.pofile(str(pot_path));fm={e.msgid:e for e in full if e.msgid and not e.obsolete};um={e.msgid:e for e in u if e.msgid and not e.obsolete};pm={e.msgid:e for e in pot if e.msgid and not e.obsolete}
if len(t)!=31:raise SystemExit(f'Expected 31, got {len(t)}')
b=polib.POFile();b.metadata=u.metadata.copy();o=polib.POFile();o.metadata=u.metadata.copy()
for src,target in t.items():
 if src not in fm or src not in um or src not in pm:raise SystemExit('Missing '+src[:90])
 e=fm[src]
 if e.msgstr or e.fuzzy:raise SystemExit('Already filled '+src[:90])
 e.msgstr=target;b.append(deepcopy(e));o.append(um[src])
bp=root/'gimp-help-master-dialogs-2026-11-29-batch-100.po';b.save(str(bp));o.save(str(root/'gimp-help-master-dialogs-2026-11-29-batch-100-original.po'))
prot=re.compile(r'<[^>]+>|https?://[^\s<>]+|&(?:amp|lt|gt|quot|apos);|%(?:\d+\$)?[-+#0]*\d*(?:\.\d+)?[diouxXeEfFgGcrsa%]');bad=[e.msgid for e in b if Counter(prot.findall(pm[e.msgid].msgid))!=Counter(prot.findall(e.msgstr))];(root/'structure-check-batch-100-2026-11-29.json').write_text(json.dumps({'entries':len(b),'mismatches':bad},ensure_ascii=False,indent=2)+'\n')
if bad:raise SystemExit('format mismatch '+repr(bad))
hi=root/'hunspell-input-batch-100-2026-11-29.txt';hi.write_text('\n'.join(html.unescape(re.sub(r'<[^>]+>',' ',e.msgstr)) for e in b)+'\n');h=subprocess.run(['hunspell','-d','sv_SE','-l',str(hi)],capture_output=True,text=True,check=True);unknown=sorted(set(h.stdout.splitlines()));(root/'hunspell-unknown-batch-100-2026-11-29.txt').write_text(h.stdout)
ref=polib.POFile();ref.metadata=pot.metadata.copy()
for e in b:ref.append(pm[e.msgid])
rp=root/'batch-100-reference.pot';ref.save(str(rp));l=subprocess.run(['l10n-lint','--language','sv','--reference',str(rp),'--format','json',str(bp)],capture_output=True,text=True);(root/'l10n-lint-batch-100-2026-11-29.txt').write_text(l.stdout+(l.stderr or ''));lr=json.loads(l.stdout)
if l.returncode or lr.get('errors') or lr.get('warnings'):raise SystemExit(l.stdout)
active=[e for e in full if e.msgid and not e.obsolete];tr=sum(bool(e.msgstr) and not e.fuzzy for e in active);fu=sum(e.fuzzy for e in active);empty=sum(not e.msgstr for e in active)
full.save(str(catalog));full.save(str(root/'gimp-help.master.dialogs.sv.working-2026-11-29.po'));(root/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po').write_text(str(full),encoding='utf8');new=sum(e.msgid!=e.msgstr for e in b)
meta={'created_at':'2026-11-29','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs','status':'progress batch; component not complete','latest_pot_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot','latest_pot_sha256':hashlib.sha256(pot_path.read_bytes()).hexdigest(),'reviewed_entries_included_in_tm':new,'new_translations_in_batch':new,'entries_filled_in_batch':len(b),'corrected_existing_translations':0,'fuzzy_entries_reviewed':0,'upstream_activity':{'translated':271,'fuzzy':834,'untranslated':2302,'checked_at':'2026-11-29'},'local_work_catalog':{'active':len(active),'translated':tr,'fuzzy':fu,'empty':empty,'visible_untranslated':empty-62,'nontranslatable_image_metadata':62},'validation':{'format_mismatches':0,'l10n_lint_errors':lr.get('errors',0),'l10n_lint_warnings':lr.get('warnings',0),'hunspell_unknown_terms':unknown,'markup':'DocBook tags and GUI labels preserved.','hunspell':'Exceptions to be manually documented.'},'hunspell_exceptions':unknown,'remaining_untranslated_in_work_catalog':empty-62,'nontranslatable_metadata_remaining':62,'note':'Batch 100 granskade 31 poster om mipmap-filter, kantövergång och gammakorrigering i DDS-exporten. Standardiserade filter- och modellnamn bevarades. Ingen GNOME-inskickning.','reviewed_batch_file':'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-29-batch-100.po','reviewed_pairs':new,'reviewed_batch_sha256':hashlib.sha256(bp.read_bytes()).hexdigest()}
(root/'gimp-help-master-dialogs-2026-11-29-batch-100.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'reviewed':len(b),'new':new,'translated':tr,'fuzzy':fu,'empty':empty,'visible_remaining':empty-62,'hunspell':unknown,'lint':lr},ensure_ascii=False))
