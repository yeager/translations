#!/usr/bin/env python3
"""Stage source-compared Ubuntu suggestions, batch 418."""
import fcntl,json,time
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha

REVIEW={
'libgudev-1.0-dev': ('Utvecklingsfiler för libgudev-1.0',[
'Detta paket innehåller filerna som behövs för att utveckla program som använder libgudev-1.0.']),
'xdg-desktop-portal-hyprland': ('Bakände för XDG Desktop Portal för Hyprland',[
'Detta paket tillhandahåller en bakände för XDG Desktop Portal för Hyprland. Det är ett program som låter andra program kommunicera snabbt med kompositorn via D-Bus.',
'Du behöver inte använda xdg-desktop-portal-hyprland. Hyprland fungerar med xdg-desktop-portal-wlr, men xdg-desktop-portal-hyprland har fler funktioner, till exempel fönsterdelning.',
'Omvänt fungerar xdg-desktop-portal-hyprland även med andra wlroots-baserade kompositorer, men då är det begränsat till funktionerna i xdg-desktop-portal-wlr och övriga funktioner inaktiveras.']),
'extra-xdg-menus': ('Extra menykategorier för program i GNOME och KDE',[
'Detta paket installerar olika valfria extra skrivbordsmenyer för att gruppera program i GNOME, KDE och andra skrivbordsmiljöer som följer XDG-menyspecifikationen.',
'För närvarande lägger detta paket till avsnitten Elektronik och HamRadio i menyn Program.',
'De extra menyerna kan aktiveras eller inaktiveras på systemnivå eller per användare med de medföljande skripten exmenen och exmendis.']),
'libdb5.3-dev': ('Berkeley v5.3-databasbibliotek (utveckling)',[
'Detta är utvecklingspaketet som innehåller headerfiler och statiska bibliotek för Berkeley v5.3-databasbiblioteket.']),
'plasma-wayland-protocols': ('Wayland-protokoll för Plasma',[
'Detta paket innehåller Wayland-protokoll som inte är standardiserade och som används i KDE Plasma.']),
'python3-thrift': ('Python 3-bibliotek för Thrift',[
'Thrift är ett programvaruramverk för utveckling av tillförlitlig och högpresterande kommunikation och dataserialisering. Det kombinerar en programvarustack med kodgenerering för att bygga tjänster som fungerar sömlöst med flera olika programmeringsspråk.',
'Detta paket tillhandahåller Python 3-bindningarna för Thrift.']),
'r-cran-isoband': ('Generera isolinjer och isoband från regelbundet fördelade höjdvärden',[
'Grids är en snabb C++-implementation för att generera konturlinjer (isolinjer) och konturpolygoner (isoband) från regelbundet fördelade rutnät med höjddata.']),
'libpam-heimdal': ('PAM-modul för Heimdal Kerberos',[
'En Kerberos PAM-modul byggd mot Heimdal-biblioteken. Den stöder autentisering mot en Kerberos KDC, hämtning av biljetter och ifyllning av en inledande biljettcache, auktorisering av användare via en ~/.k5login-fil samt ändring av Kerberos-lösenord.']),
'libset-scalar-perl': ('Perl-gränssnitt för operationer på ändliga mängder',[
'Set::Scalar tillhandahåller ett gränssnitt för arbete med ändliga, oordnade mängder av element. Det går att skapa, ändra, visa, jämföra och härleda mängder samt beräkna potensmängder och kartesiska produkter av mängder. Det tillhandahåller också överlagrade operatorer för de flesta operationer.']),
'teensy-loader-cli': ('Ladda och kör program på din Teensy-mikrokontroller',[
'Se https://www.pjrc.com/teensy/ för en introduktion till Teensy-familjen av USB-baserade utvecklingssystem för mikrokontroller.',
'Teensy loader cli är ett kommandoradsalternativ till den grafiska Teensy loader som ingår i Teensyduino. CLI-versionen föredras av avancerade användare som vill automatisera programmeringen, vanligen från en Makefile eller liknande.']),
'xfce4-timer-plugin': ('Timerinsticksmodul för Xfce-panelen',[
'Med denna insticksmodul kan du lägga till timers för larm eller nedräkning i Xfce-panelen. Du kan visa ett varningsfönster, köra ett eget kommando eller göra båda när larmet går, upprepa larm med mera. Timerns förlopp visas som en förloppsindikator i Xfce-panelen och den återstående tiden visas i verktygstipset.']),
'emacs-pgtk': ('GNU Emacs-redigerare (med GTK+ Wayland GUI-stöd)',[
'GNU Emacs är en utbyggbar, självdokumenterande textredigerare. Detta paket innehåller en version av Emacs med ett grafiskt användargränssnitt baserat på GTK+ för Wayland.',
'Om du uteslutande använder X11 bör du installera emacs-gtk. PGTK-porteringen fungerar sämre än standardbygget med GTK+ i flera avseenden.']),
'libhash-multivalue-perl': ('Modul för lagring av flera värden per nyckel i en hash',[
'Hash::MultiValue är en Perl-modul som tillhandahåller ett objekt och en vanlig hashreferens som kan innehålla flera värden per nyckel. Hashen fungerar som en hashreferens med ett enda värde, men tillhandahåller också ett API för att uttryckligen hämta flera värden på begäran.']),
'ibus-libpinyin': ('Intelligent Pinyin-inmatningsmetod för IBus',[
'Det innehåller en kinesisk Pinyin-inmatningsmetod för IBus som bygger på libpinyin.',
'Detta paket aktiverar inmatningsmetoden ”Intelligent Pinyin” (libpinyin).']),
'libnet-smtpauth-perl': ('Perl-modul som tillhandahåller SMTP-autentisering (Net::SMTP_auth)',[
'Net::SMTP_auth implementerar ett klientgränssnitt till AUTH-tjänsteutökningen för protokollen SMTP och ESMTP, vilket gör att ett Perl5-program kan kommunicera med och autentisera sig mot SMTP-servrar.',
'Denna modul tillhandahåller en kraftfullare miljö än Net::SMTP, som tillhandahålls av perl-modules.']),
'r-cran-broom': ('Konvertera statistiska objekt till strukturerade tibbles',[
'Sammanfattar viktig information om statistiska objekt i strukturerade tibbles. Det gör det enkelt att rapportera resultat, skapa diagram och arbeta enhetligt med många modeller samtidigt. Broom tillhandahåller tre verb som var och en ger olika typer av information om en modell. tidy() sammanfattar information om modellkomponenter, såsom koefficienter i en regression. glance() rapporterar information om en hel modell, såsom mått på anpassningens godhet, exempelvis AIC och BIC. augment() lägger till information om enskilda observationer i en datauppsättning, såsom anpassade värden eller inflytandemått.']),
}

def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  existing={r['package'] for r in json.loads(s.EVIDENCE.read_text())}
  jobs=[]
  for raw in json.loads(Path('DDTP-ubuntu-source-review-418.json').read_text()):
   name=raw['package']
   if name not in REVIEW or name in existing:continue
   short,paras=REVIEW[name]
   row=s.draft(dict(raw,status='language_review',local_short=short,local_paragraphs=paras))
   if not row:
    print(name,'held by draft checks',flush=True);continue
   row.update(draft_variant='ubuntu',ubuntu_sources=raw['ubuntu_sources'])
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
      item=row,status='compared',protocol='local-assistant-source-v1',
      manual_note='Compared Ubuntu suggestion with Debian source and corrected wording and technical terms.',
      compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   s.stage(jobs)
   for _,entry in jobs:s.append(entry)
  print('Source-compared candidates processed',len(jobs),flush=True)

if __name__=='__main__':main()
