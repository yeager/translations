#!/usr/bin/env python3
"""Build source-bound Unicode list translations from signed Debian English."""
import json
from pathlib import Path
from ddtp_build_structured_drafts import build
from ddtp_offline_fallback import signed_rows

COMMON = [
 'De flesta moderna program bygger på Unicode-standarden. I minnet representeras Unicode-strängar med antingen UTF-8 eller UTF-16. UTF-8 är de facto-standarden på webben (JSON, HTML osv.) och har blivit standard i många populära programmeringsspråk (Go, Zig, Rust, Swift osv.). UTF-16 är standard i Java, C# och många Windows-tekniker.',
 'Alla byteföljder är inte giltiga Unicode-strängar. Det är osäkert att använda Unicode-strängar i UTF-8 och UTF-16LE utan att först validera dem. Dessutom behöver vi ofta konvertera strängar mellan kodningar genom omkodning. Av säkerhetsskäl bör sådan omkodning vara validerande: den bör vägra att omkoda felaktiga strängar.',
 'Det här biblioteket tillhandahåller snabba Unicode-funktioner som',
 {'intro':'',
  'bullets':[
   'Validering av ASCII, UTF-8, UTF-16LE/BE och UTF-32, med och utan felidentifiering',
   'Omkodning från Latin1 till UTF-8',
   'Omkodning från Latin1 till UTF-16LE/BE',
   'Omkodning från Latin1 till UTF-32',
   'Omkodning från UTF-8 till Latin1, med eller utan validering och med eller utan felidentifiering',
   'Omkodning från UTF-8 till UTF-16LE/BE, med eller utan validering och med eller utan felidentifiering',
   'Omkodning från UTF-8 till UTF-32, med eller utan validering och med eller utan felidentifiering',
   'Omkodning från UTF-16LE/BE till Latin1, med eller utan validering och med eller utan felidentifiering',
   'Omkodning från UTF-16LE/BE till UTF-8, med eller utan validering och med eller utan felidentifiering',
   'Omkodning från UTF-32 till Latin1, med eller utan validering och med eller utan felidentifiering',
   'Omkodning från UTF-32 till UTF-8, med eller utan validering och med eller utan felidentifiering',
   'Omkodning från UTF-32 till UTF-16LE/BE, med eller utan validering och med eller utan felidentifiering',
   'Omkodning från UTF-16LE/BE till UTF-32, med eller utan validering och med eller utan felidentifiering',
   'Beräkning av storleken på motsvarande Latin1-sträng från en UTF-8-sträng',
   'Beräkning av storleken på motsvarande UTF-16-sträng från en UTF-8-sträng',
   'Beräkning av storleken på motsvarande UTF-32-sträng från en UTF-8-sträng (motsvarar att räkna UTF-8-tecken)',
   'Beräkning av storleken på motsvarande Latin1-sträng från en UTF-16LE/BE-sträng',
   'Beräkning av storleken på motsvarande UTF-8-sträng från en UTF-16LE/BE-sträng',
   'Beräkning av storleken på motsvarande UTF-8- eller UTF-16LE-sträng från en UTF-32-sträng',
   'Beräkning av storleken på motsvarande UTF-32-sträng från en UTF-16LE/BE-sträng (motsvarar att räkna UTF-16-tecken)',
   'Räkning av UTF-8- och UTF-16LE/BE-tecken',
   'Byteordningsbyte för UTF-16 (UTF16-LE/BE till UTF-16-BE/LE)',
   'Konvertering från WHATWG:s toleranta base64 till binärdata (med eller utan URL-kodning)',
   'Konvertering från binärdata till base64 (med eller utan URL-kodning).']},
 'Funktionerna accelereras med SIMD-instruktioner (t.ex. ARM NEON, SSE, AVX, AVX-512, RISC-V Vector Extension, LoongSon och POWER). När strängarna innehåller hundratals tecken kan vi ofta koda om dem med hastigheter som överstiger en miljard tecken per sekund. Du kan förvänta dig höga hastigheter inte bara för engelska strängar (ASCII), utan även för kinesiska, japanska, arabiska osv. Vi hanterar hela teckenområdet, inklusive exempelvis emojier.',
 'Biblioteket kompileras till ett litet bibliotek på några hundra kilobyte. Funktionerna kastar inga undantag och allokerar inget minne. Vi har omfattande tester och prestandamätningar.'
]
PINS = {
 'libsimdutf39': ('bcd43500b2c347bf4077ee05cfed4fb2e3cfa908efe6ddb501f9a9be0644045b', 'Snabb validering och omkodning av Unicode', 'Detta paket innehåller det delade biblioteket.'),
 'libsimdutf-dev': ('37b2b7e4d3411dbf0d52f226de1a4644524608a5284bdc611db13938866d32c9', 'Snabb validering och omkodning av Unicode – utvecklingsfiler', 'Detta paket innehåller utvecklingsfilerna.')
}

def main():
 rows={r['package']:r for r in signed_rows(Path.cwd()) if r['package'] in PINS}
 drafts=[]
 for name,(source,short,tail) in PINS.items():
  row=build(rows[name],dict(source=source,short=short,sections=[*COMMON,tail]))
  row.update(candidate_short=row['local_short'],candidate_long=row['structured_candidate_long'])
  drafts.append(row)
 with Path('DDTP-structured-reviewed-335.json').open('w') as out:
  json.dump(drafts,out,ensure_ascii=False,indent=2);out.write('\n')
 print('Prepared',len(drafts),'source-bound drafts')
if __name__=='__main__':main()
