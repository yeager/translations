#!/usr/bin/env python3
"""Build source-bound structured translations for four signed descriptions."""
import json
import textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
from ddtp_offline_fallback import signed_rows

DRAFTS={
 'fuse-emulator-gtk':dict(source='8ea02afb2628b7036c8ef0e3800b7c1c6da08a99be85603f31dd73ffe744aec1',
  short='The Free Unix Spectrum Emulator (GTK-versionen)',
  sections=[
   'Fuse är en emulator för Sinclair ZX Spectrum. Den stöder flera modeller (däribland 16K/48K/128K/+2/+2A/+3 och några kloner) med en mycket trogen återgivning av bild och ljud.',
   {'intro':'Funktionerna omfattar:',
    'bullets':[
     'Trogen emulering av Spectrum 16K/48K/128K/+2/+2A/+3.',
     'Fungerande emulering av Spectrum +3e och SE, Timex TC2048, TC2068 och TS2068, Pentagon 128, ”512” (Pentagon 128 med extra minne) och 1024 samt Scorpion ZS 256.',
     'Körs i verklig Speccy-hastighet på alla datorer som du sannolikt använder.',
     'Kan läsa ögonblicksbilder i Z80-, SZX- och SNA-format, virtuella bandfiler i TAP- och TZX-format (inklusive accelererad inläsning), MDR-mikrodriftsavbilder och DSK-diskettavbilder, bland många andra.',
     'Ljud.',
     'Inbyggd debugger.',
     'Emulering av de flesta vanliga styrspakarna för Spectrum (däribland Kempston-, Sinclair- och Cursor-styrspakar).',
     'Emulering av några av de skrivare som kunde anslutas till Spectrum.',
     'Stöd för RZX-formatet för inmatningsinspelningar, inklusive återspolning och ”competition mode”.',
     'Inspelning av filmer till FMF-filer.',
     'Emulering av gränssnitten Currah µSource, DivIDE, DivMMC, Interface 1, Kempston-musen, Multiface One/128/3, Spectrum +3e, ZXATASP, ZXCF och ZXMMC.',
     'Emulering av ljudgränssnitten Covox, Fuller audio box, Melodik och SpecDrum.',
     'Emulering av diskettsystemen Beta 128, +D, Didaktik 80/40, DISCiPLE och Opus Discovery.',
     'Emulering av nätverksgränssnitten Spectranet och SpeccyBoot.',
     'Stöd för Bluetooth-tangentbordet Recreated ZX Spectrum.']},
   'Detta paket innehåller binärfilerna för GTK-versionen av Fuse.']),
 'luminance-hdr':dict(source='69eaf9c35a0e871d266c5c52a0d0f24f0b2039d74978dd8edbbdcb8bf8a868f3',
  short='Grafiskt gränssnitt för arbete med HDR-bilder',
  sections=[
   {'intro':'Funktioner:',
    'bullets':['Skapa en HDR-fil från en uppsättning bilder av samma scen tagna med olika exponering (formaten JPEG, TIFF med 8 eller 16 bitar och RAW).',
     'Spara och läsa in HDR-bilder.','Rotera och ändra storlek på HDR-bilder.',
     'Tonmappa HDR-bilder.','Kopiera Exif-data mellan bilduppsättningar.']},
   {'intro':'HDR-format som stöds:',
    'bullets':['OpenEXR (filändelsen exr).','Radiance RGBE (filändelsen hdr).',
     'TIFF-format med 16 bitar, 32 bitar (flyttal) och LogLuv (filändelsen tiff).',
     'RAW-bildformat (olika filändelser).','PFS:s inbyggda format (filändelsen pfs).']},
   'LDR-format som stöds: JPEG, PNG, PPM, PBM, TIFF (8 bitar).']),
 'teem-apps':dict(source='dd4f192522c881c6e8c0fdf819f17c2d6f8eb9f77c7550dd10ec9d53e25d795b',
  short='Kommandoradsverktyg för vetenskapliga data och bilder',
  sections=[
   'Teem är en samordnad grupp bibliotek för att representera, bearbeta och visualisera vetenskapliga rasterdata. Teem innehåller kommandoradsverktyg som gör det möjligt att snabbt tillämpa bibliotekens funktioner på filer och strömmar utan att skriva kod. De viktigaste och mest användbara biblioteken i Teem är:',
   {'intro':'','bullets':[
    'Nrrd (och kommandoradsverktyget unu som bygger på det) stöder en rad operationer för att omvandla N-dimensionella rasterdata (omsampling, beskärning, skivning, projicering, histogram med mera) samt NRRD-formatet för lagring av arrayer och deras metadata.',
    'Gage: snabba faltningbaserade mätningar vid godtyckliga punkter i volymdata (skalär, vektor, tensor med mera).',
    'Mite: flerstårdad volymrendering med strålkastning och överföringsfunktioner baserade på alla storheter som Gage kan mäta.',
    'Ten: för skattning, bearbetning och visualisering av diffusionstensorfält, däribland metoder för fibertraktografi.']},
   'Detta paket innehåller några enkla kommandoradsverktyg som ger snabb och enkel åtkomst till funktionerna i de olika biblioteken.'])
}

DRAFTS={name:config for name,config in DRAFTS.items() if name=='teem-apps'}

def build(row,config):
 if row['source_sha256'] != config['source'] or sha(row['original_short'],row['original_long']) != config['source']:
  raise ValueError('Source revision changed')
 def wrap(t):
  return textwrap.fill(t,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)
 parts=[]
 for section in config['sections']:
  if isinstance(section,str):
   parts.append(wrap(section))
   continue
  lines=[wrap(section['intro'])] if section['intro'] else []
  lines += [textwrap.fill(t,79,initial_indent='  - ',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False) for t in section['bullets']]
  if section.get('tail'):lines.append(wrap(section['tail']))
  parts.append('\n'.join(lines))
 target='\n .\n'.join(parts)
 problems=structure_issues(row['original_long'],target)
 if problems:raise ValueError((row['package'],problems))
 return dict(row,local_short=config['short'],local_paragraphs=parts,
  structured_candidate_long=target,structured_source_sha256=config['source'],
  structured_candidate_sha256=sha(config['short'],target),advisory_only=True)

def main():
 rows={r['package']:r for r in signed_rows(Path.cwd()) if r['package'] in DRAFTS}
 drafts=[]
 for name,config in DRAFTS.items():
  row=build(rows[name],config)
  row.update(candidate_short=row['local_short'],candidate_long=row['structured_candidate_long'])
  drafts.append(row)
 with Path('DDTP-structured-reviewed-340.json').open('w') as out:
  json.dump(drafts,out,ensure_ascii=False,indent=2);out.write('\n')
 print('Prepared',len(drafts),'source-bound drafts')
if __name__=='__main__':main()
