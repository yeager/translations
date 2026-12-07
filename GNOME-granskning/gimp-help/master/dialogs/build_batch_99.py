from copy import deepcopy
from pathlib import Path
from collections import Counter
import hashlib,json,re,subprocess,html,polib
root=Path(__file__).parent;catalog=root/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po';upstream=root/'source/gimp-help.master.dialogs.2026-11-29-before-batch-99.sv.po';pot_path=root/'source/gimp-help.master.dialogs.2026-11-29-before-batch-99.pot'
t={
'This determines how your image will be saved.':'Det här avgör hur bilden sparas.',
'Only the currently selected layer will be exported.':'Endast det markerade lagret exporteras.',
'All visible layers will be merged and then exported.':'Alla synliga lager sammanfogas före exporten.',
'As cube map':'Som kubmappning',
'Your selected layer will be exported as a cube map. A cube map is a special layout of related textures, where each layer represents one side of a cube.':'Det markerade lagret exporteras som en kubmappning. En kubmappning är en särskild layout med relaterade texturer där varje lager motsvarar en sida av en kub.',
'A Cube Map requires six layers that are all the same size, with or without transparency. Each layer must have one of the correct identifiers at the end of the layer name.':'En kubmappning kräver sex lager av samma storlek, med eller utan genomskinlighet. Namnet på varje lager måste sluta med en av de giltiga identifierarna.',
'These identifiers are <quote>Front</quote>, <quote>Back</quote>, <quote>Left</quote>, <quote>Right</quote>, <quote>Top</quote>, <quote>Bottom</quote>. For example your layers could be named: <quote>woodland_front</quote>, <quote>woodland_back</quote>, etc.':'Identifierarna är <quote>Front</quote>, <quote>Back</quote>, <quote>Left</quote>, <quote>Right</quote>, <quote>Top</quote> och <quote>Bottom</quote>. Till exempel kan lagren heta: <quote>woodland_front</quote>, <quote>woodland_back</quote> och så vidare.',
'This setting is only enabled when the above conditions are met.':'Inställningen är bara tillgänglig när villkoren ovan är uppfyllda.',
'As volume map':'Som volymmappning',
'Your selected layer will be exported as a volume map. A volume map is similar to a cube map, but the textures are not expected to be part of a cube, so no fixed number of layers are required.':'Det markerade lagret exporteras som en volymmappning. Den liknar en kubmappning, men texturerna behöver inte ingå i en kub. Därför krävs inte ett bestämt antal lager.',
'A Volume Maps also requires all layers to have the same size, with or without transparency. However, you are not limited to the number of layers you want to use and no special naming of layers is required.':'En volymmappning kräver också att alla lager har samma storlek, med eller utan genomskinlighet. Du kan använda valfritt antal lager och behöver inte ge dem några särskilda namn.',
'As texture array':'Som texturarray',
'Your image will be exported as a texture array. Only layers that have the same size as the image will be exported. This stores a collection of textures in one image.':'Bilden exporteras som en texturarray. Bara lager som har samma storlek som bilden exporteras. Det gör att en samling texturer lagras i en och samma bild.',
'This setting is only enabled when there are at least two layers.':'Inställningen är bara tillgänglig om det finns minst två lager.',
'Flip image vertically on export':'Vänd bild vertikalt vid export',
'Some game engines require the image to be turned upside down. Enabling this setting will do that for you.':'Vissa spelmotorer kräver att bilden vänds upp och ned. Aktivera den här inställningen för att göra det.',
'Mipmaps':'Mipmap-bilder',
'Mipmaps are reduced size versions of the same image where each mipmap is half the width and height of the previous one. Often used in game engines to improve loading in scenes where the object is located far away.':'Mipmap-bilder är nedskalade versioner av samma bild. Varje version är hälften så bred och hög som den föregående. Spelmotorer använder dem ofta för att snabba upp visningen av objekt på långt håll.',
'No mipmaps':'Inga mipmap-bilder',
'No mipmaps are added to the exported image.':'Inga mipmap-bilder läggs till i den exporterade bilden.',
'Generate mipmaps':'Generera mipmap-bilder',
'New mipmaps are created and added to the exported image.':'Nya mipmap-bilder skapas och läggs till i den exporterade bilden.',
'Use existing mipmaps':'Använd befintliga mipmap-bilder',
'Already available mipmaps in your image will be reused and added to the exported image. This will only be enabled if the correct number of mipmaps using the expected sizes are available.':'Befintliga mipmap-bilder i bilden återanvänds och läggs till i den exporterade bilden. Alternativet är bara tillgängligt om det finns rätt antal mipmap-bilder i de förväntade storlekarna.',
'When checked, this uses the below specified indexed color for setting transparency in the exported image. This setting is only enabled when your image is in indexed mode.':'Om det här är markerat används den indexerade färgen nedan för att ange genomskinlighet i den exporterade bilden. Inställningen är bara tillgänglig när bilden är i indexerat läge.',
'When the previous setting is checked and enabled, this lets you specify which palette index should be used for transparency in the exported image.':'När föregående inställning är markerad och tillgänglig kan du ange vilket palettindex som ska användas för genomskinlighet i den exporterade bilden.',
'The following options are only enabled when you are adding mipmaps to your image.':'Följande alternativ är bara tillgängliga när du lägger till mipmap-bilder i bilden.',
'This setting determines which filter will be used for interpolation when downsizing your image to create a mipmap.':'Inställningen avgör vilket filter som används för interpolering när bilden skalas ned för att skapa mipmap-bilder.',
'No filtering is applied to create the mipmap. This can cause visual anomalies such as excessively sharp edges and stair-stepping artifacts.':'Ingen filtrering används när mipmap-bilden skapas. Det kan orsaka synliga avvikelser, till exempel överdrivet skarpa kanter och trappstegsartefakter.',
'Nearest':'Närmaste',
'This is a bilinear filter, may enable better switching between mipmaps.':'Det här är ett bilinjärt filter som kan ge bättre övergångar mellan mipmap-bilder.',
}
full=polib.pofile(str(catalog));u=polib.pofile(str(upstream));pot=polib.pofile(str(pot_path));fm={e.msgid:e for e in full if e.msgid and not e.obsolete};um={e.msgid:e for e in u if e.msgid and not e.obsolete};pm={e.msgid:e for e in pot if e.msgid and not e.obsolete}
if len(t)!=31:raise SystemExit(f'Expected 31, got {len(t)}')
b=polib.POFile();b.metadata=u.metadata.copy();o=polib.POFile();o.metadata=u.metadata.copy()
for src,target in t.items():
 if src not in fm or src not in um or src not in pm:raise SystemExit('Missing '+src[:90])
 e=fm[src]
 if e.msgstr or e.fuzzy:raise SystemExit('Already filled '+src[:90])
 e.msgstr=target;b.append(deepcopy(e));o.append(um[src])
bp=root/'gimp-help-master-dialogs-2026-11-29-batch-99.po';b.save(str(bp));o.save(str(root/'gimp-help-master-dialogs-2026-11-29-batch-99-original.po'))
prot=re.compile(r'<[^>]+>|https?://[^\s<>]+|&(?:amp|lt|gt|quot|apos);|%(?:\d+\$)?[-+#0]*\d*(?:\.\d+)?[diouxXeEfFgGcrsa%]');bad=[e.msgid for e in b if Counter(prot.findall(pm[e.msgid].msgid))!=Counter(prot.findall(e.msgstr))];(root/'structure-check-batch-99-2026-11-29.json').write_text(json.dumps({'entries':len(b),'mismatches':bad},ensure_ascii=False,indent=2)+'\n')
if bad:raise SystemExit('format mismatch '+repr(bad))
hi=root/'hunspell-input-batch-99-2026-11-29.txt';hi.write_text('\n'.join(html.unescape(re.sub(r'<[^>]+>',' ',e.msgstr)) for e in b)+'\n');h=subprocess.run(['hunspell','-d','sv_SE','-l',str(hi)],capture_output=True,text=True,check=True);unknown=sorted(set(h.stdout.splitlines()));(root/'hunspell-unknown-batch-99-2026-11-29.txt').write_text(h.stdout)
ref=polib.POFile();ref.metadata=pot.metadata.copy()
for e in b:ref.append(pm[e.msgid])
rp=root/'batch-99-reference.pot';ref.save(str(rp));l=subprocess.run(['l10n-lint','--language','sv','--reference',str(rp),'--format','json',str(bp)],capture_output=True,text=True);(root/'l10n-lint-batch-99-2026-11-29.txt').write_text(l.stdout+(l.stderr or ''));lr=json.loads(l.stdout)
if l.returncode or lr.get('errors') or lr.get('warnings'):raise SystemExit(l.stdout)
active=[e for e in full if e.msgid and not e.obsolete];tr=sum(bool(e.msgstr) and not e.fuzzy for e in active);fu=sum(e.fuzzy for e in active);empty=sum(not e.msgstr for e in active)
full.save(str(catalog));full.save(str(root/'gimp-help.master.dialogs.sv.working-2026-11-29.po'));(root/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po').write_text(str(full),encoding='utf8');new=sum(e.msgid!=e.msgstr for e in b)
meta={'created_at':'2026-11-29','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs','status':'progress batch; component not complete','latest_pot_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot','latest_pot_sha256':hashlib.sha256(pot_path.read_bytes()).hexdigest(),'reviewed_entries_included_in_tm':new,'new_translations_in_batch':new,'entries_filled_in_batch':len(b),'corrected_existing_translations':0,'fuzzy_entries_reviewed':0,'upstream_activity':{'translated':271,'fuzzy':834,'untranslated':2302,'checked_at':'2026-11-29'},'local_work_catalog':{'active':len(active),'translated':tr,'fuzzy':fu,'empty':empty,'visible_untranslated':empty-62,'nontranslatable_image_metadata':62},'validation':{'format_mismatches':0,'l10n_lint_errors':lr.get('errors',0),'l10n_lint_warnings':lr.get('warnings',0),'hunspell_unknown_terms':unknown,'markup':'DocBook tags and identifiers preserved; layer-name suffix identifiers left in English.','hunspell':'Exceptions to be manually documented.'},'hunspell_exceptions':unknown,'remaining_untranslated_in_work_catalog':empty-62,'nontranslatable_metadata_remaining':62,'note':'Batch 99 granskade 31 poster om DDS-lager, kub-/volymmappningar, texturarrayer och mipmap-bilder. Obligatoriska suffix och tekniska termer bevarades. Ingen GNOME-inskickning.','reviewed_batch_file':'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-29-batch-99.po','reviewed_pairs':new,'reviewed_batch_sha256':hashlib.sha256(bp.read_bytes()).hexdigest()}
(root/'gimp-help-master-dialogs-2026-11-29-batch-99.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'reviewed':len(b),'new':new,'translated':tr,'fuzzy':fu,'empty':empty,'visible_remaining':empty-62,'hunspell':unknown,'lint':lr},ensure_ascii=False))
