#!/usr/bin/env python3
"""Prepare exact owner-pending header corrections after source comparison."""
import json
import re
import textwrap
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_autonomous_intake import write_json

ROOT = Path(__file__).resolve().parent
NOTES = {
 'libfreexl-dev':'FreeXL, BIFF8 och stödet för xls men inte xlsx kontrollerade.',
 'libglib2.0-dev':'GLib, byggberoenden, libgio och introspektionspaketet kontrollerade.',
 'libx11-xcb-dev':'Xlib/XCB, gemensam anslutning och modulens URL kontrollerade.',
 'libxau-dev':'Auktorisering på klient- och serversidan och paketnamn kontrollerade.',
 'libxaw7-dev':'Xaw-versionerna, stödet för Xprint och rekommendationen kontrollerade.',
 'libxdmcp-dev':'X11:s kontrollprotokoll, fjärrinloggning och modulens URL kontrollerade.',
 'libxxf86vm-dev':'Videolägestider, XFree86-tillägget och källans URL:er kontrollerade.',
 'x11proto-dev':'Protokoll på ledningen och operativsystemsspecifika funktioner kontrollerade.',
}

def main():
    _, old = current_submitted_index(ROOT)
    proposals = {r['package']:r for r in json.loads(
        (ROOT/'DDTP-header-repair-proposals.json').read_text())}
    pre = {r['package']:r for r in json.loads(
        (ROOT/'DDTP-header-pending-preflight.json').read_text())}
    rows, proofs = [], []
    for name in sorted(NOTES):
        p, row = pre[name], dict(proposals[name])
        if (p.get('owner') != 'yeager' or not p.get('source_matches')
            or not p.get('previous_matches') or not p.get('local_previous_matches')
            or sha(row['original_short'],row['original_long']) != p['source_sha256']
            or candidate_sha(old[name]) != p['previous_candidate_sha256']
            or candidate_sha(row) != p['proposed_candidate_sha256']):
            raise ValueError('Pending evidence changed: ' + name)
        row['candidate_long'] = row['candidate_long'].replace(
            'headerfilerna för utveckling för biblioteket i', 'headerfiler för utveckling till biblioteket i')
        row['candidate_long'] = re.sub(r'(https://gitlab\.freedesktop\.org/[^\s]+)\.(?=\s|$)',
                                       r'\1',row['candidate_long'])
        if name == 'libfreexl-dev':
            row['candidate_short'] = 'Bibliotek för direktläsning av Microsoft Excel-kalkylblad – utvecklingsfiler'
            row['candidate_long'] = (' FreeXL är ett C-bibliotek för direktläsning av Microsoft Excel-kalkylblad\n'
              ' i filformatet BIFF8 (xls, Microsoft Excel XP/2003 och äldre). Filformatet\n'
              ' XML SS (xlsx, Microsoft Excel 2007 och senare) stöds inte.\n .\n'
              ' Detta paket innehåller headerfiler för utveckling.')
        if name == 'libxaw7-dev':
            row['candidate_long'] = row['candidate_long'].replace(
              'avprecerad','föråldrad').replace('ostödd','utan stöd').replace(
              'verktygskit','verktygslåda').replace('X11 Athena Widget bibliotek','X11 Athena Widget-bibliotek')
            row['candidate_short'] = 'X11 Athena Widget-bibliotek (headerfiler för utveckling)'
        if name == 'x11proto-dev':
            row['candidate_short'] = 'X11-tilläggsprotokoll och kompletterande headerfiler'
            row['candidate_long'] = (' Detta paket tillhandahåller headerfiler för utveckling som beskriver\n'
             ' överföringsformatet för X11:s kärn- och tilläggsprotokoll. Det tillhandahåller\n'
             ' också hjälpfiler som abstraherar operativsystemsspecifika funktioner.\n'
             ' .\n Mer information om X.Org finns på: <URL:https://www.X.org>\n'
             ' .\n Detta paket byggs från modulen xorgproto i X.org.')
        row['candidate_long'] = row['candidate_long'].replace(
            'headerfilerna för utveckling för biblioteket som finns i',
            'headerfiler för utveckling till biblioteket i').replace(
            'Icke-utvecklare har sannolikt liten användning för detta paket.',
            'Personer som inte utvecklar program har sannolikt liten nytta av paketet.')
        if name == 'libglib2.0-dev':
            row['candidate_long'] = row['candidate_long'].replace(
                'arkitekturens bootstrap kan det vara lämpligt att i stället bero på',
                'bootstrap-processen för arkitekturen kan det vara lämpligt att i stället ange libgio-2.0-dev som beroende')
            row['candidate_long'] = row['candidate_long'].replace(
                ' libgio-2.0-dev.\n .', ' .')
        if name == 'libxaw7-dev':
            row['candidate_long'] = row['candidate_long'].replace(
                'ett modernare verktygslåda', 'en modernare verktygslåda').replace(
                'är utan stöd och inte allmänt använd', 'saknar stöd och används i liten utsträckning')
        if name == 'libxdmcp-dev':
            row['candidate_long'] = row['candidate_long'].replace(
                'bildskärmshanterarprotokoll, som möjliggör fjärrinloggning till\n bildskärmshanterare.',
                'protokoll för skärmhanterare, som möjliggör fjärrinloggning via\n skärmhanterare.')
        row.update(previous_sha256=p['previous_candidate_sha256'],
                   review_stage='local_assistant_source_comparison',
                   review_note=NOTES[name],advisory_only=True)
        row['candidate_long'] = '\n'.join(
            '\n'.join(textwrap.wrap(line.strip(), width=78, initial_indent=' ',
                subsequent_indent=' ', break_long_words=False, break_on_hyphens=False))
            if len(line)>80 and not line.strip().startswith(('http:', 'https:', 'git:'))
            else line for line in row['candidate_long'].splitlines())
        for line in row['candidate_long'].splitlines():
            if len(line)>80 and not line.strip().startswith(('http:','https:','git:')):
                raise ValueError('Overlong line: '+name)
        rows.append(row)
        proofs.append(dict(package=name,source_sha256=row['source_sha256'],
            previous_candidate_sha256=row['previous_sha256'],candidate_sha256=candidate_sha(row),
            method='local_assistant_source_comparison',note=NOTES[name]))
    write_json(ROOT/'DDTP-header-pending-correction-001.json',rows)
    write_json(ROOT/'DDTP-header-pending-correction-evidence.json',proofs)
    print('Prepared',len(rows),'pending owner corrections')

if __name__ == '__main__':
    main()
