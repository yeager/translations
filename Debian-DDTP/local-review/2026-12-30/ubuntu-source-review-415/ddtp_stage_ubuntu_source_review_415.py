#!/usr/bin/env python3
"""Stage source-compared corrections to unreviewed Ubuntu suggestions."""
import fcntl,json,time
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha

REVIEW={
'ipp-usb': ('Demon för stöd för IPP över USB för skrivare',[
'ipp-usb är en drivrutin i användarutrymmet för USB-enheter (skrivare, skannrar och multifunktionsenheter, MFC) som stöder protokollet IPP över USB. Den gör att dessa USB-enheter kan visas som vanliga nätverksskrivare.',
'Den är avsedd att ersätta demonen ippusbxd, som tidigare användes för detta ändamål. Jämfört med ippusbxd har den en genomgripande omarbetad arkitektur och åtgärdar alla dess större brister och problem.']),
'libsbc1': ('SBC CODEC – bibliotek för körning',[
'Detta tillhandahåller biblioteket och verktyget som hanterar SBC (subbandskodek) i A2DP (Advanced Audio Distribution Profile).',
'Detta paket innehåller körningsbiblioteket för sbc.']),
'switcheroo-control': ('D-Bus-tjänst för att kontrollera tillgången till dubbla GPU:er',[
'På system med både en integrerad och en dedikerad GPU gör detta paket som standard att den integrerade GPU:n används för att spara ström.',
'Du kan starta enskilda program med den dedikerade GPU:n genom att köra dem med miljövariabeln DRI_PRIME=1. Du kan också högerklicka på programmet (när det inte körs) i GNOME Shells aktivitetsöversikt och välja alternativet ”Starta med dedikerat grafikkort”.',
'Om detta standardbeteende inte passar kan du avinstallera paketet eller ange xdg.force_integrated=0 som ett kommandoradsalternativ för kärnan i startladdaren.']),
'libvdpau1': ('API för videodekodning och presentation för Unix (bibliotek)',[
'VDPAU (Video Decode and Presentation API for Unix) är ett bibliotek med öppen källkod (libvdpau) och ett API som ursprungligen utformades av NVIDIA för GeForce 8-serien och senare GPU-maskinvara. Det är avsett för X Window System på Unix-operativsystem (inklusive Linux, FreeBSD och Solaris). Detta VDPAU-API gör det möjligt för videoprogram att avlasta delar av videodekodningen och efterbearbetningen av video till GPU:ns videomaskinvara.',
'Detta paket innehåller VDPAU:s skal- och spårningsbibliotek.']),
'libfwupd3': ('Bibliotek för demonen för firmwareuppdatering',[
'fwupd är en demon som gör det möjligt för program i användarsessionen att uppdatera enheters firmware. Du kan använda en grafisk programhanterare (GUI) som GNOME Software för att visa och tillämpa uppdateringar, kommandoradsverktyget eller systemets D-Bus-gränssnitt direkt. Firmwareuppdateringar stöds för flera olika tekniker. Se https://github.com/fwupd/fwupd för mer information.',
'Detta paket innehåller biblioteket som används av demonen.']),
'libnma-common': ('NetworkManager GUI-bibliotek – översättningar',[
'Biblioteket libnma tillhandahåller Gtk+-dialogrutor och verktyg för användargränssnittet i NetworkManager.',
'Detta paket innehåller översättningar och GSettings-schemafiler.']),
'libnma-gtk4-0': ('NetworkManager GUI-bibliotek för GTK4',[
'Detta bibliotek tillhandahåller GTK 4-dialogrutor och verktyg för användargränssnittet i NetworkManager.']),
'libportal1': ('Flatpak-portalbibliotek – del utan GUI',[
'libportal tillhandahåller GIO-liknande C-API:er för de flesta Flatpak-portalernas D-Bus-gränssnitt. Det är främst avsett för installation i Flatpaks körningsmiljöer, där program kan använda det för att samverka med portaler. Det kan också användas för att testa portaltjänsterna.',
'Se beskrivningen av paketet xdg-desktop-portal för mer information om portaler.',
'Detta paket innehåller det delade biblioteket för användning av portaler utan specifik koppling till ett grafiskt gränssnitt (GUI).']),
'libnma0': ('NetworkManager GUI-bibliotek',[
'Detta bibliotek tillhandahåller GTK 3-dialogrutor och verktyg för användargränssnittet i NetworkManager.']),
'system-config-printer-common': ('Bakände och översättningsfiler för system-config-printer',[
'System-config-printer är ett grafiskt gränssnitt (GUI) skrivet i Python med GTK+ för att konfigurera en CUPS-server. Det används främst för att konfigurera utskriftssystemet på den lokala värden, men kan också användas för att konfigurera en fjärrskrivare.',
'När det gäller funktioner är målet att vara lika komplett som CUPS webbverktyg för administration, samtidigt som det är integrerat i skrivbordet.',
'Detta paket innehåller bakänden och översättningsfilerna för system-config-printer.']),
'libcanberra-gtk3-module': ('Översätter GTK3-komponenters signaler till händelseljud',[
'En GtkModule som automatiskt ansluter till alla slags händelser i ett GTK+ 3.0-program och genererar ljudhändelser från dem.']),
'libwww-perl': ('Enkelt och konsekvent gränssnitt till World Wide Web',[
'libwww-perl (även känt som LWP) är en samling Perl-moduler som tillhandahåller ett enkelt och konsekvent programmeringsgränssnitt (API) till World Wide Web. Bibliotekets främsta syfte är att tillhandahålla klasser och funktioner som gör det möjligt att skriva WWW-klienter. Det innehåller också moduler för allmänna ändamål samt en enkel serverimplementation som är kompatibel med HTTP/1.1.']),
}


def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  existing={r['package'] for r in json.loads(s.EVIDENCE.read_text())}
  jobs=[]
  for raw in json.loads(Path('DDTP-ubuntu-source-review-415.json').read_text()):
   name=raw['package']
   if name not in REVIEW or name in existing:continue
   short,paras=REVIEW[name]
   row=s.draft(dict(raw,status='language_review',local_short=short,local_paragraphs=paras))
   if not row:
    print(name,'held by draft checks',flush=True);continue
   row.update(draft_variant='ubuntu',ubuntu_sources=raw['ubuntu_sources'])
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
      item=row,status='compared',protocol='local-assistant-source-v1',
      manual_note='Compared Ubuntu suggestion with Debian source and corrected terminology and grammar.',
      compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   s.stage(jobs)
   for _,entry in jobs:s.append(entry)
  print('Source-compared candidates processed',len(jobs),flush=True)

if __name__=='__main__':main()
