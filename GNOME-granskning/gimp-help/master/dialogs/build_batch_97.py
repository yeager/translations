from copy import deepcopy
from pathlib import Path
from collections import Counter
import hashlib,json,re,subprocess,html
import polib
root=Path(__file__).parent;catalog=root/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po';upstream=root/'source/gimp-help.master.dialogs.2026-11-29-before-batch-97.sv.po';pot_path=root/'source/gimp-help.master.dialogs.2026-11-29-before-batch-97.pot'
t={
'The <ulink url="https://en.wikipedia.org/wiki/DirectDraw_Surface">DDS</ulink> file format is often used in games for storing textures and environment maps. It supports both compressed and uncompressed textures.':'Filformatet <ulink url="https://en.wikipedia.org/wiki/DirectDraw_Surface">DDS</ulink> används ofta i spel för att lagra texturer och miljökartor. Det stöder både komprimerade och okomprimerade texturer.',
'In most cases game engines require the texture dimensions to be a power of two, but width and height do not need to be the same. Common values are 64, 128, 256, 512, etc.':'Spelmotorer kräver oftast att texturernas mått är potenser av två, men bredden och höjden behöver inte vara lika. Vanliga värden är 64, 128, 256, 512 och så vidare.',
'The type of compression to use. When set to <guilabel>None</guilabel>, the non-compressed format can be selected from <guilabel>Format</guilabel>.':'Typ av komprimering. Om du väljer <guilabel>Ingen</guilabel> kan du välja ett okomprimerat format under <guilabel>Format</guilabel>.',
'Usually games only support some of the compressed and non-compressed formats. Check the game documentation which modes they support.':'Spel stöder vanligtvis bara vissa komprimerade och okomprimerade format. Läs spelets dokumentation för att se vilka lägen det stöder.',
'The image data is stored uncompressed. The actual format is determined from the <guilabel>Format</guilabel> setting.':'Bilddata lagras okomprimerade. Det faktiska formatet avgörs av inställningen <guilabel>Format</guilabel>.',
'BC1 / DXT1':'BC1 / DXT1',
'Stores 5 bits of red, 6 bits of green and 5 bits of blue per color. If there is an alpha channel, only 1 bit of alpha (either full transparent or full opaque) is stored, taking away 1 bit of green.':'Lagrar 5 bitar rött, 6 bitar grönt och 5 bitar blått per färg. Om det finns en alfakanal lagras bara 1 alfabit (helt genomskinlig eller helt ogenomskinlig), vilket tar 1 bit från den gröna kanalen.',
"This format creates the smallest size files. It doesn't work well on images that have sudden changes in color, like pixel art. In general not recommended when you have an alpha channel.":'Det här formatet ger de minsta filerna. Det fungerar dåligt för bilder med plötsliga färgskiftningar, till exempel pixelgrafik. Det rekommenderas i allmänhet inte för bilder med alfakanal.',
'BC2 / DXT3':'BC2 / DXT3',
'Stores colors the same as DXT1, except it also stores full alpha channels. This format is rarely used.':'Lagrar färger på samma sätt som DXT1, men lagrar även fullständiga alfakanaler. Formatet används sällan.',
'BC3 / DXT5':'BC3 / DXT5',
'Stores colors the same as DXT1, but supports full alpha channels, which it stores pre-multiplied.':'Lagrar färger på samma sätt som DXT1, men stöder fullständiga alfakanaler och lagrar dem förmultiplicerade.',
'In general preferrable over DXT3 and commonly used where alpha channels are important.':'Det föredras i allmänhet framför DXT3 och används ofta när alfakanaler är viktiga.',
'BC3nm / DXT5nm':'BC3nm / DXT5nm',
'A variant of DXT5 used for storing normal maps.':'En variant av DXT5 för lagring av normalkartor.',
'BC4 / ATI1 (3Dc+)':'BC4 / ATI1 (3Dc+)',
'This is used for storing one color channel only. Only the red channel in a color image will be stored. The other channels will be ignored as well as the alpha channel.':'Det här används för att lagra en enda färgkanal. Bara den röda kanalen i en färgbild lagras; övriga kanaler och alfakanalen ignoreras.',
'BC5 / ATI2 (3Dc)':'BC5 / ATI2 (3Dc)',
'This is used for storing two color channels. Only the red and green channels in a color image will be stored. The blue channel will be ignored as well as the alpha channel.':'Det här används för att lagra två färgkanaler. Bara de röda och gröna kanalerna i en färgbild lagras; den blå kanalen och alfakanalen ignoreras.',
'BC7':'BC7',
'This format supports 8-bit RGB and RGBA textures. It provides the same level of compression as BC3, while retaining higher quality from the original uncompressed source.':'Formatet stöder 8-bitars RGB- och RGBA-texturer. Det komprimerar lika mycket som BC3, men bevarar högre kvalitet från den okomprimerade originalbilden.',
'RXGB (DXT5)':'RXGB (DXT5)',
'A variant of DXT5. It is rarely used and requires explicit support by the game that uses it.':'En variant av DXT5. Den används sällan och kräver uttryckligt stöd i spelet.',
'Alpha Exponent (DXT5)':'Alfaexponent (DXT5)',
'A variant of DXT5 that has a highly compressed alpha channel.':'En variant av DXT5 med en kraftigt komprimerad alfakanal.',
'YCoCg (DXT5)':'YCoCg (DXT5)',
'A special variant of DXT5 that converts the RGB color channels to YCoCg, which allows high-quality compression of images. This requires explicit support by the game that uses it.':'En särskild variant av DXT5 som omvandlar RGB-färgkanalerna till YCoCg och därmed möjliggör bildkomprimering med hög kvalitet. Spelet måste uttryckligen ha stöd för formatet.',
'YCoCg scaled (DXT5)':'YCoCg skalad (DXT5)',
'Same as above, but improves pixel quality at the cost of longer processing time. This requires explicit support by the game that uses it.':'Fungerar som ovan, men ger bättre bildpunktskvalitet till priset av längre behandlingstid. Spelet måste uttryckligen ha stöd för formatet.',
'Use perceptual error metric':'Använd perceptuell felmetrik',
'This setting is only enabled when compression is not <guilabel>None</guilabel>. Enabling this setting may enhance visual quality in certain cases.':'Inställningen är bara tillgänglig när komprimeringen inte är <guilabel>Ingen</guilabel>. I vissa fall kan den förbättra bildkvaliteten.',
}
full=polib.pofile(str(catalog));u=polib.pofile(str(upstream));pot=polib.pofile(str(pot_path));fm={e.msgid:e for e in full if e.msgid and not e.obsolete};um={e.msgid:e for e in u if e.msgid and not e.obsolete};pm={e.msgid:e for e in pot if e.msgid and not e.obsolete}
if len(t)!=31:raise SystemExit(f'Expected 31 entries, got {len(t)}')
b=polib.POFile();b.metadata=u.metadata.copy();o=polib.POFile();o.metadata=u.metadata.copy()
for src,target in t.items():
 if src not in fm or src not in um or src not in pm:raise SystemExit('Missing '+src[:90])
 e=fm[src]
 if e.msgstr or e.fuzzy:raise SystemExit('Already filled '+src[:90])
 e.msgstr=target;b.append(deepcopy(e));o.append(um[src])
bp=root/'gimp-help-master-dialogs-2026-11-29-batch-97.po';b.save(str(bp));o.save(str(root/'gimp-help-master-dialogs-2026-11-29-batch-97-original.po'))
prot=re.compile(r'<[^>]+>|https?://[^\s<>]+|&(?:amp|lt|gt|quot|apos);|%(?:\d+\$)?[-+#0]*\d*(?:\.\d+)?[diouxXeEfFgGcrsa%]');bad=[e.msgid for e in b if Counter(prot.findall(pm[e.msgid].msgid))!=Counter(prot.findall(e.msgstr))];(root/'structure-check-batch-97-2026-11-29.json').write_text(json.dumps({'entries':len(b),'mismatches':bad},ensure_ascii=False,indent=2)+'\n')
if bad:raise SystemExit('format mismatch '+repr(bad))
hi=root/'hunspell-input-batch-97-2026-11-29.txt';hi.write_text('\n'.join(html.unescape(re.sub(r'<[^>]+>',' ',e.msgstr)) for e in b)+'\n');h=subprocess.run(['hunspell','-d','sv_SE','-l',str(hi)],capture_output=True,text=True,check=True);unknown=sorted(set(h.stdout.splitlines()));(root/'hunspell-unknown-batch-97-2026-11-29.txt').write_text(h.stdout)
ref=polib.POFile();ref.metadata=pot.metadata.copy()
for e in b:ref.append(pm[e.msgid])
rp=root/'batch-97-reference.pot';ref.save(str(rp));l=subprocess.run(['l10n-lint','--language','sv','--reference',str(rp),'--format','json',str(bp)],capture_output=True,text=True);(root/'l10n-lint-batch-97-2026-11-29.txt').write_text(l.stdout+(l.stderr or ''));lr=json.loads(l.stdout)
if l.returncode or lr.get('errors') or lr.get('warnings'):raise SystemExit(l.stdout)
active=[e for e in full if e.msgid and not e.obsolete];tr=sum(bool(e.msgstr) and not e.fuzzy for e in active);fu=sum(e.fuzzy for e in active);empty=sum(not e.msgstr for e in active)
full.save(str(catalog));full.save(str(root/'gimp-help.master.dialogs.sv.working-2026-11-29.po'));(root/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po').write_text(str(full),encoding='utf8');new=sum(e.msgid!=e.msgstr for e in b)
meta={'created_at':'2026-11-29','project':'GNOME','module':'gimp-help','branch':'master','component':'dialogs','status':'progress batch; component not complete','latest_pot_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot','latest_pot_sha256':hashlib.sha256(pot_path.read_bytes()).hexdigest(),'reviewed_entries_included_in_tm':new,'new_translations_in_batch':new,'entries_filled_in_batch':len(b),'corrected_existing_translations':0,'fuzzy_entries_reviewed':0,'upstream_activity':{'translated':271,'fuzzy':834,'untranslated':2302,'checked_at':'2026-11-29'},'local_work_catalog':{'active':len(active),'translated':tr,'fuzzy':fu,'empty':empty,'visible_untranslated':empty-62,'nontranslatable_image_metadata':62},'validation':{'format_mismatches':0,'l10n_lint_errors':lr.get('errors',0),'l10n_lint_warnings':lr.get('warnings',0),'hunspell_unknown_terms':unknown,'markup':'DocBook, links, URLs, HTML tags and format identifiers preserved.','hunspell':'Exceptions to be manually documented.'},'hunspell_exceptions':unknown,'remaining_untranslated_in_work_catalog':empty-62,'nontranslatable_metadata_remaining':62,'note':'Batch 97 granskade 31 poster om DDS-texturer och komprimeringslägen; standardiserade format- och algoritmbeteckningar bevarades. Ingen GNOME-inskickning.','reviewed_batch_file':'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-29-batch-97.po','reviewed_pairs':new,'reviewed_batch_sha256':hashlib.sha256(bp.read_bytes()).hexdigest()}
(root/'gimp-help-master-dialogs-2026-11-29-batch-97.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'reviewed':len(b),'new':new,'translated':tr,'fuzzy':fu,'empty':empty,'visible_remaining':empty-62,'hunspell':unknown,'lint':lr},ensure_ascii=False))
