import hashlib
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch, Mock

import ddtp_submit_public_correction as submit
from ddtp_queue_correct_worker import candidate_sha

class GenericCorrectionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.addCleanup(self.temp.cleanup)
        for name in ('DDTP-public-correction-23470.json',
                     'DDTP-public-correction-23470-alla-granskningar.json',
                     'DDTP-advisory-next-public-observations-003.jsonl'):
            shutil.copyfile(submit.ROOT/name, self.root/name)
        self.batch = self.root/'DDTP-public-correction-23470.json'
        row, = json.loads(self.batch.read_text())
        self.comparison = self.root/'comparison.json'
        self.comparison.write_text(json.dumps(dict(input_sha256=hashlib.sha256(self.batch.read_bytes()).hexdigest(),
            rows=[dict(package=row['package'], source_sha256=row['source_sha256'],
                       candidate_sha256=candidate_sha(row), finding='semantically_equivalent')])))
        self.observations = self.root/'DDTP-advisory-next-public-observations-003.jsonl'
        self.receipt = self.root/'receipt.jsonl'

    def test_pending_never_writes(self):
        client = Mock()
        client.is_logged_in.return_value = True
        client._request.return_value = (200, 'Pending review Pending translation forreview/libcairomm-1.0-1v5?23470')
        with patch.object(submit, 'ROOT', self.root), \
             patch.object(submit.dc, 'DDTSSClient', return_value=client), \
             patch.object(submit, 'verify_current_signed_source'), \
             patch.object(submit, 'public_exact', return_value=23470), \
             patch.object(submit.time, 'sleep'), patch.object(submit, 'paced_write') as write:
            submit.submit_correction(self.batch, self.comparison, self.observations, self.receipt)
            write.assert_not_called()
            self.assertFalse(self.receipt.exists())

    def test_only_trailing_empty_placeholders_are_ignored(self):
        prior = dict(candidate_short='Kort', candidate_long=' Första.\n .\n Andra.')
        proposed = dict(candidate_short='Kort', candidate_long=' Första rättad.\n .\n Andra.')
        parsed = dict(short_trans='Kort', long_trans=' Första.\n .\n Andra.\n .\n <trans>\n .\n <trans>')
        self.assertTrue(submit.compatible_public_fetched(parsed, prior, proposed))
        parsed['long_trans'] += '\n .\n Extra text.'
        self.assertFalse(submit.compatible_public_fetched(parsed, prior, proposed))

    def test_exact_repeated_form_suffix_only(self):
        prior = dict(candidate_short='Kort', candidate_long=' Ett.\n .\n Två.\n .\n Tre.')
        proposed = dict(candidate_short='Kort', candidate_long=' Ett.\n .\n Ny två.\n .\n Tre.')
        parsed = dict(short_trans='Kort', long_trans=prior['candidate_long']+'\n .\n Två.\n .\n Tre.\n .\n <trans>')
        self.assertTrue(submit.compatible_public_fetched(parsed, prior, proposed))
        parsed['long_trans'] += '\n .\n Ändrad text.'
        self.assertFalse(submit.compatible_public_fetched(parsed, prior, proposed))

    def test_observed_php_suffix_variation_is_limited(self):
        prior = dict(candidate_short='Kort', candidate_long=
            ' Det är ett vanligt, allmänt använt skriptspråk.\n .\n Paketet är ett beroendepaket.')
        proposed = dict(candidate_short='Kort', candidate_long=' Ett skriptspråk för allmän användning.')
        parsed = dict(short_trans='Kort', long_trans=prior['candidate_long']+
            '\n .\n Det är ett vanligt och allmänt använt skriptspråk.\n .\n Paketet är ett beroendepaket.\n .\n <trans>')
        self.assertTrue(submit.compatible_public_fetched(parsed, prior, proposed))
        parsed['long_trans'] = parsed['long_trans'].replace('ett beroendepaket', 'ett annat paket')
        self.assertFalse(submit.compatible_public_fetched(parsed, prior, proposed))

    def test_resume_only_exact_fetch_only_receipt(self):
        row, = json.loads(self.batch.read_text())
        record = dict(package=row['package'], description_id=row['description_id'],
            source_sha256=row['source_sha256'], candidate_sha256=candidate_sha(row),
            status='force_fetch_started')
        self.receipt.write_text(json.dumps(record)+'\n')
        self.assertTrue(submit.resumable_fetch(self.receipt, row, True))
        with self.assertRaises(ValueError):
            submit.resumable_fetch(self.receipt, row, False)
        with self.receipt.open('a') as out:
            out.write(json.dumps(dict(record, status='submit_started'))+'\n')
        with self.assertRaises(ValueError):
            submit.resumable_fetch(self.receipt, row, True)

    def test_resume_rechecks_form_and_never_fetches_again(self):
        row, = json.loads(self.batch.read_text())
        from ddtp_queue_review_corrected import canon
        from ddtp_queue_correct_worker import candidate_sha
        obs = next(json.loads(l) for l in self.observations.read_text().splitlines()
                   if json.loads(l)['package'] == row['package'])
        prior_short, prior_long = obs['attempts'][0]['swedish']
        base = dict(package=row['package'], description_id=row['description_id'],
                    source_sha256=row['source_sha256'], candidate_sha256=candidate_sha(row))
        self.receipt.write_text(json.dumps(dict(base, status='force_fetch_started'))+'\n')
        client = Mock()
        client.is_logged_in.return_value = True
        form = ('<li><tt># Description-id: 23470</tt></li>'
                '<h5>Short description</h5>Untranslated: <tt>source</tt>'
                '<pre id="ddtss-english-long">source</pre>')
        client._request.side_effect = [(200, 'Pending review Pending translation'), (200, form)]
        client._parse_translate_page.return_value = dict(short_trans=prior_short,
            long_trans=prior_long+'\n .\n <trans>\n .\n <trans>')
        client.get_review_page.return_value = dict(owner='yeager', short_orig=row['original_short'],
            long_orig=row['original_long'], short_trans=row['candidate_short'], long_trans=row['candidate_long'])
        with patch.object(submit, 'ROOT', self.root), \
             patch.object(submit.dc, 'DDTSSClient', return_value=client), \
             patch.object(submit, 'verify_current_signed_source'), \
             patch.object(submit, 'public_exact', return_value=23470), \
             patch.object(submit, 'form_text_matches', return_value=True), \
             patch.object(submit.time, 'sleep'), patch.object(submit, 'paced_write', return_value=(200, 'ok')) as write:
            submit.submit_correction(self.batch, self.comparison, self.observations, self.receipt,
                                     resume_fetched=True)
            self.assertEqual(write.call_count, 1)
            self.assertIn('/translate/', write.call_args.args[1])
        self.assertEqual(json.loads(self.receipt.read_text().splitlines()[-1])['status'], 'saved_verified')

    def test_bison_observed_duplicate_requires_exact_revision(self):
        import json
        row, = json.loads((submit.ROOT/'DDTP-public-correction-87632.json').read_text())
        obs = next(json.loads(l) for l in (submit.ROOT/'DDTP-advisory-next-public-observations-009.jsonl').read_text().splitlines()
                   if json.loads(l)['package'] == 'bison')
        short, long = obs['attempts'][0]['swedish']
        duplicate = ('Bison är kompatibel uppströms med Yacc: all rätt skriven Yacc grammatik skall fungera med Bison utan någon ändring. '
                     'Alla som känner till Yacc bör kunna använda Bison med få problem. Dokumentationen av programmet finns i paketet bison-doc.')
        parsed = dict(short_trans=short, long_trans=long+'\n .\n '+duplicate)
        prior = dict(candidate_short=short, candidate_long=long)
        self.assertTrue(submit.compatible_public_fetched(parsed, prior, row))
        self.assertFalse(submit.compatible_public_fetched(parsed, prior, dict(row, description_id=1)))
        parsed['long_trans'] += ' Changed.'
        self.assertFalse(submit.compatible_public_fetched(parsed, prior, row))

    def test_kerberos_known_fetched_variant_requires_exact_source_and_text(self):
        row, = json.loads((submit.ROOT/'DDTP-public-correction-242537.json').read_text())
        text = ('Kerberos är ett system för att autentisera användare och tjänster i ett nätverk. '
                'Kerberos är en betrodd tredjepartstjänst. Det innebär att det finns en tredje part '
                '(Kerberos-servern) som alla enheter i nätverket (användare och tjänster, vanligen kallade principaler) litar på.\n .\n '
                'Detta är MIT:s referensimplementation av Kerberos V5.\n .\n '
                'Detta paket innehåller de symboliska länkar, huvudfiler och utvecklingsbibliotek som behövs för att kompilera och länka program som använder Kerberos-biblioteken.\n .\n <trans>')
        parsed = dict(short_trans='Kort', long_trans=text)
        prior = dict(candidate_short='Kort', candidate_long='Annan tidigare text')
        self.assertTrue(submit.compatible_public_fetched(parsed, prior, row))
        self.assertFalse(submit.compatible_public_fetched(parsed, prior, dict(row, description_id=1)))
        parsed['long_trans'] += ' ändrad'
        self.assertFalse(submit.compatible_public_fetched(parsed, prior, row))

    def test_uvicorn_exact_duplicate_placeholder(self):
        row, = json.loads((submit.ROOT/'DDTP-public-correction-265761.json').read_text())
        prior = dict(candidate_short='Kort', candidate_long='Första.\n .\n Sista.')
        parsed = dict(short_trans='Kort', long_trans='Första.\n .\n Sista.\n .\n <trans>\n .\n Sista.')
        self.assertTrue(submit.compatible_public_fetched(parsed, prior, row))
        self.assertFalse(submit.compatible_public_fetched(parsed, prior, dict(row, description_id=1)))
        parsed['long_trans'] += ' ändrad'
        self.assertFalse(submit.compatible_public_fetched(parsed, prior, row))

    def test_wrong_package_comparison_rejected(self):
        data = json.loads(self.comparison.read_text())
        data['rows'][0]['package'] = 'another-package'
        self.comparison.write_text(json.dumps(data))
        with patch.object(submit, 'ROOT', self.root), patch.object(submit.dc, 'DDTSSClient') as client:
            with self.assertRaises(ValueError):
                submit.submit_correction(self.batch, self.comparison, self.observations, self.receipt)
            client.assert_not_called()

if __name__ == '__main__':
    unittest.main()
