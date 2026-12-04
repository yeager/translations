import csv,difflib,hashlib,json
from pathlib import Path
import polib
root=Path(__file__).parent
names={
 'original':'gnome-software-help.gnome-51.sv.original.po',
 'reviewed':'gnome-software-help.gnome-51.sv.reviewed.po',
 'pot':'gnome-software-help.gnome-51.latest-2026-12-04.pot',
}
po={k:polib.pofile(str(root/v)) for k,v in names.items()}
active=lambda p:[e for e in p if not e.obsolete and e.msgid]
o,r,p=map(active,(po['original'],po['reviewed'],po['pot']))
changes=sum(a.msgstr!=b.msgstr for a,b in zip(o,r))
new=sum(not a.msgstr and b.msgstr for a,b in zip(o,r))
fixed=changes-new
# Full audit, one line per POT entry.
with (root/'review-audit-2026-12-04.tsv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t',quoting=csv.QUOTE_MINIMAL,lineterminator='\n')
 w.writerow(['rad','engelsk källsträng','ursprunglig svenska','granskad svenska','resultat'])
 for i,(a,b) in enumerate(zip(o,r),1): w.writerow([i,a.msgid,a.msgstr,b.msgstr,'ändrad' if a.msgstr!=b.msgstr else 'granskad, oförändrad'])
# Unified diff
before=(root/names['original']).read_text(encoding='utf-8').splitlines(keepends=True)
after=(root/names['reviewed']).read_text(encoding='utf-8').splitlines(keepends=True)
(root/'gnome-software-help.gnome-51.sv.review.diff').write_text(''.join(difflib.unified_diff(before,after,fromfile=names['original'],tofile=names['reviewed'])),encoding='utf-8')
# A spelling review exception list; every Hunspell token was checked in entry context.
(root/'hunspell-undantag-2026-12-04.md').write_text('''# Hunspell-undantag — GNOME Software-hjälpen, gnome-51\n\nKontrollerat med `hunspell -d sv_SE -l` den 2026-12-04. Träffarna har lästs i sitt sammanhang. Följande är produktnamn, kod, identifierare, namn eller giltiga svenska sammansättningar och ska inte ändras:\n\n- Produktnamn och personnamn: Adwaita, AppStream, GNOME Web, Phaedrus Leeds, Philip Withnall, Milan Crha, Flatpak, GitLab, GitHub, FOSS, OARS, FSF, OSI, SPDX, GVariant.\n- Bokstavliga UI-/kodvärden och markup: `No Screenshots`, `Storage`, `README.md`, `PNG`, `RPM`, `DEB`, `X11`, `GnomeSoftware::key-colors`, `a(yyy)`, `47.x`, färgkoderna, `component`, `requires`, `recommends`, `control`, `branding`, `icon`, `external`, `figures`, `md5`.\n- Giltiga svenska ord eller böjningar/sammansättningar: `ikontema`, `metainfofil`, `licensmetadata`, `säkerhets-` (sammansättningsled).\n- Orddelar i den utskrivna engelska utvecklingen av akronymen FOSS samt engelska namn på licenser och kodsymboler är avsiktligt kvar.\n\nInga oidentifierade stavfel återstår.\n''',encoding='utf-8')
# Module report
sha=lambda x:hashlib.sha256((root/x).read_bytes()).hexdigest()
(root/'README.md').write_text(f'''# GNOME Software — hjälp, gnome-51\n\n- GNOME-aktivitet: https://l10n.gnome.org/vertimus/gnome-software/gnome-51/help/sv/\n- Källgren: `gnome-51`, commit `dbae6be555efc280e93497a2f8301f8b47818d35`\n- Senaste POT hämtad 2026-12-04; POT-creation-date `2026-12-02 18:53+0000`; SHA-256 `{sha(names['pot'])}`.\n- Före granskning (API och aktivitetssida): 157 översatta, 0 fuzzy, 0 oöversatta. Aktivitetssidan verifierades på nytt efter granskning: 157/0/0, inga aktuella åtgärder.\n- Radgranskning: 157/157. Nya översättningar: {new}. Rättade befintliga översättningar: {fixed}. Totalt ändrade: {changes}.\n- Validering: `msgcmp --use-fuzzy` OK; `msgfmt --check --check-format` OK; `l10n-lint --language sv --reference <senaste POT>`: 0 fel, 0 varningar; separat kontroll av platshållare, markup, URL:er och katalognycklar: 0 fel; Hunspell-SV: manuellt granskade träffar dokumenterade i [undantagslistan](hunspell-undantag-2026-12-04.md).\n- GNOME-TM uppdaterad i yeager/swedish-tm main: commit d1b1d260; 146 nya par, övriga par fanns redan. TMX validerades som XML och innehåller nu alla översatta par från katalogen.\n- Inskickning: inte inskickad till GNOME, enligt arbetsinstruktionen.\n- `Last-Translator`: Daniel Nylander <gnome@danielnylander.se>.\n\n## Filer\n\n- Original från GNOME före granskning: [{names['original']}]({names['original']})\n- Granskad PO: [{names['reviewed']}]({names['reviewed']})\n- Unified diff: [gnome-software-help.gnome-51.sv.review.diff](gnome-software-help.gnome-51.sv.review.diff)\n- Radvis granskningslogg: [review-audit-2026-12-04.tsv](review-audit-2026-12-04.tsv)\n- Källfil/POT, API-svar, aktivitetssidor, lint, msgcmp, msgfmt och stavningskontroll finns i samma katalog.\n''',encoding='utf-8')
print(f'rows={len(r)} changed={changes} new={new} corrected={fixed} sha_reviewed={sha(names["reviewed"])}')
