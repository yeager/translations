#!/usr/bin/env python3
"""Build source-bound Swedish drafts for current Forky image and boot packages."""
import json
from pathlib import Path
from ddtp_build_structured_drafts import build
from ddtp_offline_fallback import signed_rows

DRAFTS={
 'libjxr-tools':dict(
  source='ab3f2deec5a719d72684b2391cadfdfe0d3c221e0e40c809fadf91efd249c04c',
  short='JPEG-XR-bibliotek – kommandoradsprogram',
  sections=[
   'JPEG XR är en godkänd internationell ISO/IEC-standard med den officiella beteckningen ISO/IEC 29199-2.',
   'JPEG XR utvecklades vid Microsoft Research och lanserades först offentligt som formatet HD Photo i Windows Vista.',
   {'intro':'För webbutvecklare har JPEG XR flera intressanta funktioner. Några stora fördelar jämfört med andra bildformat som JPEG, PNG, OpenEXR och TIFF visas här.',
    'bullets':[
     'Bättre komprimering (40 % mindre än JPEG)',
     'Förlustfritt läge (bättre komprimering än PNG)',
     'Alfakanal (komprimerar färg med förlust och alfa förlustfritt)',
     'Utökat bitdjup (stöder 8, 16 och 32 bitar per kanal)',
     'Progressiv avkodning',
     'Avancerade avkodningsfunktioner (rutbaserad layout för effektiv åtkomst till intressanta bildområden)']},
   'Paketet tillhandahåller kommandoradsverktygen för JPEG XR-biblioteken (JxrDecApp och JxrEncApp).']),
 'grub-pc':dict(
  source='70c1f8d02b321689248a45079743b7385735144c51426a6da5afc8566261645b',
  short='GRand Unified Bootloader, version 2 (PC/BIOS-version)',
  sections=[
   'GRUB är en portabel och kraftfull starthanterare. Den här versionen av GRUB har en renare konstruktion än föregångarna och tillhandahåller följande nya funktioner.',
   {'intro':'','bullets':[
    'Skript i grub.cfg med BASH-liknande syntax.',
    'Stöd för moderna partitionsscheman som GPT.',
    'Modulär generering av grub.cfg via update-grub. Paket som tillhandahåller GRUB-tillägg kan lägga till egna skriptregler och utlösa uppdateringar genom att anropa update-grub.',
    'VESA-baserat grafikläge med stöd för bakgrundsbilder och fullständiga 24-bitarsfärger.',
    'Stöd för utökade teckenuppsättningar. Användare kan skriva UTF-8-text i sina menyposter.']},
   'Detta är ett beroendepaket för en version av GRUB som har byggts för den traditionella PC/BIOS-arkitekturen. Genom att installera paketet anger man att denna version av GRUB ska vara den aktiva starthanteraren.'])
}
def main():
 rows={r['package']:r for r in signed_rows(Path.cwd())}
 drafts=[build(rows[n],config) for n,config in DRAFTS.items()]
 with Path('DDTP-review-workbench-fallback-list-reviewed-484.json').open('x') as f:
  json.dump(drafts,f,ensure_ascii=False,indent=2);f.write('\n')
 for row in drafts:row.update(candidate_short=row['local_short'],candidate_long=row['structured_candidate_long'])
 with Path('DDTP-structured-reviewed-484.json').open('x') as f:
  json.dump(drafts,f,ensure_ascii=False,indent=2);f.write('\n')
 print('Prepared',len(drafts),'source-bound drafts')
if __name__=='__main__':main()
