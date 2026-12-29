#!/usr/bin/env python3
"""Prepare two source-aligned paragraph corrections without submitting them."""
import json
import textwrap
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_send_parallel import validate

ROOT = Path(__file__).resolve().parent
TEXT = {
    'qml-module-org-kde-kirigami2': (
        'uppsättning QtQuick-komponenter för mobila enheter',
        ['Kirigami är en uppsättning QtQuick-komponenter som för närvarande riktar sig '
         'till mobila enheter, både Plasma Mobile och Android. I framtiden ska de även '
         'rikta sig till skrivbordet. Komponenterna på hög nivå gör det möjligt att '
         'skapa program som ser bra ut och fungerar bra på både mobila enheter och '
         'skrivbord och följer Kirigamis riktlinjer för mänskliga gränssnitt. De riktar '
         'sig till alla som vill skapa ett program med QtQuick som huvudsakligt '
         'gränssnitt, särskilt för mobila plattformar, utan att lägga till många '
         'beroenden. De fungerar på bland annat Plasma Mobile, Linux på skrivbordet, '
         'Android och Windows.']),
    'gir1.2-gtksource-300': (
        'GIR-filer för GTK+-komponenten för syntaxmarkering',
        ['libgedit-gtksourceview är ett bibliotek som utökar GtkTextView, GTK:s '
         'standardkomponent för textredigering på flera rader. Biblioteket ger stöd '
         'för syntaxmarkering, ångra och gör om, inläsning och sparande av filer, '
         'sökning och ersättning, ett kompletteringssystem, utskrift, visning av '
         'radnummer och andra funktioner som är typiska för en källkodsredigerare.',
         'Detta paket innehåller information för GObject-introspektion.'])
}

def main():
    triage = json.loads((ROOT/'DDTP-signed-qa-triage.json').read_text())
    output = []
    for finding in triage['findings']:
        name = finding['package']
        if name not in TEXT or finding['status'] != 'requires_source_review':
            continue
        batch = ROOT/'.ddtp-signed-qa'/finding['release_sha256']/finding['batch']
        row = next(r for r in json.loads(batch.read_text()) if r['package'] == name)
        if (sha(row['original_short'], row['original_long']) != finding['source_sha256']
            or candidate_sha(row) != finding['candidate_sha256']):
            raise ValueError(f'{name}: source or candidate changed')
        short, paragraphs = TEXT[name]
        long = '\n .\n'.join(textwrap.fill(p, 79, initial_indent=' ', subsequent_indent=' ',
                                         break_long_words=False, break_on_hyphens=False)
                               for p in paragraphs)
        fixed = dict(row, candidate_short=short, candidate_long=long,
                     previous_sha256=candidate_sha(row), advisory_only=True,
                     language_checked=True, second_pass_checked=False,
                     review_note='Compared source and removed unrelated package material.')
        validate(fixed)
        output.append(fixed)
    if len(output) != len(TEXT):
        raise ValueError('Finding inventory changed')
    (ROOT/'DDTP-signed-qa-fixes-004.json').write_text(
        json.dumps(output, ensure_ascii=False, indent=2)+'\n')
    print(f'{len(output)} source-aligned corrections prepared')

if __name__ == '__main__':
    main()
