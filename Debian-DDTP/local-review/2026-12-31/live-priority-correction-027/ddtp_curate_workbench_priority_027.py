#!/usr/bin/env python3
"""Stage source-compared corrections for live workbench descriptions."""
import fcntl,json,textwrap,time
from ddtp_workbench_semantic_stage import ROOT,LOG,EVIDENCE,complete_records,stage,source_held
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import verify_description,validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

TEXT={
 'libadios2-mpi-plugins':('ADIOS2, anpassningsbart I/O-system för simuleringar – kärnbibliotek (MPI)',[
  'Det anpassningsbara I/O-systemet (ADIOS) ger forskare ett enkelt och flexibelt sätt att beskriva de data i deras kod som kan behöva skrivas, läsas eller bearbetas utanför den körande simuleringen. Genom att tillhandahålla en XML-fil utanför koden som beskriver de olika elementen, deras typer och hur de ska bearbetas under den aktuella körningen kan rutinerna i värdkoden (antingen Fortran eller C) ändra hur de bearbetar data utan att det märks för resten av koden.',
  'Detta paket innehåller insticksbiblioteken för MPI-bygget av ADIOS2.']),
 'libwebsockets-dev':('Lättviktsbibliotek för WebSocket i C – utvecklingsfiler',[
  'Libwebsockets är ett lättviktsbibliotek skrivet i ren C för både WebSocket-klienter och servrar. Det är byggt för att använda minimalt med processor- och minnesresurser och ge hög genomströmning i båda riktningarna.',
  'Detta paket innehåller de headerfiler som behövs för att utveckla program med libwebsockets samt ett statiskt bibliotek.']),
 'basket':('Mångsidigt program för anteckningar',[
  'Programmet ger dig så många korgar (lådor) du vill ha. Olika slags objekt (texter, webbadresser, bilder med mera) kan dras och släppas i dem.',
  'Objekt kan redigeras, kopieras och dras. Därmed kan de ordnas efter användarens önskemål. BasKet låter dig också samla alla önskade objekt på ett ställe, ha data till hands, göra anteckningar med mera.']),
 'libvkd3d-shader1':('Översättning från Direct3D 12 till Vulkan – skuggningsbibliotek',[
  'Ett bibliotek för 3D-grafik som tillhandahåller ett API liknande Direct3D 12 och bygger på Vulkan-biblioteket.',
  'Detta paket tillhandahåller vkd3d:s skuggningsbibliotek.']),
 'libwebsockets-evlib-glib':('Lättviktsbibliotek för WebSocket i C',[
  'Libwebsockets är ett lättviktsbibliotek skrivet i ren C för både WebSocket-klienter och servrar. Det är byggt för att använda minimalt med processor- och minnesresurser och ge hög genomströmning i båda riktningarna.',
  'Detta paket innehåller det delade biblioteket för insticksmodulen evlib_glib.']),
 'fonts-tlwg-typewriter-ttf':('Thai TlwgTypewriter, TrueType-typsnitt',[
  'Detta paket tillhandahåller det thailändska typsnittet TlwgTypewriter från TLWG i TrueType-format.',
  'Typsnittet är ett thailändskt semi-fastbreddstypsnitt, vilket innebär att alla glyfer har samma bredd utom kombinerande tecken.',
  'Glyfernas former är utformade för att likna thailändska X-bitmappstypsnitt för terminaler.']),
 'elpa-org-roam':('Icke-hierarkiska anteckningar med Emacs Org-mode',[
  'Org-roam är en lösning för enkelt, icke-hierarkiskt antecknande med Org-mode. Med Org-roam flyter anteckningarna naturligt, vilket gör antecknandet roligt och enkelt. Org-roam bör också fungera direkt för alla som redan använder Org-mode för sin personliga wiki.',
  'Org-roam är en kopia av det proprietära programmet Roam Research.',
  'Detta paket innehåller Emacs Lisp-koden.']),
 'gambas3-gb-form-htmlview':('Lättviktskomponent för HTML i Gambas',[
  'Gambas är en fri utvecklingsmiljö som bygger på en Basic-tolk med objekttillägg, ungefär som Visual Basic(tm), men det är ingen klon.',
  'Denna komponent tillhandahåller en HTML-komponent som bygger på litehtml.']),
 'libreoffice-style-sukapura':('Kontorspaket – symbolstilen Sukapura',[
  'LibreOffice är ett fullfjädrat kontorspaket som nästan direkt kan ersätta Microsoft(R) Office.',
  'Detta paket innehåller symbolstilen ”sukapura”.'])
}

def main():
 staged={r['package'] for r in json.loads(EVIDENCE.read_text())}
 latest={}
 for e in complete_records(LOG):
  if e.get('item') and e.get('package') in TEXT:latest[e['package']]=e['item']
 accepted=[]
 for name,(short,paras) in TEXT.items():
  if name in staged or name not in latest:continue
  old=latest[name]
  if source_held(old):continue
  assert sha(old['original_short'],old['original_long'])==old['source_sha256']
  long='\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',
                      break_long_words=False,break_on_hyphens=False) for p in paras)
  row=dict(old,candidate_short=short,candidate_long=long,language_checked=True,
           second_pass_checked=False,live_source_checked=True)
  if structure_issues(row['original_long'],long) or issues(row):
   print(name,'language held',issues(row),flush=True);continue
  validate(row)
  try:
   time.sleep(8)
   desc,published=verify_description(row,delay=8,with_publication=True)
  except (OSError,ValueError,RuntimeError) as exc:
   print(name,'live check deferred',type(exc).__name__,flush=True);continue
  if published:
   print(name,'already has Swedish on DDTP',flush=True);continue
  entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
             item=row,status='compared',manual_note='Assistant compared English and Swedish terminology, meaning and identifiers.',
             compared_at=time.time())
  accepted.append((row,entry))
  print(name,'source verified',desc,flush=True)
 if accepted:
  with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
   fcntl.flock(lock,fcntl.LOCK_EX)
   stage(accepted)
if __name__=='__main__':main()
