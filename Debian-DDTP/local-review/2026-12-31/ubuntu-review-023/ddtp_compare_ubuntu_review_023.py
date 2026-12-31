#!/usr/bin/env python3
"""Compare the next signed-source-matched Swedish drafts."""
import json
import textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha

ROOT = Path(__file__).resolve().parent

def wrap(s):
    return textwrap.fill(s, 76, initial_indent=' ', subsequent_indent=' ',
                         break_long_words=False, break_on_hyphens=False)

def write(name, obj):
    (ROOT / name).write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')

def main():
    rows = json.loads((ROOT / 'DDTP-ubuntu-review-selection-023.json').read_text())
    proposals, equivalent = [], []
    for r in rows:
        n, s, l = r['package'], r['candidate_short'], r['candidate_long']
        note = None
        if n == 'python3-sphinx-bootstrap-theme':
            s = 'Bootstrap-tema för Sphinx (Python 3)'
            note = 'Preserve the Bootstrap product name.'
        elif n == 'python3-sphinxcontrib.restbuilder':
            s = 'Tillägg för att skapa reStructuredText-filer med Sphinx (Python 3)'
            l = l.replace('restbuilder matar ut resultatet som','restbuilder skriver resultatet till')
            note = 'Clarify output files and product terminology.'
        elif n == 'python3-time-machine':
            l = wrap('time-machine gör det möjligt för Python-kod, vanligtvis tester, att simulera aktuell tid genom att ange ett datum att resa tillbaka till.')
            note = 'Clarify simulation of the current time.'
        elif n == 'python3-vispy':
            l = l.replace('Vispy','VisPy')
            note = 'Preserve the project capitalization.'
        elif n == 'fonts-ferrite-core':
            s = 'Geometriskt visningstypsnitt med futuristiskt utseende'
            l = l.replace('Den här displaytypsnitt är byggd','Det här visningstypsnittet är byggt')
            note = 'Correct agreement and typeface terminology.'
        elif n == 'fonts-gamaliel':
            s = 'Gotiskt typsnitt'
            note = 'Translate blackletter as gotiskt typsnitt.'
        elif n == 'fonts-levien-museum':
            s = 'Familj av digitala nytolkningar av metalltypsnittet Centaur'
            l = l.replace('Museum Sixty är baserat','Museum Sixty bygger').replace('Museum Fourteen är baserat','Museum Fourteen bygger').replace('Museum Bible är baserad','Museum Bible bygger').replace('Museum Foundry är baserat','Museum Foundry bygger')
            l = l.replace('60-punkters metalltypsnittet','metalltypsnittet på 60 punkter').replace('14-punkters metalltypsnittet','metalltypsnittet på 14 punkter').replace('18-punkts metalltypsnittet','metalltypsnittet på 18 punkter')
            note = 'Clarify the typeface revivals and point sizes.'
        elif n == 'fonts-ocr-b':
            l = l.replace('Tillhandahåller typsnittet','Paketet innehåller typsnittet').replace('bilnummerplåtar','registreringsskyltar')
            note = 'Clarify the subject and vehicle registration plates.'
        elif n == 'fonts-tomsontalks':
            s = 'Typsnitt för serietext'
            l = l.replace('ett serieteckningsfont','ett typsnitt för serietext')
            note = 'Use Swedish lettering terminology.'
        elif n == 'gnome-mastermind':
            l = l.replace('det här brädspel','det här brädspelet').replace('knäcka en kod','lista ut en färgkod').replace('är korrekt\n gissade','har gissats rätt')
            note = 'Clarify the board-game rules and agreement.'
        elif n == 'python3-fast-histogram':
            l = l.replace('vanliga bin','regelbundna intervall').replace('inte kompromissar med prestandan','bevarar prestandan')
            note = 'Clarify histogram bins and performance.'
        elif n == 'python3-halo':
            s = 'Bibliotek med animerade terminalindikatorer för Python 3'
            l = wrap('Biblioteket visar animerade indikatorer i terminalen under exempelvis inläsning och bearbetning i Python 3.')
            note = 'Clarify terminal spinner wording.'
        elif n == 'python3-mistune0':
            l = l.replace('en flaggad version','en separat version').replace('renderingsfunktioner','funktioner för rendering')
            note = 'Clarify the separately packaged older version.'
        elif n == 'python3-ntc-templates':
            s = 'TextFSM-mallar för nätverksenheter och Python-gränssnitt till CliTable'
            l = wrap('Detta paket innehåller TextFSM-mallar för nätverksenheter och ett Python-gränssnitt till TextFSM:s CliTable. TextFSM förenklar tolkningen av kommandoradskommandon.')
            note = 'Clarify wrapper and command parsing terminology.'
        elif n == 'python3-proxmoxer':
            s = 'Python-gränssnitt till Proxmox 2.x API (HTTP och SSH)'
            l = l.replace('ett skalprogram för Proxmox REST API v2','ett gränssnitt till Proxmox REST API v2').replace('programmera, skapa, radera och hantera instanser av','programmässigt skapa, radera och hantera')
            note = 'Correct wrapper terminology and operations.'
        if note is None or (s, l) == (r['candidate_short'], r['candidate_long']):
            r.update(comparison='equivalent', comparison_note=note or 'Source meaning and names preserved.')
            equivalent.append(dict(r, language_checked=True, review_note=r['comparison_note']))
            continue
        if n != 'python3-absl' and n != 'python3-diskcache':
            l = '\n .\n'.join(wrap(' '.join(p.split())) for p in l.split('\n .\n'))
        r.update(comparison='needs_correction', comparison_note=note)
        proposals.append(dict(r, candidate_short=s, candidate_long=l,
            previous_sha256=r['candidate_sha256'], candidate_sha256=sha(s, l),
            language_checked=True, review_note=note))
    write('DDTP-ubuntu-comparisons-023.json', rows)
    write('DDTP-ubuntu-proposals-023.json', proposals)
    write('DDTP-ubuntu-equivalent-023.json', equivalent)
    print('Corrected', len(proposals), 'retained', len(equivalent))

if __name__ == '__main__':
    main()
