import unittest
from ddtp_surface_language import issues, technical_false_friends


class SurfaceLanguageTests(unittest.TestCase):
    def test_url_slugs_are_not_terminology(self):
        url='https://example.org/application-default-credentials'
        row=dict(original_long='Application Default Credentials: '+url,
                 candidate_long='Standardautentiseringsuppgifter för program: '+url)
        self.assertEqual([], technical_false_friends(row))
        row['candidate_long']='Program credentials: '+url
        self.assertTrue(technical_false_friends(row))

    def test_changed_url_remains_a_missing_identifier(self):
        from ddtp_advisory_triage import triage
        row=dict(package='example',original_short='Library',candidate_short='Bibliotek',
                 original_long=' See https://example.org/application-default-credentials',
                 candidate_long=' Se https://example.org/other')
        self.assertTrue(any(x['kind']=='url' for x in triage(row)['issues']))

    def test_recent_false_friends(self):
        examples = (
            ('reliable one-shot imports', 'import med en enda bild'),
            ('Unlike Wine', 'Till skillnad från Vin'),
            ('an atomic call', 'ett atomsamtal'),
            ('poll(2)', 'polly(2)'),
            ('gobject-introspection', 'introspektion av trolldjur'),
        )
        for source, target in examples:
            with self.subTest(source=source):
                self.assertTrue(issues(dict(original_long=source, candidate_long=target)))

    def test_verbatim_font_names_are_not_untranslated_prose(self):
        names = '  * Great Heights\n  * False Positive, Round\n  * Code Of Life'
        row = dict(package='fonts-aenigma', original_short='Font collection',
                   candidate_short='Typsnittssamling',
                   original_long='Fonts included in this package:\n .\n' + names,
                   candidate_long='Typsnitt som ingår i paketet:\n .\n' + names)
        self.assertEqual([], issues(row))
        row.update(package='another-package',
                   original_long='This library provides a simple interface for reading data.',
                   candidate_long='This library provides a simple interface for reading data.')
        self.assertTrue(issues(row))

    def test_dictionary_labels_and_parser_examples(self):
        self.assertEqual([], issues(dict(original_short='English_american dictionary',
            candidate_short='Amerikansk engelsk ordbok',
            original_long='A dictionary',candidate_long='En ordbok')))
        examples='* next saturday\n * 5 minutes from now'
        self.assertEqual([], issues(dict(original_short='Module to parse date/time expressions',
            candidate_short='Modul för tolkning av datum och tid',
            original_long=examples,candidate_long=examples)))

    def test_batch_538_source_conditioned_errors(self):
        examples = (
            ('OpenID identity system', 'OpenID-decentraliserat'),
            ('GTK+ image viewer', 'GTK+ bildvisning'),
            ('computer vision library', 'datorseende bibliotek'),
            ('C++ Standard Template Library', 'C++ Standard Mall Library'),
            ('support devices', 'supportenheter'),
            ('programming API', 'programmerings API'),
            ('MariaDB compatibility', 'MariaDB kompatibilitet'),
        )
        for source, target in examples:
            with self.subTest(source=source):
                self.assertTrue(issues(dict(original_long=source, candidate_long=target)))

    def test_preserves_module_identifiers(self):
        row = dict(original_long='Carp::Always and Archive::Extract',
                   candidate_long='Karp:: Alltid och Arkiv:Extract')
        self.assertTrue(any('Carp::Always' in x for x in issues(row)))
        self.assertTrue(any('Archive::Extract' in x for x in issues(row)))

    def test_valid_identifier(self):
        self.assertEqual([], issues(dict(original_long='Archive::Extract',
                                         candidate_long='Archive::Extract är en modul.')))

    def test_preserves_underscore_identifiers(self):
        self.assertIn('saknad kodidentifierare: Ecore_File',
                      issues(dict(original_long='Functions in Ecore_File',
                                  candidate_long='Funktioner i Ecore File')))
        self.assertEqual([], issues(dict(original_long='Functions in Ecore_File',
                                         candidate_long='Funktioner i Ecore_File')))

    def test_observed_errors(self):
        self.assertTrue(issues(dict(candidate_short='Perl modul',
                                    candidate_long='varning()ing och Caja- filhanteraren')))

    def test_source_conditioned_false_friends(self):
        examples = (
            ('models are fitted', 'modeller monteras'),
            ('dependence on marks', 'beroende av varumärken'),
            ('residual plots', 'restytor'),
            ('R wrapper', 'R-omslag'),
            ('Win32 threading model', 'Win32-gängmodellen'),
            ('automatic gain control', 'automatisk vinstkontroll'),
            ('progress bar', 'förloppstangenten'),
            ('univariate time series', 'unika tidsserier'),
            ('JavaScript DataTables', 'JavaScript Datatabeller'),
            ('ttkthemes supports themes', 'ttktemas stöder teman'),
            ('trust region', 'förtroende region'),
            ('feature engineering', 'funktionsteknik'),
            ('routing alerts', 'routing dem'),
        )
        for source, target in examples:
            with self.subTest(source=source):
                self.assertTrue(issues(dict(original_long=source, candidate_long=target)))
        self.assertEqual([], issues(dict(original_long='unique identifiers',
                                         candidate_long='unika identifierare')))

    def test_non_developers_are_not_developers(self):
        row=dict(original_long='Non-developers likely have little use for this package.',
                 candidate_long='Utvecklare har\n sannolikt liten nytta av paketet.')
        self.assertIn('icke-utvecklare har översatts som utvecklare', issues(row))
        row['candidate_long']='Den som inte utvecklar program har liten nytta av paketet.'
        self.assertNotIn('icke-utvecklare har översatts som utvecklare', issues(row))

    def test_literal_perl_example(self):
        row=dict(original_long='For example:\n .\n  $q = Foo->new;\n  print "price";',
                 candidate_long='Exempel:\n .\n   $q = Foo->new;\n   print "price";')
        self.assertNotIn('oförändrad engelsk text i stycke 2', issues(row))

    def test_package_specific_source_typo(self):
        row=dict(package='ruby-bcrypt-pbkdf',original_short="Ruby library for OpenBSD's bcrypt_pdkfd",
                 candidate_short='Ruby-bibliotek för OpenBSD:s bcrypt_pbkdf')
        self.assertNotIn('saknad kodidentifierare: bcrypt_pdkfd', issues(row))
        row['package']='another-package'
        self.assertIn('saknad kodidentifierare: bcrypt_pdkfd', issues(row))

    def test_localized_language_package_label(self):
        row=dict(original_short='office suite -- English_british language package',
                 candidate_short='kontorspaket – språkpaket för brittisk engelska')
        self.assertEqual([], issues(row))

    def test_preserves_labeled_code_examples(self):
        row = dict(original_long='Example:\n .\n  with timeout(1.5):\n      yield from inner()',
                   candidate_long='Exempel:\n .\n  with timeout(1.5):\n      yield from inner()')
        self.assertNotIn('oförändrad engelsk text i stycke 2', issues(row))

    def test_suspended_compounds(self):
        for text in ('XML- och DTD-filer', 'NSS- eller PAM-uppslagningar',
                     'Caja- och MATE-program'):
            with self.subTest(text=text):
                self.assertNotIn('mellanslag efter bindestreck', issues(dict(candidate_long=text)))
        self.assertIn('mellanslag efter bindestreck',
                      issues(dict(candidate_long='MATE- skrivbordet')))

    def test_recent_source_mismatches(self):
        examples = (
            ('one-time or static passwords', 'en gång eller statiska lösenord'),
            ('This package installs libraries', 'Denna paketering installerar bibliotek'),
            ('program credentials', 'programmera credentials'),
            ('USB tokens', 'USB tokens'),
            ('including Qt-things', 'inklusive Qt-saker'),
            ('GNU ddrescue', 'gnuddrescue'),
            ('stateful firewall', 'statliga brandväggen'),
            ('good at concurrency', 'bra på att konvergera'),
            ('somewhat like pickle', 'något som gurka'),
            ('header files', 'sidhuvudfiler'),
            ('Successor of newsbeuter', 'Efterträdare till nyhetsbeuter'),
            ('hash table in memory', 'haschbordet'),
            ('development headers', 'utvecklingshuvudfilerna'),
            ('plots in R', 'färger i dina tomter'),
            ('fitting functions', 'monteringsfunktioner'),
            ('maximum likelihood estimates', 'maximala sannolikhetsberäkningar'),
            ('novelty detection', 'nybörjardetektering'),
            ('R-squared values', 'R-skarvat värden'),
            ('Snapcast client', 'Snapcast-klientName'),
            ('Cyrus mail system', 'Cyrus postsystem'),
            ("Tom's Obvious Markup Language", "Tom's Uppenbara Markup Language"),
        )
        for source, target in examples:
            with self.subTest(source=source):
                self.assertTrue(issues(dict(original_long=source, candidate_long=target)))


if __name__ == '__main__':
    unittest.main()
