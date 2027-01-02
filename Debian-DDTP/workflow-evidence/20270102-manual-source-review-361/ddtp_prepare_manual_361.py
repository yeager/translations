#!/usr/bin/env python3
"""Prepare pinned local corrections for high-ranked held descriptions."""
import hashlib,json,sqlite3
from pathlib import Path
from ddtp_build_structured_336 import build
from ddtp_build_debian_fallback import INDEX,descriptions,verify_indexes
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate

CONFIG={
 'libapt-pkg7.0':dict(source='20440df0ee8f7f3bb7540ca173d5f6136f1f06e3ff9d91561c3782dce1daed82',
 short='Körtidsbibliotek för pakethantering',
 sections=[
 'Detta bibliotek tillhandahåller gemensamma funktioner för att söka efter och hantera paket samt information om paket. Pakethanterare på högre nivå kan använda biblioteket.',
 {'intro':'Detta omfattar:',
  'bullets':[
   'Hämtning av information om paket från flera källor',
   'Hämtning av paket och alla paket som de är beroende av för att uppfylla en begäran, antingen med en intern beroendelösare eller via en extern beroendelösare',
   'Autentisering av källorna och validering av hämtade data',
   'Installation och borttagning av paket i systemet',
   'Olika överföringsmetoder för att hämta data via CD-ROM och http(s), samt ett gränssnitt för att lägga till fler metoder som tor+http(s) (apt-transport-tor).'] }]),
 'xserver-xorg-video-amdgpu':dict(source='aa1bfba01f88d3b3ad6bf45096686833211cdcecf2a724aeab2525515f38a63d',
 short='X.Org X-server – AMDGPU-grafikdrivrutin',
 sections=[
 'Detta paket tillhandahåller drivrutinen amdgpu för AMD Radeon-kort. Följande chipfamiljer bör ha stöd: Bonaire, Hawaii, Kaveri, Kabini, Mullins, Iceland, Tonga, Carrizo, Fiji, Stoney.',
 'Mer information om X.Org finns på: <URL:http://www.X.org>',
 'Paketet bygger på drivrutinsmodulen xf86-video-amdgpu för X.Org.']),
 'libsort-naturally-perl':dict(source='5298bcdc4d6f837f098121f84d4c16f741b000da3ec8e26946da1a6bf2f7e013',
 short='Naturlig sortering – lexikografisk sortering med numeriska delsträngar',
 sections=['Sort::Naturally exporterar funktionerna nsort och ncmp, som används för att implementera en algoritm för ”naturlig sortering”. Vid sådan sortering jämförs numeriska delsträngar numeriskt och övriga ordtecken lexikografiskt.']),
 'dolphin':dict(source='3a26b921592513af06ae52d015ad18fcfab772b6b317530fb1246f00c039e934',
 short='Filhanterare',
 sections=[
 'Dolphin är KDE:s filhanterare som låter dig navigera och bläddra i innehållet på dina hårddiskar, USB-minnen, SD-kort med mera. Det går enkelt och snabbt att skapa, flytta och ta bort filer och mappar.',
 {'intro':'Funktioner omfattar:',
  'bullets':['Anpassningsbara sidopaneler','Navigering med sökvägsvisning',
   'Visningsegenskaper som sparas för varje mapp','Delade vyer','Integrerad terminal',
   'Transparent nätverksåtkomst','Möjlighet att ångra och göra om','Betyg, kommentarer och taggar']}])
}

def main():
 verify_indexes()
 db=sqlite3.connect('file:.ddtp-offline-review/queue.sqlite3?mode=ro',uri=True)
 rows={}
 for name,cfg in CONFIG.items():
  matches=db.execute("select item from jobs where package=? and source=? and status='manual_required'",(name,cfg['source'])).fetchall()
  if len(matches)==1:rows[name]=json.loads(matches[0][0])
 wanted={(n,r['description_md5']):r for n,r in rows.items()}
 verified=set()
 for f in ('Translation-en.xz','Translation-contrib-en.xz'):
  for md,n,lines in descriptions(INDEX/f):
   r=wanted.get((n,md))
   if r and lines and lines[0].startswith('Description-en: '):
    short,long=lines[0].split(': ',1)[1],'\n'.join(lines[1:])
    if ((short,long)==(r['original_short'],r['original_long'])
        and hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest()==md):
     verified.add(n)
 if verified!=set(rows):raise ValueError('Signed source mismatch')
 out=[]
 for n,r in rows.items():
  draft=build(r,CONFIG[n])
  draft.update(candidate_short=draft['local_short'],candidate_long=draft['structured_candidate_long'],
               previous_candidate_sha256=candidate_sha(r),advisory_only=True)
  validate(dict(draft,language_checked=True))
  out.append(draft)
 with Path('DDTP-manual-corrections-361.json').open('w') as f:
  json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
 print('Prepared',len(out),'signed-source corrections for separate comparison')

if __name__=='__main__':main()
