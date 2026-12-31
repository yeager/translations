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

# Exact source revisions and source-compared translations.
EXPECTED_SOURCE = {'texlive-luatex': 'a404c8cdb6cdfb83366837f54d29ba0d0a6f84f3bdce8d071cf4b1cc6dab0f24'}  # gitleaks:allow - public source SHA256
TEXT = {'texlive-luatex': ('TeX Live: LuaTeX-paket', ['Paket för LuaTeX, en TeX-motor som använder Lua som inbäddat skript- och utökningsspråk, med inbyggt stöd för Unicode, OpenType/TrueType-teckensnitt och både PDF- och DVI-utmatning. Själva LuaTeX-motorn och Plain-formaten finns i collection-basic.', 'Detta paket innehåller följande CTAN-paket:', 'addliga -- ge åtkomst till grundläggande ligaturer i äldre TrueType-teckensnitt', 'addtoluatexpath -- lägg till sökvägar till Lua-paket och inmatade TeX-filer', 'animategif -- bädda in animerade GIF-filer i PDF-dokument med avkodning helt i Lua', 'auto-pst-pdf-lua -- använd LuaLaTeX tillsammans med PostScript-kod', 'barracuda -- rita streckkoder med Lua', 'bezierplot -- approximera grafer för släta funktioner med kubiska Bézier-splines för användning med TikZ eller MetaPost', 'blopentype -- grundläggande OpenType-hanterare för LuaTeX', 'char2path -- LaTeX-paket som omvandlar tecken till TikZ-banor', 'checkcites -- kontrollera citeringskommandon i ett dokument', 'chickenize -- använd Lua-återanrop för ”intressanta” texteffekter', 'chinese-jfm -- Luatexja-jfm-filer för kinesisk sättning', 'cloze -- LuaLaTeX-paket för att skapa lucktexter', 'combofont -- lägg till NFSS-deklarationer för kombinerade teckensnitt i LuaLaTeX-dokument', 'countwords -- räkna ord exakt och lagra antalet i LaTeX-räknare med hjälp av Lua', 'cstypo -- tjeckiska typografiregler som tillämpas genom LuaTeX-krokar', 'ctablestack -- stabilt stöd för teckenkategoritabeller', 'dichromacy -- simulera nedsatt färgseende med LuaLaTeX', 'docref -- korsreferenser till etiketter i extern LaTeX-dokumentation', 'ekdosis -- sätt kritiska utgåvor som följer TEI-xml', 'emoji -- stöd för emojier i (Lua)LaTeX', 'emojicite -- lägg till emojier i citeringar', 'emojinames -- semantiska emoji-makron för LuaLaTeX', 'enigma -- kryptera dokument med en Enigma med tre rotorer', 'fancymag -- LuaLaTeX-paket för akademiska tidskrifter och vetenskapliga publikationer', 'farbe -- färghantering för LuaTeX, inklusive konvertering och namn, implementerad i Lua', 'gitinfo-lua -- visa information om Git-projekt i dina LaTeX-projekt', 'ideavault -- paket för hantering av idéer och koncept', 'innerscript -- små ändringar av matematisk formatering', 'interpreter -- översätt indatafiler under körning', 'kanaparser -- kana-parser för LuaTeX', 'kkluaverb -- tillhandahåll ett Lua-förstärkt och mångsidigt \\verb-kommando', 'kkran -- generera svarsfält i prov och tentamina', 'kksymbols -- LaTeX-kommandon för att omsluta tecken med cirklar, kvadrater, romber eller hakparenteser', 'ligtype -- omfattande funktioner för att undertrycka ligaturer', 'linebreaker -- förhindra överfulla boxar med LuaLaTeX', 'longmath -- nästlade avgränsargrupper som sträcker sig över flera matrisceller eller rader', 'lparse -- tolka makroargument med Lua enligt en specifikation som liknar xparse', 'lt3luabridge -- kör Lua-kod i alla TeX-motorer som tillåter skalkommandon', 'lua-calendrica -- Lua-implementation av Calendrical Calculations av Dershowitz och Reingold', 'lua-font-config -- Lua-baserad konfiguration av OpenType-teckensnitt för LuaLaTeX', 'lua-list-hyphen -- kontrollera och lista avstavade ord per språk för LuaLaTeX', 'lua-placeholders -- ange platshållare för demonstrationsändamål', 'lua-tinyyaml -- liten YAML-parser för en delmängd av språket, helt i Lua', 'lua-typo -- markera typografiska brister med LuaLaTeX', 'lua-uca -- bibliotek för Unicodes sorteringsalgoritm i Lua', 'lua-ul -- understrykning för LuaLaTeX', 'lua-visual-debug -- visuell felsökning med LuaLaTeX', 'lua-widow-control -- ta automatiskt bort horungar och änkor ur dokument', 'luaaddplot -- ett tillägg till pgfplots-makrot \\addplot', 'luabreakurl -- brytbara URL:er med konfigurerbara fortsättningsmarkeringar för LuaLaTeX', 'luacas -- ett datoralgebrasystem för användare av LuaLaTeX', 'luacensor -- maskera känslig information på ett säkert sätt med Lua', 'luacode -- hjälp för att köra Lua-kod inifrån TeX', 'luacolor -- färgstöd baserat på LuaTeX:s nodattribut', 'luacomplex -- operationer på komplexa tal i LaTeX-dokument med Lua', 'luagcd -- beräkna största gemensamma delaren för heltal i LaTeX med Lua', 'luahttp -- PDF-dokument som interagerar med internet vid kompilering med Lua och LuaTeX', 'luahyperbolic -- hyperbolisk geometri i Poincarés skivmodell', 'luahyphenrules -- läs in mönster i LuaLaTeX med language.dat', 'luaimageembed -- bädda in bilder som base64-kodade strängar', 'luaindex -- skapa register med LuaLaTeX', 'luainputenc -- ersätt inputenc för användning med LuaTeX', 'luakeys -- Lua-modul för att tolka nyckel/värde-alternativ', 'luakeyval -- minimalt nyckel/värde-system för LuaTeX baserat på token.scan_key_cs', 'lualatex-math -- rättningar av matematikrelaterade problem i LuaLaTeX', 'lualatex-truncate -- omslag för att använda paketet truncate med LuaLaTeX', 'lualibs -- ytterligare Lua-funktioner för programmerare av LuaTeX-makron', 'lualinalg -- paket för linjär algebra för LuaLaTeX', 'lualineno -- radnumrering i LuaTeX-baserade format', 'luamathaccents -- använd kombinerande Unicode-accenter i matematikinmatning med LuaLaTeX', 'luamathalign -- flexiblare justering i amsmath-miljöer', 'luamaths -- tillhandahåll standardoperationer i matematik inuti LaTeX med Lua', 'luamml -- generera automatiskt MathML från matematik i LuaLaTeX', 'luamodulartables -- generera additionstabeller och multiplikationstabeller modulo ett tal', 'luamplib -- använd LuaTeX:s inbyggda MetaPost-tolk', 'luanumbers -- decimaljustering från en enda inställning i ingressen', 'luaoptions -- hantering av alternativ för LuaLaTeX-paket', 'luaotfload -- OpenType-”inläsare” för Plain TeX och LaTeX', 'luapackageloader -- låt LuaTeX läsa in externa Lua-paket', 'luaplot -- rita grafer med Lua', 'luaprogtable -- programmerbart tabellgränssnitt för LuaLaTeX', 'luaquotes -- smart sättning av citationstecken', 'luarandom -- skapa listor med slumpmässiga tal', 'luaset -- mängdoperationer i LaTeX-dokument med Lua', 'luatagging -- snabbare kompilering av LuaLaTeX-dokument med taggning', 'luatbls -- gör Lua-tabeller tillgängliga i LaTeX', 'luatex-type-definitions -- typdefinitioner för LuaTeX:s Lua-API', 'luatex85 -- pdfTeX-alias för LuaTeX', 'luatexbase -- grundläggande resurshantering för LuaTeX-kod', 'luatexko -- sätt koreanska med Lua(La)TeX', 'luatextra -- ytterligare makron för Plain TeX och LaTeX i LuaTeX', 'luatikz -- ett tvådimensionellt grafikbibliotek för att rita TikZ-grafik med Lua', 'luatruthtable -- generera sanningstabeller för booleska värden i LuaLaTeX', 'luavlna -- förhindra radbrytningar efter enbokstavsord, enheter eller akademiska titlar', 'luaxml -- Lua-bibliotek för att läsa och serialisera XML-filer', 'lutabulartools -- användbara LuaLaTeX-baserade tabellverktyg', 'marginalia -- marginalinnehåll var som helst med automatisk justering för LuaLaTeX', 'minim -- ett modernt Plain-format för LuaTeX', 'minim-math -- omfattande matematik för LuaTeX', 'minim-mp -- lågnivåintegration med mplib för LuaTeX', 'minim-pdf -- lågnivåintegration med PDF för LuaTeX', 'minim-xmp -- bädda in XMP-metadata med LuaTeX', 'monoref -- korsreferenser, sidantal, innehållsförteckning och citeringar i en körning för LuaLaTeX', 'newpax -- experimentellt paket för att extrahera och återinfoga PDF-annoteringar', 'nodetree -- visualisera nodlistor i en trädvy', 'odsfile -- läs OpenDocument-kalkylblad som LaTeX-tabeller', 'optex -- LuaTeX-format baserat på Plain TeX och OPmac', 'parstat -- paket för styckestatistik för OpTeX', 'pdfarticle -- klass för PDF-publikationer', 'pdfextra -- ytterligare PDF-funktioner för (Op)TeX', 'penlight -- gör Penlights Lua-bibliotek tillgängliga för LuaLaTeX-användare', 'penlightplus -- tillägg till Penlights Lua-bibliotek', 'piton -- sätt programkod med LPeg i LuaLaTeX', 'placeat -- absolut positionering av innehåll', 'plantuml -- bädda in PlantUML-diagram i LaTeX-dokument', 'pyluatex -- kör Python-kod under arbetet med LaTeX-dokument', 'scholatex -- taggbaserat språk för tryckfärdiga undervisningsblad, byggt på LuaLaTeX', 'scikgtex -- märk forskningsbidrag i vetenskapliga dokument och bädda in dem i PDF-metadata', 'seatingchart -- generering av placeringsscheman', 'selnolig -- stäng selektivt av typografiska ligaturer', 'semesterplannerlua -- rita scheman och annat organisationsmaterial för terminsplanering', 'showhyphenation -- markera avstavningspunkter', 'showkerning -- visa kerning i ett dokument', 'spacekern -- kerning mellan ord och mot blanksteg', 'spelling -- stöd för stavningskontroll av LuaTeX-dokument', 'stricttex -- strikt balanserade parenteser och tal i kommandonamn', 'sympycalc -- arbeta med SymPy och PyLuaTeX', 'tango -- en LaTeX-dokumentklass för matematiklärare', 'texfindpkg -- fråga efter eller installera TeX-paket och deras beroenden', 'truthtable -- generera automatiskt sanningstabeller för givna variabler och satser', 'tsvtemplate -- tillämpa en mall på en TSV-fil', 'typewriter -- sätt text med ett slumpmässigt varierande teckenbreddsfast teckensnitt', 'unibidi-lua -- implementering av Unicodes dubbelriktade algoritm för olika LuaTeX-format', 'uninormalize -- stöd för Unicode-normalisering', 'yamlvars -- YAML-parser och verktyg för att enkelt skapa LaTeX-definitioner'])}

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
