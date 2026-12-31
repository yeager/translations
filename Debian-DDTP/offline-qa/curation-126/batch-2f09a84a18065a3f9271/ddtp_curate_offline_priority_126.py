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
EXPECTED_SOURCE = {'fonts-inter': '38bafacdc90dac6b56e604892cddea75ca9d006984cd58ff7e61cdcd65902d3e', 'libopenjfx-jni': 'd9287042d8883480060d446e370e111bf5377bc9f61f3546b899ccd02c7073f5', 'libreoffice-jsuno': 'd353454346efcbd08fc8bceccc62fddd9ba4836f913e24a92d99135bc700b41d', 'libspring-instrument-java': 'a0bc81bc0ace2a2fe64b6ff89515b3744fe5ad14d40a8a47fc8586e881952709', 'adwaita-qt6': 'f8679db71b80bb372c10a65960567d11b46f069f556291e7420ca5764772bea3', 'gambas3-gb-gui': 'ff16ae1b0131bbf846a6e956b3714bafbc6a9f150f4f26243c998a03fa0d2b5f', 'glslang-dev': 'f4003b675661313055a030cc342425bf94bc5fd2dc7a8607b7a5c637b5884227', 'mate-netbook-common': '5502b5ee68863077a5bef7ad98bd4f1a250fe40bf46512fbd50015d4964a1f1e', 'libdrumstick-rt-backends': '950baefd98fcdd06dd6911dcf435fcd2b8948bf2f031038f61b041e948fbea53'}  # gitleaks:allow - public source SHA256
TEXT = {'fonts-inter': ('typsnittsfamiljen Inter', ['Detta är ett typsnitt särskilt utformat för användargränssnitt med fokus på hög läsbarhet för liten till medelstor text på datorskärmar.', 'Familjen har hög x-höjd för att underlätta läsning av text med blandade versaler och gemener. Flera OpenType-funktioner tillhandahålls, såsom kontextuella alternativ som anpassar skiljetecken efter omgivande teckenformer, överstruken nolla för att skilja "0" från "o", samt tabellsiffror.']), 'libopenjfx-jni': ('JavaFX/OpenJFX – inbyggda bibliotek för Java', ['JavaFX/OpenJFX är en uppsättning grafik- och medie-API:er som gör det möjligt för Java-utvecklare att utforma, skapa, testa, felsöka och distribuera avancerade klientprogram som fungerar enhetligt på olika plattformar.', 'Detta paket innehåller de inbyggda biblioteken för libopenjfx-java.']), 'libreoffice-jsuno': ('LibreOffice-modul för skript i JavaScript', ['LibreOffice är en komplett kontorssvit som nästan direkt kan ersätta Microsoft(R) Office.', 'Skriptramen gör det möjligt för LibreOffice-användare att skriva och köra makron i flera språk, däribland LibreOffice Basic, Python, Java, BeanShell och JavaScript. Dessa makron kan sedan tilldelas menyer, verktygsfält, kortkommandon, händelser och inbäddade objekt.', 'Detta paket innehåller JS UNO-stödet baserat på QuickJS.']), 'libspring-instrument-java': ('modulärt Java/J2EE-ramverk för program – instrumentering', ['Spring är ett skiktat Java/J2EE-ramverk för program som ger Java-utvecklare stor frihet och samtidigt tillhandahåller väldokumenterade och lättanvända lösningar för vanliga arbetssätt i branschen.', 'Detta paket tillhandahåller org.springframework.instrument.jar och org.springframework.instrument.tomcat.jar. De möjliggör vävning vid inläsning (LTW) för att injicera beroenden vid inläsning.']), 'adwaita-qt6': ('GNOME:s Adwaita-tema för Qt 6', ['Adwaita-Qt tillhandahåller en portering till Qt 6 av Adwaita-temat, som är GNOME:s standardstil.', 'För att använda det startar du dina Qt-program med parametern “-style Adwaita” eller exporterar miljövariabeln QT_STYLE_OVERRIDE=Adwaita. För den mörka versionen använder du Adwaita-Dark i stället för Adwaita.']), 'gambas3-gb-gui': ('val av grafiskt verktygsbibliotek för Gambas', ['Gambas är en fri utvecklingsmiljö baserad på en Basic-tolk med objekttillägg, liknande Visual Basic(tm) (men det är ingen klon!).', 'Detta paket laddar helt enkelt gb.gtk3 eller gb.qt6. Det gör ditt program mer anpassat till skrivbordsmiljön! Om miljövariabeln GB_GUI är inställd laddar gb.gui den komponent som anges av dess innehåll.']), 'glslang-dev': ('OpenGL- och OpenGL ES-skuggarkompilator – utvecklingsfiler', ['glslang är den officiella referenskompilatorns främre del för skuggarspråken i OpenGL ES och OpenGL. Den implementerar en strikt tolkning av specifikationerna för dessa språk.', 'Detta paket innehåller filer för utveckling.']), 'mate-netbook-common': ('MATE-verktyg för minidatorer (gemensamma filer)', ['MATE-verktygen för minidatorer är ett miniprogram och en demon för att maximera fönster och flytta deras titlar till panelen.', 'Dessa verktyg rekommenderas för minidatorer och liknande enheter med bildskärmar med låg upplösning.', 'Detta paket innehåller de arkitekturoberoende filerna.']), 'libdrumstick-rt-backends': ('bakändar för MIDI-in- och utmatning i realtid', ['Detta bibliotek är ett C++-omslag kring ALSA-bibliotekets sekvenserargränssnitt och använder Qt6-objekt, idiom och stil. ALSA-sekvenseraren tillhandahåller programvarustöd för MIDI-teknik på Linux. Kompletterande klasser för bearbetning av RMI- och WRK-filer ingår också.', 'Detta paket innehåller bakändarna för MIDI-in- och utmatning i realtid.'])}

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
