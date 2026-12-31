#!/usr/bin/env python3
"""Correct eleven source-compared drafts, then run all local QA tools."""
import hashlib
import json
import subprocess
import sys
import textwrap
import time
from ddtp_offline_review import ROOT, SPOOL, connect
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues


# Exact English revision, and reviewed translations keyed by literal CTAN names.
EXPECTED_SOURCE = {'texlive-luatex': 'a3373ab591e71d1fc25d6858fa4757f68cbc40d8d5c0ed0cf944c8e48a1a8176'}  # gitleaks:allow - public source SHA256
ENTRIES = {'addliga': 'Använd grundläggande ligaturer i äldre TrueType-typsnitt', 'addtoluatexpath': 'Lägg till sökvägar till Lua-paket och indatafiler för TeX', 'animategif': 'Bädda in animerade GIF-filer i PDF-dokument med avkodning i ren Lua', 'auto-pst-pdf-lua': 'Använd LuaLaTeX tillsammans med PostScript-kod', 'barracuda': 'Rita streckkoder med Lua', 'bezierplot': 'Approximering av grafer för kontinuerliga funktioner med kubiska Bézier-splines för TikZ eller MetaPost', 'blopentype': 'Grundläggande hantering av OpenType i LuaTeX', 'char2path': 'LaTeX-paket som omvandlar tecken till TikZ-banor', 'checkcites': 'Kontrollera citeringskommandon i ett dokument', 'chickenize': 'Använd Lua-återanrop för ”intressanta” texteffekter', 'chinese-jfm': 'Luatexja-jfm-filer för kinesisk sättning', 'cloze': 'LuaLaTeX-paket för att skapa lucktexter', 'combofont': 'Lägg till NFSS-deklarationer för kombinerade typsnitt i LuaLaTeX-dokument', 'countwords': 'Exakta ordantal lagrade i LaTeX-räknare med hjälp av Lua', 'cstypo': 'Tillämpa tjeckiska typografiregler via LuaTeX-krokar', 'ctablestack': 'Stabilt stöd för teckenkategoritabeller', 'dichromacy': 'Simulera nedsatt färgseende med LuaLaTeX', 'docref': 'Korsreferenser till etiketter i extern LaTeX-dokumentation', 'ekdosis': 'Sätt kritiska utgåvor som följer TEI-XML', 'emoji': 'Stöd för emojier i (Lua)LaTeX', 'emojicite': 'Lägg till emojier i citeringar', 'emojinames': 'Semantiska emoji-makron för LuaLaTeX', 'enigma': 'Kryptera dokument med en Enigma med tre rotorer', 'fancymag': 'LuaLaTeX-paket för akademiska tidskrifter och vetenskap', 'farbe': 'Färghantering (konvertering, namn) för LuaTeX, implementerad i Lua', 'gitinfo-lua': 'Visa information om git-projekt i LaTeX-projekt', 'ideavault': 'Paket för hantering av idéer (koncept)', 'innerscript': 'Små ändringar av matematisk formatering', 'interpreter': 'Översätt indatafiler allt eftersom', 'kanaparser': 'Kanaläsare för LuaTeX', 'kkluaverb': 'Tillhandahåller ett Lua-utökat mångsidigt \\verb-kommando', 'kkran': 'Generera svarsfält i tester och prov', 'kksymbols': 'LaTeX-kommandon för att omsluta tecken med cirklar, kvadrater, diamanter eller hakparenteser', 'ligtype': 'Omfattande funktioner för att undertrycka ligaturer', 'linebreaker': 'Förhindra överfulla boxar med LuaLaTeX', 'longmath': 'Nästlade avgränsargrupper som sträcker sig över flera matrisceller eller rader', 'lparse': 'Tolka makroargument med Lua och en xparse-liknande specifikation', 'lt3luabridge': 'Kör Lua-kod i alla TeX-motorer som ger åtkomst till skalet', 'lua-calendrica': 'Lua-implementering av Calendrical Calculations av Dershowitz och Reingold', 'lua-font-config': 'Lua-baserad konfiguration av OpenType-typsnitt för LuaLaTeX', 'lua-list-hyphen': 'Kontrollera och lista avstavade ord per språk för LuaLaTeX', 'lua-placeholders': 'Ange platshållare för demonstrationsändamål', 'lua-tinyyaml': 'En liten YAML-tolk med stöd för en delmängd, skriven i ren Lua', 'lua-typo': 'Markera typografiska brister med färg i LuaLaTeX', 'lua-uca': 'Bibliotek för Unicode Collation Algorithm för Lua', 'lua-ul': 'Understrykning för LuaLaTeX', 'lua-visual-debug': 'Visuell felsökning med LuaLaTeX', 'lua-widow-control': 'Ta automatiskt bort änkor och horungar från dokument', 'luaaddplot': 'Tillägg till makrot \\addplot i PGFplots', 'luabreakurl': 'Webbadresser som kan radbrytas med konfigurerbara fortsättningsmarkeringar för LuaLaTeX', 'luacas': 'Ett datoralgebrasystem för användare av LuaLaTeX', 'luacensor': 'Maskera känslig information säkert med Lua', 'luacode': 'Hjälp för att köra Lua-kod inifrån TeX', 'luacolor': 'Färgstöd baserat på LuaTeX:s nodattribut', 'luacomplex': 'Operationer på komplexa tal i LaTeX-dokument med Lua', 'luagcd': 'Beräkna största gemensamma delaren för heltal i LaTeX med Lua', 'luahttp': 'Internetinteraktiva PDF-dokument vid kompilering med Lua och LuaTeX', 'luahyperbolic': 'Hyperbolisk geometri i Poincarés diskmodell', 'luahyphenrules': 'Läs in mönster i LuaLaTeX med language.dat', 'luaimageembed': 'Bädda in bilder som base64-kodade strängar', 'luaindex': 'Skapa index med LuaLaTeX', 'luainputenc': 'Ersätt inputenc för användning i LuaTeX', 'luakeys': 'En Lua-modul för att tolka nyckelvärdesalternativ', 'luakeyval': 'Ett minimalt nyckelvärdessystem för LuaTeX baserat på token.scan_key_cs', 'lualatex-math': 'Rättningar av matematikrelaterade problem i LuaLaTeX', 'lualatex-truncate': 'Ett omslag för att använda paketet truncate med LuaLaTeX', 'lualibs': 'Ytterligare Lua-funktioner för programmerare av LuaTeX-makron', 'lualinalg': 'Ett paket för linjär algebra för LuaLaTeX', 'lualineno': 'Radnumrering i LuaTeX-baserade format', 'luamathaccents': 'Använd Unicodes kombinerande accenter i matematikinmatning med LuaLaTeX', 'luamathalign': 'Flexiblare justering i amsmath-miljöer', 'luamaths': 'Tillhandahåll standardoperationer i matematik i LaTeX-dokument med Lua', 'luamml': 'Generera automatiskt MathML från matematikläge i LuaLaTeX', 'luamodulartables': 'Generera modulära additions- och multiplikationstabeller', 'luamplib': 'Använd LuaTeX:s inbyggda MetaPost-tolk', 'luanumbers': 'Decimaljustering från en enda inställning i ingressen', 'luaoptions': 'Alternativhantering för LuaLaTeX-paket', 'luaotfload': 'Inläsare för OpenType i Plain TeX och LaTeX', 'luapackageloader': 'Låt LuaTeX läsa in externa Lua-paket', 'luaplot': 'Rita grafer med Lua', 'luaprogtable': 'Programmerbart tabellgränssnitt för LuaLaTeX', 'luaquotes': 'Smart inställning av citattecken', 'luarandom': 'Skapa listor med slumptal', 'luaset': 'Mängdoperationer i LaTeX-dokument med Lua', 'luatagging': 'Snabbare kompilering med taggning', 'luatbls': 'Gör Lua-tabeller tillgängliga i LaTeX', 'luatex-type-definitions': 'Typdefinitioner för LuaTeX:s Lua-API', 'luatex85': 'pdfTeX-alias för LuaTeX', 'luatexbase': 'Grundläggande resurshantering för LuaTeX-kod', 'luatexko': 'Sätt koreanska med Lua(La)TeX', 'luatextra': 'Ytterligare makron för Plain TeX och LaTeX i LuaTeX', 'luatikz': 'Ett tvådimensionellt grafikbibliotek för att rita TikZ-grafik med Lua', 'luatruthtable': 'Skapa sanningstabeller för booleska värden i LuaLaTeX', 'luavlna': 'Förhindra radbrytningar efter enbokstavsord, enheter eller akademiska titlar', 'luaxml': 'Lua-bibliotek för att läsa och serialisera XML-filer', 'lutabulartools': 'Användbara tabellverktyg baserade på LuaLaTeX', 'marginalia': 'Marginalinnehåll var som helst med automatisk justering för LuaLaTeX', 'minim': 'Ett modernt enkelt format för LuaTeX-motorn', 'minim-math': 'Omfattande matematik för LuaTeX', 'minim-mp': 'mplib-integration på låg nivå för LuaTeX', 'minim-pdf': 'PDF-integration på låg nivå för LuaTeX', 'minim-xmp': 'Bädda in XMP-metadata i PDF med LuaTeX', 'monoref': 'Korsreferenser i ett genomlopp, sidantal, innehållsförteckningar och citeringar för LuaLaTeX', 'newpax': 'Experimentellt paket för att extrahera och infoga PDF-anteckningar igen', 'nodetree': 'Visualisera nodlistor i en trädvy', 'odsfile': 'Läs OpenDocument-kalkylblad som LaTeX-tabeller', 'optex': 'LuaTeX-format baserat på Plain TeX och OPmac', 'parstat': 'Paket för styckestatistik för OpTeX', 'pdfarticle': 'Klass för PDF-publikationer', 'pdfextra': 'Extra PDF-funktioner för (Op)TeX', 'penlight': 'Penlight Lua-bibliotek tillgängliga för LuaLaTeX-användare', 'penlightplus': 'Tillägg till Penlight Lua-biblioteken', 'piton': 'Sätt datorlistningar med LPeg i LuaLaTeX', 'placeat': 'Absolut positionering av innehåll', 'plantuml': 'Bädda in PlantUML-diagram i LaTeX-dokument', 'pyluatex': 'Kör Python-kod allt eftersom i LaTeX-dokument', 'scholatex': 'Ett taggbaserat språk för utskriftsklara undervisningsblad, byggt på LuaLaTeX', 'scikgtex': 'Markera forskningsbidrag i vetenskapliga dokument och bädda in dem i PDF-metadata', 'seatingchart': 'Generera sittplatsdiagram', 'selnolig': 'Inaktivera typografiska ligaturer selektivt', 'semesterplannerlua': 'Rita tidtabeller och annat organisatoriskt material för planering av en termin', 'showhyphenation': 'Markera avstavningspunkter', 'showkerning': 'Visa kerning i ett dokument', 'spacekern': 'Kerning mellan ord och mellanslag', 'spelling': 'Stöd för stavningskontroll av LuaTeX-dokument', 'stricttex': 'Strikt balanserade parenteser och siffror i kommandonamn', 'sympycalc': 'Arbeta med SymPy och PyLuaTeX', 'tango': 'En LaTeX-dokumentklass för matematiklärare', 'texfindpkg': 'Sök efter eller installera TeX-paket och deras beroenden', 'truthtable': 'Skapa automatiskt sanningstabeller för givna variabler och utsagor', 'tsvtemplate': 'Tillämpa en mall på en TSV-fil', 'typewriter': 'Sätt text med ett slumpmässigt variabelt fastbreddstypsnitt', 'unibidi-lua': 'Implementation av Unicodes dubbelriktade algoritm för olika LuaTeX-format', 'uninormalize': 'Stöd för normalisering av Unicode', 'yamlvars': 'En YAML-tolk och ett verktyg för att enkelt skapa LaTeX-definitioner'}
with __import__('sqlite3').connect(__import__('pathlib').Path('.ddtp-offline-review/queue.sqlite3').resolve().as_uri() + '?mode=ro', uri=True) as db:
    row = db.execute('SELECT item FROM jobs WHERE package=? AND source=? LIMIT 1',
                     ('texlive-luatex', EXPECTED_SOURCE['texlive-luatex'])).fetchone()
    if not row:
        raise ValueError('Pinned source not found')
    source = json.loads(row[0])['original_long']
    parts = __import__('re').split(r'\n[ \t]*\.[ \t]*\n', source)[2:]
    names = [p.split(' -- ', 1)[0].strip() for p in parts]
    if len(names) != len(ENTRIES) or set(names) != set(ENTRIES):
        raise ValueError('CTAN entry mismatch')
    paragraphs = ['Paket för LuaTeX, en TeX-motor som använder Lua som inbäddat skript- och tilläggsspråk, med inbyggt stöd för Unicode, OpenType/TrueType-typsnitt samt både PDF- och DVI-utmatning. Själva LuaTeX-motorn och formaten för Plain TeX finns i collection-basic.',
                  'Detta paket innehåller följande CTAN-paket:']
    paragraphs.extend(name + ' -- ' + ENTRIES[name] for name in names)
    TEXT = {'texlive-luatex': ('TeX Live: LuaTeX-paket', paragraphs)}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','assistant_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
  if not row:
   continue
  source, old, raw, rank, release = row
  item = json.loads(raw)
  if sha(item['original_short'],item['original_long']) != source or candidate_sha(item) != old:
   raise ValueError('Revision mismatch: '+name)
  long = '\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in paras)
  if name == 'kde-config-screenlocker':
   parts = long.split('\n .\n')
   parts[3] = (' Information om PAM finns på dess webbplats\n'
               '       http://www.kernel.org/pub/linux/libs/pam/\n'
               ' Trots webbadressen är informationen inte specifik för Linux.')
   long = '\n .\n'.join(parts)
  revised = dict(item,candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=False,advisory_only=True)
  validate(revised)
  if structure_issues(item['original_long'],long) or issues(revised):
   raise ValueError('Language gate: '+name+' '+str(issues(revised)))
  selected.append((name,source,old,revised,rank,release))
 if not selected:
  return
 rows=[r[3] for r in selected]
 token=hashlib.sha256(json.dumps(rows,sort_keys=True,ensure_ascii=False).encode()).hexdigest()[:20]
 batch=SPOOL/('batch-'+token+'.json')
 if not batch.exists():
  batch.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(batch)],check=True,cwd=ROOT,timeout=900)
 report=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
 assert report['batch_sha256']==hashlib.sha256(batch.read_bytes()).hexdigest()
 checks={r['package']:r for r in report['rows']}
 with db:
  for name,source,old,item,rank,release in selected:
   q=checks[name]; new=candidate_sha(item)
   if not q['all_five_reports_current'] or q['lint_errors'] or q['candidate_sha256']!=new or q['source_sha256']!=source:
    print(name,'QA rejected',flush=True)
    continue
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','assistant_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT OR IGNORE INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?)",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
