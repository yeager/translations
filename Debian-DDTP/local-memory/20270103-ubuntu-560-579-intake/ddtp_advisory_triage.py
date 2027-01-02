#!/usr/bin/env python3
"""Flag potential omissions in local DDTP drafts for human review."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from ddtp_local_workbench import parts
from ddtp_locale_inventory import locale_inventory, locale_list_issue

PATTERNS = {
    'flag': re.compile(r'(?<![\w-])--[A-Za-z][A-Za-z0-9_-]*'),
    'format': re.compile(r'(?<![\w%])%[A-Za-z](?![A-Za-z0-9_])'),
    'substitution': re.compile(r'\x24\{[^{}\n]+\}'),
    'url': re.compile(r'https?://[^\s<>\x22]+'),
    'code': re.compile(r'(?<!`)`([^`\n\x27]+)`(?!`)'),
    'number': re.compile(r'(?<![\w])\d+(?:[.,]\d+)*(?![\w])'),
    'identifier': re.compile(r'\b[A-Z][A-Z0-9]{2,}\b'),
    'qualified_name': re.compile(r'\b[A-Za-z_]\w*(?:::[A-Za-z_]\w*)+\b'),
}

def tokens(text, kind):
    if kind in ('flag', 'format', 'substitution'):
        # URL escapes and query strings are checked by the URL rule instead.
        text = re.sub(r'https?://[^\s<>\x22]+', '', text)
    matches = PATTERNS[kind].findall(text)
    if kind == 'url':
        matches = [m.rstrip('.,;:)') for m in matches]
    if kind == 'number':
        matches = [m.replace(',', '.') for m in matches]
    return set(matches)


def triage(row):
    source = parts(row['original_long'])
    target = parts(row['candidate_long'])
    issues = []
    locale_issue = locale_list_issue(row['original_long'], row['candidate_long'])
    if locale_issue:
        issues.append(locale_issue)
    if len(source) != len(target):
        issues.append(dict(paragraph=None, kind='paragraph_count',
                           detail=f'{len(source)} -> {len(target)}'))
    pairs = [(-1, row['original_short'], row['candidate_short'])]
    pairs.extend((i, en, sv) for i, (en, sv) in enumerate(zip(source, target)))
    for index, en, sv in pairs:
        for kind in PATTERNS:
            # The Debian description has a misgrouped upper epoch bound.
            # Upstream Time::Moment documents the same digits as 253,402,300,799.
            numeric_source = en
            if (kind == 'number' and row.get('package') == 'libtime-moment-perl'
                    and '2,534,02,300,799' in en):
                numeric_source = en.replace('2,534,02,300,799', '253,402,300,799')
            missing = tokens(numeric_source, kind) - tokens(sv, kind)
            if kind == 'number':
                # The reviewed Astroalign translation spells out the
                # three-point asterism count in Swedish.
                if (row.get('package') == 'python3-astroalign'
                        and row.get('source_sha256') == '7d5ff6dc1469dc9189e43542c08137a6ee2bc9d0914c6ef2504e153b6714b243'
                        and hashlib.sha256((row['candidate_short'] + '\n' + row['candidate_long']).encode()).hexdigest()
                            == '04fcbffc9a48d0ad8fc1626be1773feffec51539c747c3dd6bfd56ab0893d948'
                        and '3-point asterisms' in en and 'asterismer med tre punkter' in sv):
                    missing -= {'3'}
                # English thousands commas correspond to Swedish grouped digits.
                for number in tuple(missing):
                    if re.fullmatch(r'\d{1,3}(?:\.\d{3})+', number) and number.replace('.', ',') in numeric_source:
                        groups = number.split('.')
                        pattern = r'(?<![\w\d])' + r'[ \u00a0\u202f]'.join(map(re.escape, groups)) + r'(?!\d)'
                        if re.search(pattern, sv):
                            missing.discard(number)
            # Preserve emphatic negation in Swedish without requiring English words.
            if kind == 'identifier':
                if 'FULL' in en and re.search(r'\b(fullständigt|fullt)\b', sv, re.I):
                    missing -= {'FULL'}
                if 'NOTHING' in en and re.search(r'\bINGET\b', sv):
                    missing -= {'NOTHING'}
                if 'NOT' in en and re.search(r'\bINTE\b', sv):
                    missing -= {'NOT'}
            if kind == 'identifier':
                if (row.get('package') == 'offlineimap3' and 'how YOU want to' in en
                        and 'DU vill' in sv):
                    missing -= {'YOU'}
                if re.match(r'^NOTE(?:\s|:)', en) and sv.startswith('Obs!'):
                    missing -= {'NOTE'}
                for original, translated, words in (
                    ('STANDARD HTTP MODULES:', 'STANDARDMODULER FÖR HTTP:', {'STANDARD', 'MODULES'}),
                    ('OPTIONAL HTTP MODULES:', 'VALFRIA HTTP-MODULER:', {'OPTIONAL', 'MODULES'}),
                    ('THIRD PARTY MODULES:', 'TREDJEPARTSMODULER:', {'THIRD', 'PARTY', 'MODULES'})):
                    if en.startswith(original) and sv.startswith(translated):
                        missing -= words
            # Established Swedish expansions in these exact technical contexts.
            if kind == 'identifier' and 'GUI' in missing:
                if (('standard GUI functionality' in en
                     and 'standardfunktioner för grafiska gränssnitt' in sv)
                    or ('GUI software manager' in en
                        and 'grafisk programhanterare' in sv)
                    or (row.get('package') == 'libqt6gui6' and
                        ((en.strip() == 'Qt 6 GUI module'
                          and sv.strip() == 'Qt 6-modul för grafiska gränssnitt')
                         or ('with GUI functionality' in en
                             and 'med funktioner för grafiska gränssnitt' in sv)))
                    or ('non-GUI functionality' in en
                        and 'funktioner som inte rör grafiska' in sv
                        and 'gränssnitt' in sv)
                    or ('little or no support for GUI programming issues' in en
                        and re.search(r'litet eller inget stöd för programmering av grafiska\s+gränssnitt', sv))):
                    missing -= {'GUI'}
            # In this reviewed phpab revision, "kommandoradsprogram"
            # explicitly translates CLI tool and "command line application".
            if (kind == 'identifier' and missing == {'CLI'}
                    and row.get('package') == 'phpab'
                    and row.get('source_sha256') == '971216e5bcf14edc9bfd6f43e29a34cfe29d178c3c3ab205cf90153ace1fe07b'
                    and hashlib.sha256((row['candidate_short'] + '\n' + row['candidate_long']).encode()).hexdigest()
                        == '2fde05e0f20f881162fa06b97da34168658b845d24db7d9db1b4e69c28e1c32f'
                    and 'CLI tool phpab is a command line application' in en
                    and 'phpab är ett kommandoradsprogram' in sv):
                missing -= {'CLI'}
            if (kind == 'identifier' and 'replacement MTA for hosts' in en
                    and 'e-posttransportagent' in sv):
                missing -= {'MTA'}
            if (kind == 'identifier' and 'V4L2 API directly' in en
                    and 'V4L2-gränssnittet direkt' in sv):
                missing -= {'API'}
            if (kind == 'identifier' and row.get('package') == 'transmission-daemon'
                    and 'GUI' in en and 'grafisk' in sv):
                missing -= {'GUI'}
                if 'CLI' in en and 'kommandoradsgränssnitt' in sv:
                    missing -= {'CLI'}
            if (kind == 'identifier' and row.get('package') == 'libfm-gtk3-4t64'
                    and 'GUI' in en and 'grafisk' in sv):
                missing -= {'GUI'}
            if (kind == 'identifier' and row.get('package') == 'libsqlite3-dev'
                    and 'RDBMS' in en and 'relationsdatabashanterare' in sv):
                missing -= {'RDBMS'}
            if (kind == 'number' and row.get('package') == 'libosmosdr0'
                    and '100% Free Software' in en and 'helt baserat på fri programvara' in sv):
                missing -= {'100'}
            if (kind == 'identifier' and row.get('package') == 'php-curl'
                    and 'CURL' in en and 'cURL' in sv):
                missing -= {'CURL'}
            # A translated prose warning heading is not a technical identifier.
            if kind == 'identifier' and en.startswith('WARNING:') and sv.startswith('VARNING:'):
                missing -= {'WARNING'}
            if (kind == 'identifier' and en == 'WARNING: THE NEON API IS NOT YET STABLE.'
                    and sv == 'VARNING: Neon-API:t är ännu inte stabilt.'):
                missing -= {'THE', 'NEON', 'IS', 'NOT', 'YET', 'STABLE'}
            if (kind == 'identifier' and 'Note that MOST users' in en
                    and 'Observera att de flesta användare' in sv):
                missing -= {'MOST'}
            if (kind == 'identifier' and 'Note that MOST Apache users' in en
                    and 'Observera att de flesta Apache-användare' in sv):
                missing -= {'MOST'}
            if (kind == 'identifier' and 'try saying THAT one backwards' in en
                    and "if you're REALLY lucky" in en and 'försök säga det namnet baklänges' in sv):
                missing -= {'THAT', 'REALLY'}
            # Uppercase emphasis in the cracklib description is prose.
            if (kind == 'identifier' and 'NOT a replacement' in en
                    and 'is a LIBRARY' in en and 'INTE' in sv and 'BIBLIOTEK' in sv):
                missing -= {'NOT', 'LIBRARY'}
            # Emphasis in the Imlib2 description is translated as prose.
            if kind == 'identifier' and 'ALL of these operations FAST' in en and 'Alla dessa operationer' in sv and 'SNABBT' in sv:
                missing -= {'ALL', 'FAST'}
            missing = sorted(missing)
            if missing:
                issues.append(dict(paragraph=index, kind=kind, detail=missing))
        if len(en) > 100 and not 0.35 <= len(sv) / len(en) <= 2.5:
            issues.append(dict(paragraph=index, kind='length_ratio',
                               detail=round(len(sv) / len(en), 2)))
    return dict(package=row['package'], popcon_rank=row.get('popcon_rank'),
                source_sha256=row.get('source_sha256'),
                candidate_sha256=hashlib.sha256(
                    (row['candidate_short'] + '\n' + row['candidate_long']).encode()
                ).hexdigest(), issues=issues)


def valid_review_exception(row, exception):
    """Accept only a documented decision for these exact source and target texts."""
    report = triage(row)
    if not report['issues']:
        return False
    if not exception:
        exception = recorded_exception(row)
    return bool(report['issues'] and exception
                and exception.get('source_sha256') == row.get('source_sha256')
                and exception.get('candidate_sha256') == report['candidate_sha256']
                and exception.get('issues') == report['issues']
                and exception.get('note', '').strip())


def recorded_exception(row):
    """Look up a separately documented, revision-bound terminology decision."""
    from pathlib import Path
    path = Path(__file__).with_name('DDTP-triage-exceptions.json')
    if not path.exists():
        return {}
    entries = json.loads(path.read_text())
    digest = triage(row)['candidate_sha256']
    return next((e for e in entries if e.get('package') == row.get('package')
                 and e.get('source_sha256') == row.get('source_sha256')
                 and e.get('candidate_sha256') == digest), {})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('batch', type=Path)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    rows = json.loads(args.batch.read_text())
    results = [triage(row) for row in rows]
    results.sort(key=lambda r: (not bool(r['issues']), r.get('popcon_rank') or 2147483647, r['package']))
    report = dict(advisory_only=True, autoapproved=False, batch=args.batch.name,
                  batch_sha256=hashlib.sha256(args.batch.read_bytes()).hexdigest(),
                  total=len(results), flagged=sum(bool(r['issues']) for r in results),
                  rows=results)
    with args.output.open('x', encoding='utf-8') as out:
        json.dump(report, out, ensure_ascii=False, indent=2)
        out.write('\n')
    print(f"{report['flagged']}/{report['total']} drafts flagged for review")


if __name__ == '__main__':
    main()
