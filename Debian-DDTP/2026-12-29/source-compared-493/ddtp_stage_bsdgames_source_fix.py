#!/usr/bin/env python3
"""Stage a game collection description while preserving executable names."""
import ddtp_stage_library_source_fixes as staging

staging.FIXES = {
    'bsdgames': (
        'Samling klassiska textspel för Unix',
        ['Detta är en samling av några av de textbaserade spel och nöjen som har uppskattats i årtionden på Unix-system.',
         'Den innehåller följande program: adventure, arithmetic, atc, backgammon, battlestar, bcd, boggle, caesar, canfield, countmail, cribbage, dab, go-fish, gomoku, hack, hangman, mille, monop, morse, number, phantasia, pig, pom, ppt, primes, quiz, rain, random, robots, sail, snake, tetris, trek, wargames, worm, worms, wtf, wump'],
        'Programnamnen har bevarats exakt och i samma ordning som i källan.'),
}

if __name__ == '__main__':
    staging.main()
