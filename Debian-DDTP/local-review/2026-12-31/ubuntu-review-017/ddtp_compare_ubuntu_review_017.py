#!/usr/bin/env python3
"""Compare the next signed-source-matched Swedish drafts."""
import json
import textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha

ROOT = Path(__file__).resolve().parent
NOTES = {
    'fonts-dkg-handwriting': 'Correct handwriting and font variant wording.',
    'fonts-monofur': 'Translate monospaced and preserve script coverage.',
    'gnome-hwp-support': 'Restore the two feature items.',
    'gnome-kiosk-script-session': 'Preserve shell script in the short description.',
    'python3-backoff': 'Use natural wording for retries and decorators.',
    'python3-django-guardian': 'Restore feature list boundaries.',
    'python3-lap': 'Clarify the public-domain implementation.',
    'python3-pydantic-settings': 'Clarify the official home of BaseSettings.',
    'python3-scrapy': 'Use established terms for web scraping and crawling.',
    'fonts-adf-irianis': 'Preserve the reference typeface name.',
    'fonts-mona': 'Clarify the font and ASCII art wording.',
    'fonts-opendin': 'Correct agreement and open-source terminology.',
    'fonts-ubuntu-title': 'Correct font agreement and describe language communities.',
    'gnome-metronome': 'Restore the separate feature items.',
}

def wrap(s):
    return textwrap.fill(s, 76, initial_indent=' ', subsequent_indent=' ',
                         break_long_words=False, break_on_hyphens=False)

def write(name, obj):
    (ROOT / name).write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')

def main():
    rows = json.loads((ROOT / 'DDTP-ubuntu-review-selection-017.json').read_text())
    proposals, equivalent = [], []
    for r in rows:
        n, s, l = r['package'], r['candidate_short'], r['candidate_long']
        if n not in NOTES:
            r.update(comparison='equivalent', comparison_note='Source meaning and names preserved.')
            equivalent.append(dict(r, language_checked=True, review_note=r['comparison_note']))
            continue
        if n == 'fonts-dkg-handwriting':
            l = l.replace('roligts', 'lekfullt').replace('roligt TrueType-teckensnitt', 'lekfullt TrueType-typsnitt')
            l = l.replace('kursivstil och fet kursivstil', 'kursiv stil och fet kursiv stil')
        elif n == 'fonts-monofur':
            s = 'Terminaltypsnitt med rundade former'
            l = wrap('Monofur är ett typsnitt med fast teckenbredd för terminaler och programmering. Det härstammar från familjen eurofurence och finns i rak och kursiv stil. Det täcker latinska tecken samt vanliga grekiska och kyrilliska tecken.')
        elif n == 'gnome-hwp-support':
            l = (wrap('Detta är en samling program för att integrera HWP/HWPX-dokument i GNOME-skrivbordet. Den innehåller:')+'\n .\n'
                 +'  - En miniatyrbildsskapare för HWP/HWPX-dokument.\n'
                 +'  - En egenskapssida i Nautilus för HWP/HWPX-dokument.')
        elif n == 'gnome-kiosk-script-session':
            s = 'Grundläggande kiosksession för att köra program från skalskript'
        elif n == 'python3-backoff':
            s = 'Funktionsdekoratorer för väntetid och nya försök'
            l = l.replace('så att den försöks igen','så att den körs på nytt').replace('dynamisk polling av resurser','dynamisk avfrågning av resurser')
        elif n == 'python3-django-guardian':
            s = 'Behörigheter per objekt i Django för Python 3'
            l = (wrap('För Python 3. Implementerar behörigheter per objekt som en auktoriseringsbakände med stöd sedan Django 1.2. Följande funktioner ingår:')+'\n'
                 +'  - Objektbehörigheter för Django\n  - Stöd för AnonymousUser\n'
                 +'  - API på hög nivå\n  - Grundligt testad\n'
                 +'  - Integration med Djangos administrationsgränssnitt\n  - Dekoratorer')
        elif n == 'python3-lap':
            l = l.replace('den Pascal-implementering i public domain som A. Volgenant tillhandahåller',
                          'den Pascal-implementation som A. Volgenant har gjort fritt tillgänglig')
        elif n == 'python3-pydantic-settings':
            s = 'Inställningshantering med Pydantic (Python 3)'
            l = l.replace('Inställningshantering med Pydantic, detta är den nya officiella hemvisten för\n Pydantics BaseSettings.',
                          'Pydantic Settings är det nya officiella projektet för Pydantics BaseSettings.')
        elif n == 'python3-scrapy':
            s = 'Python-ramverk för webbskrapning och webbcrawlning'
            l = wrap('Scrapy är ett snabbt ramverk på hög nivå för webbskrapning och webbcrawlning. Det används för att genomsöka webbplatser och extrahera strukturerade data från deras sidor. Det kan användas för många ändamål, från datautvinning till övervakning och automatiserad testning.')
        elif n == 'fonts-adf-irianis':
            l = l.replace('sub till Cloister oldstyle','ersättning för Cloister Oldstyle')
        elif n == 'fonts-mona':
            s = 'Japanskt TrueType-typsnitt för ASCII-konst på 2ch'
            l = l.replace('ASCII-konstformer','ASCII-bilder')
        elif n == 'fonts-opendin':
            s = 'Öppet DIN-typsnitt'
            l = l.replace('öppna typsnitt','öppna typsnittet').replace('öppen källkodsverktyg','verktyg med öppen källkod')
        elif n == 'fonts-ubuntu-title':
            l = l.replace('Det här typsnitt användes','Det här typsnittet användes').replace('förse LoCos (språkgemenskaper)','förse lokala språkgemenskaper (LoCos)')
        elif n == 'gnome-metronome':
            l = (wrap('Metronome är ett GNOME-program som hjälper dig att hålla takten när du övar på ditt instrument.')+'\n .\n Funktioner:\n'
                 +'  * Välj tempo genom att ändra antalet slag per minut eller genom\n'
                 +'    att knacka in tempot.\n  * Välj taktart.\n  * Spela metronomen.')
        if n not in {'gnome-hwp-support','python3-django-guardian','gnome-metronome'}:
            l = '\n .\n'.join(wrap(' '.join(p.split())) for p in l.split('\n .\n'))
        assert (s, l) != (r['candidate_short'], r['candidate_long']), n
        r.update(comparison='needs_correction', comparison_note=NOTES[n])
        proposals.append(dict(r, candidate_short=s, candidate_long=l,
            previous_sha256=r['candidate_sha256'], candidate_sha256=sha(s, l),
            language_checked=True, review_note=NOTES[n]))
    write('DDTP-ubuntu-comparisons-017.json', rows)
    write('DDTP-ubuntu-proposals-017.json', proposals)
    write('DDTP-ubuntu-equivalent-017.json', equivalent)
    print('Corrected', len(proposals), 'retained', len(equivalent))

if __name__ == '__main__':
    main()
