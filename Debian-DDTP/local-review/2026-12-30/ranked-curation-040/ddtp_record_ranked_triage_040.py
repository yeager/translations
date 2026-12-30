#!/usr/bin/env python3
"""Record the inspected false positives for these exact ranked revisions."""
import fcntl
import json
import os
from pathlib import Path
from ddtp_advisory_triage import triage, valid_review_exception

ROOT = Path(__file__).resolve().parent
notes = {
 'texlive-lang-japanese': 'The numeral 5 is rendered as fem in the morisawa entry; pLaTeX and dvips remain explicit.',
 'libeclipse-jdt-core-compiler-batch-java': 'IDE is rendered as utvecklingsmiljön Eclipse Java. The expanded Swedish term preserves the meaning.',
 'python3-patiencediff': 'The source and target both retain the literal identifiers difflib, unified_diff and SequenceMatcher; the code flag spans surrounding prose.',
 'hyprland': 'Both 100% occurrences are rendered as helt/helt fristående. IME is expressed as inmatningsmetoder; the feature list is retained.',
 'skanpage': 'ADF is expressed as dokumentmatarskannrar, alongside flatbäddsskannrar.',
 'libreoffice-voikko': 'NOTE is rendered as Observera.',
 'python3-xlsxwriter': '100% compatible is rendered as fullt kompatibla, retaining the meaning.',
 'r-cran-bit64': 'WARNING is rendered as VARNING, with the integer64 restrictions retained.',
 'python3-annotated-doc': 'AST is expanded as abstrakt syntaxträd.',
 'lxqt-openssh-askpass': 'GUI is rendered as grafisk dialog in the short description.',
 'cppcheck': 'CLI is rendered as kommandorad in the short description.',
 'sse4.2-support': 'ISA is expressed as instruktionsuppsättningen and the package family name remains literal.',
 'ttf-mscorefonts-installer': 'NOTE is rendered as OBS.',
 'googletest': 'NOTE is rendered as OBS.',
 'nbd-client': 'ROM in CD-ROM is retained as the Swedish spelling cd-rom.',
 'zam-plugins-ladspa': 'DSP is expanded as digital signalbehandling and CPU as processorkraft.',
 'nginx-extras': 'Uppercase section labels are translated into Swedish. The module names in the lists remain unchanged.',
 'iprange': 'The numeric quantities 1 million and one second are written as en miljon and en sekund.',
 'libector1': 'The source count of three object types is written as tre; shapes and both gradient types are listed.',
}
notes.update({
 'hatari': 'CPU is rendered as processor and processorkraft in the Atari ST description.',
})
notes.update({
 'ddcui': 'GUI is rendered as grafiskt gränssnitt in the short description.',
 'shortwave': 'The source count 30,000 is rendered as 30 000 using Swedish digit grouping.',
 'gpsbabel': 'PDA-based mapping programs are rendered as kartprogram för handdatorer.',
 'network-manager-openvpn-gnome': 'GUI is rendered as grafisk GNOME-miljö in the short description.',
})
notes.update({
 'mbrola': 'TTS is expanded as text-till-tal-omvandling; the synthesizer limitation is retained.',
 'moc': 'The source refers to MOC, already identified as moc in the first paragraph. The title generation behavior is translated explicitly.',
})
gui_packages = ('libqt5multimediaquick5','qml6-module-qmltime','qml6-module-qttest','qt6-qmllint-plugins',
 'qt6-qmlls-plugins','libqt5multimediagsttools5','libqt5xmlpatterns5','qt6-svg-dev','libqt6quick3d6','libpyside6-py3-6.11','linguist-qt6',
 'qt6-documentation-tools','libqt6networkauth6','libqt5feedback5',
 'libqt6quick3druntimerender6','libqt6quick3dutils6','qdoc-qt6',
 'qml6-module-qtcharts','python3-pyside6.qtnetwork','python3-pyside6.qtsvg',
 'wx-common','qml6-module-qtquick3d','libqt5opengl5-dev','qt6-qmltooling-plugins',
 'libqt6quickvectorimage6','qml6-module-qtquick-vectorimage','qml6-module-qml')
for name in gui_packages:
    notes[name] = 'GUI is expressed as grafisk funktionalitet or grafiska komponenter in the Swedish description; the graphical meaning is preserved.'

def main():
    path = ROOT/'DDTP-triage-exceptions.json'
    with (ROOT/'.ddtp-triage-exceptions.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        entries = json.loads(path.read_text())
        added = []
        for batch in range(762, 763):
            for row in json.loads((ROOT/f'DDTP-archive-yeager-reviewed-{batch}.json').read_text()):
                report = triage(row)
                name = row['package']
                if not report['issues'] or valid_review_exception(row, row.get('triage_exception', {})):
                    continue
                if name not in notes:
                    continue
                entry = {k:report[k] for k in ('package','source_sha256','candidate_sha256','issues')}
                entry['note'] = notes[name]
                assert valid_review_exception(row, entry)
                entries = [e for e in entries if not (
                    e.get('package') == name and e.get('source_sha256') == entry['source_sha256']
                    and e.get('candidate_sha256') == entry['candidate_sha256'])] + [entry]
                added.append(name)
        tmp = path.with_suffix('.tmp')
        tmp.write_text(json.dumps(entries, ensure_ascii=False, indent=2)+'\n')
        os.replace(tmp, path)
        print('Recorded', len(added), 'revision-bound terminology decisions')

if __name__ == '__main__':
    main()
