#!/usr/bin/env python3
"""Prepare local semantic corrections to the saved batch; never submit or approve."""
import json
from pathlib import Path
from ddtp_queue_correct_worker import sha

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / 'DDTP-archive-yeager-reviewed-1234.json'
OUTPUT = ROOT / 'DDTP-semantic-corrections-1234.json'
CORRECTIONS = {
    'libcourier-authlib0': (
        'Autentiseringsbibliotek för Courier (delat körtidsbibliotek)',
        ' Courier-autentiseringsbiblioteket tillhandahåller autentiseringstjänster för\n andra Courier-program.\n .\n Detta paket installerar de delade biblioteken som hanterar autentisering.',
        'Corrected “paketering” to “paket”; the source describes a package.'),
    'libghc-bifunctors-dev': (
        'Bifunktorer för Haskell 98',
        ' En binär funktor är en funktor med två argument. Detta paket tillhandahåller\n bifoldables och bitraversables.\n .\n Detta paket tillhandahåller ett bibliotek för programmeringsspråket Haskell.\n Se http://www.haskell.org/ för mer information om Haskell.',
        'Translated the title and Swedish technical term funktor; retained Haskell terminology.'),
    'yubikey-manager-qt': (
        'Grafiskt program för att konfigurera en YubiKey',
        ' YubiKeys är USB-enheter som fungerar som tangentbord och genererar\n engångslösenord eller statiska lösenord.\n .\n Detta är ett grafiskt program för att konfigurera en YubiKey via alla\n transportsätt och programmera olika typer av autentiseringsuppgifter.',
        'Corrected untranslated words and restored the meaning of one-time passwords.'),
}

def main():
    rows = json.loads(SOURCE.read_text())
    if {r['package'] for r in rows} != set(CORRECTIONS):
        raise ValueError('Unexpected source batch')
    result = []
    for r in rows:
        if sha(r['original_short'], r['original_long']) != r['source_sha256']:
            raise ValueError('Source hash mismatch')
        short, long, note = CORRECTIONS[r['package']]
        result.append(dict(r, candidate_short=short, candidate_long=long,
            previous_candidate_sha256=sha(r['candidate_short'], r['candidate_long']),
            language_checked=True, second_pass_checked=False, independent_account_review=False,
            local_comparison_passes=0, advisory_only=True, review_note=note,
            submitted=False, approved=False))
    with OUTPUT.open('x') as out:
        json.dump(result, out, ensure_ascii=False, indent=2)
        out.write('\n')

if __name__ == '__main__':
    main()
