import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import ddtp_intake_followup_equivalent as intake


def review_named(name):
    return next(p for p in intake.REVIEWS if p.name == name)


def legacy_reviews():
    cutoff = review_named('malin-independent-ubuntu-reuse-003-corrected-480-499-v2.json')
    return intake.REVIEWS[:intake.REVIEWS.index(cutoff)]


class FollowupIntakeTests(unittest.TestCase):
    def test_discovered_followup_requires_exact_predecessor_review(self):
        proof = intake.ROOT / 'malin-independent-ubuntu-reuse-003-extension-560-579-followup-v1.json'
        self.assertIn(proof, list(intake.discover_extensions()))
        self.assertEqual(len(list(intake.verified_rows(proof))), 2)
        prior = intake.ROOT / 'malin-independent-ubuntu-reuse-003-extension-560-579-corrected-v2.json'
        real_digest = intake.digest
        with patch.object(intake, 'digest', side_effect=lambda p: '0' * 64 if p == prior else real_digest(p)):
            with self.assertRaisesRegex(ValueError, 'Invalid extension predecessor review'):
                list(intake.verified_rows(proof))

    def test_discovery_requires_complete_canonical_extension(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            proof = root / 'malin-independent-ubuntu-reuse-003-extension-980-999-corrected-v2.json'
            proof.write_text('{}')
            self.assertEqual(list(intake.discover_extensions(root)), [])
            stem = 'DDTP-ubuntu-reuse-local-audit-003-extension-980-999-corrected-v2'
            for suffix in ('.json', '-manifest.json', '-author.json', '-alla-granskningar.json'):
                (root / (stem + suffix)).write_text('{}')
            (root / 'malin-independent-ubuntu-reuse-003-extension-980-999-followup-v2.json').write_text('{}')
            self.assertEqual(list(intake.discover_extensions(root)), [proof])

    def test_560_extension_only_equivalent_revisions(self):
        proof = review_named('malin-independent-ubuntu-reuse-003-extension-560-579-corrected-v2.json')
        rows = list(intake.verified_rows(proof))
        self.assertLessEqual(len(rows), 20)
        self.assertNotIn('python3-beaker', {r['package'] for r, *_ in rows})

    def test_exact_review_filters_incorrect_and_held(self):
        rows = [r['package'] for path in legacy_reviews() for r, *_ in intake.verified_rows(path)]
        self.assertEqual(set(rows), {
            'python3-galaxy-tool-util', 'python3-iow', 'python3-versioneer',
            'tlf', 'tuxguitar-fluidsynth', 'librust-clap-derive-dev',
            'libocct-foundation-dev', 'python3-pypeg2', 'python3-geneimpacts',
            'r-cran-ddrtree', 'r-cran-oaqc', 'r-cran-rcppgsl',
            'r-bioc-wrench', 'r-cran-distr', 'r-cran-seuratobject',
            'r-cran-tokenizers', 'rdmacm-utils', 'rotix', 'rsyncrypto',
            'ruby-bio', 'ruby-gssapi', 'ruby-jekyll-feed', 'ruby-numerizer',
            'ruby-pathname2', 'ruby-prism', 'ruby-redis', 'ruby-threach',
            'scala-asm', 'skksearch', 'sludge-engine', 'snixembed', 'socket',
            'sqitch', 'srcpd', 'srg', 'ssh', 'ruby-systemu',
            'ruby-turbolinks-source', 'stopmotion', 'surankco',
            'surpyvor', 'ticker', 'ttylog', 'timidity-el',
            'trac-wysiwyg', 'tpp', 'vimb', 'vttest', 'uhd-soapysdr',
            'vdr-plugin-svdrposd', 'uncalled', 'umtp-responder', 'vectoroids',
            'wmsun', 'xrootd-plugins', 'xrootd-server-plugins', 'yorick-cubeview',
            'yorick-ynfft', 'xschem', 'xwiimote', 'xrootd-server',
            'xserver-xorg-input-libinput-dev', 'yabasic', 'ytnef-tools',
            'zita-resampler', 'zsh-static', 'alpine-pico', 'aravis-tools',
            'auto-install-el', 'autorenamer', 'awf-gtk4', 'bcron', 'abx', 'amoebax', 'amoebax-data', 'balsa-data',
            'binutils-x86-64-linux-gnux32', 'camv-rnd-import', 'cavepacker-data', 'chewmail',
            'claws-mail-keyword-warner', 'coinor-libcoinmp0', 'devtodo', 'dfcgen-gtk',
            'cargo-c', 'claws-mail-clamd-plugin', 'connectagram-data', 'deb-gview',
            'diction', 'dictionaryreader.app', 'dieharder', 'dist', 'dns-flood-detector',
            'dnsvi', 'dovecot-submissiond', 'edict-el', 'elpa-dape', 'elpa-dimmer',
            'elpa-exec-path-from-shell', 'elpa-ggtags', 'elpa-ace-link', 'elpa-corfu-terminal',
            'elpa-helm-org', 'elpa-lsp-haskell', 'elpa-lsp-java', 'elpa-mailscripts',
            'elpa-relint', 'elpa-verbiste', 'elpa-xcite', 'elpa-zzz-to-char',
            'erlang-p1-sqlite3', 'explosive-c4', 'fcoe-utils', 'fence-agents-virsh',
            'fizsh', 'fonts-chomsky', 'forkstat', 'freedroid', 'freedroid-data',
            'funnyboat', 'geany-plugin-xmlsnippets', 'gir1.2-libxfce4panel-2.0',
            'git-dpm', 'gltron', 'golang-github-kr-pretty-dev', 'gprofng-gui',
            'gramofile', 'gtetrinet', 'hashalot', 'haskell-devscripts-minimal',
            'hebcal', 'iamerican-small', 'hnb', 'iannix', 'ibus-cangjie',
            'icewm-lite', 'id3ren', 'ifmail', 'iswedish', 'jftp', 'joe-jupp',
            'joystickwake', 'kafs-client', 'kcheckers', 'kdevelop-pg-qt',
            'kernelshark', 'kirigami-addons-dev', 'kodi-pvr-mythtv',
            'kodi-pvr-vdr-vnsi', 'keymapper', 'kwalify', 'labwc-tweaks',
            'libactivemq-protobuf-java', 'libai-decisiontree-perl',
            'libapache-session-wrapper-perl', 'libaudio-wav-perl',
            'libbio-coordinate-perl', 'libcglm0', 'libchipcard6t64',
            'libclass-autouse-perl', 'libclass-dbi-pg-perl', 'libcmark-gfm-dev',
            'libcpan-uploader-perl', 'libdancer-perl', 'libdbix-class-candy-perl',
            'libdigest-whirlpool-perl', 'libdlib20.0', 'libefivar-dev',
            'libemail-mime-createhtml-perl', 'libexttextcat-dev',
            'libfile-configdir-perl', 'libfile-find-object-perl',
            'libfile-find-rule-perl-perl', 'libfizmo-common', 'libgen-ocaml-dev',
            'libgeo-googleearth-pluggable-perl', 'libgeronimo-j2ee-connector-1.5-spec-java',
            'libgeronimo-jacc-1.1-spec-java', 'libgoby-io-java', 'libgps-point-perl',
            'libhash-flatten-perl', 'libhdfeos0t64', 'libhawtbuf-java',
            'libhe5-hdfeos0t64', 'libhomfly0', 'libhowardhinnant-date-dev',
            'libhsqldb1.8.0-java', 'libhttp-async-perl', 'libibdm1',
            'libindilx200-1', 'libio-socket-multicast-perl', 'libirstlm1t64',
            'libkafs-client0', 'liblatex-table-perl', 'liblog4net1.2-cil',
            'libm4ri-dev', 'libmarkdown2-dev', 'libmath-matrixreal-perl',
            'libmodule-build-tiny-perl', 'libmodule-install-authortests-perl',
            'libmodule-manifest-skip-perl', 'libmodule-starter-perl',
            'libmodule-versions-report-perl', 'libmoosex-arrayref-perl',
            'libmoosex-attribute-chained-perl', 'libmoosex-classattribute-perl',
            'libmosquittopp-dev', 'libmozjs-140-dev', 'libnet-https-any-perl',
            'libmethod-autoload-perl', 'libmoosex-followpbp-perl', 'libnet-abuse-utils-perl',
            'libnginx-mod-http-srcache-filter', 'libopensmtpd0t64', 'libparse-fixedlength-perl',
            'libpgobject-perl', 'libpj-java', 'libplack-test-externalserver-perl',
            'libprintsys', 'libproc2-dev', 'libprogress-any-perl', 'libreactivedata-ocaml-dev',
            'libredis-fast-perl', 'librrdtool-oo-perl', 'librust-aho-corasick-dev',
            'librust-critical-section-dev', 'librust-errno-dev', 'librust-jobserver-dev',
            'librust-js-sys-dev', 'librust-linux-raw-sys-dev', 'librust-malloc-size-of-dev',
            'librust-parking-lot-core-dev', 'librust-regex-syntax-dev', 'librust-wasm-bindgen-dev',
            'libscotcherr-dev', 'libsedlex-ocaml-dev', 'libsmart-comments-perl',
            'libsparsehash-dev', 'libspreadsheet-parseexcel-simple-perl', 'libstatistics-lite-perl',
            'libstring-interpolate-perl', 'libsubtitles-perl', 'libsysadm-install-perl',
            'libt3key1', 'libt3widget2t64', 'libtext-typography-perl', 'libtllist-dev', 'libtls-dev',
            'libx52pro0', 'libxfce4panel-2.0-dev', 'libyanfs-java', 'lifeograph',
            'liquidprompt', 'localslackirc', 'lockout', 'lpc21isp', 'lyskom-elisp-client',
            'magics++', 'mailman3-doc', 'mapivi', 'mariadb-plugin-gssapi-server',
            'mariadb-test-data', 'meterec'})
        self.assertEqual(len(rows), 263)

    def test_latest_review_keeps_risk_gate(self):
        rows = [r['package'] for r, *_ in intake.verified_rows(review_named('malin-independent-ubuntu-reuse-003-corrected-480-499-v2.json'))]
        self.assertLessEqual(len(rows), 19)
        self.assertNotIn('nield', rows)

    def test_extension_excludes_uncertain_and_scope_held_rows(self):
        rows = {r['package'] for r, *_ in intake.verified_rows(review_named('malin-independent-ubuntu-reuse-003-extension-500-519-corrected-v1.json'))}
        self.assertEqual(len(rows), 17)
        self.assertTrue(rows.isdisjoint({'normcap', 'ocamlformat', 'osmo-mgw'}))

    def test_extension_followup_links_rejected_predecessors(self):
        rows = {r['package'] for r, *_ in intake.verified_rows(review_named('malin-independent-ubuntu-reuse-003-extension-500-519-followup-v2.json'))}
        self.assertEqual(rows, {'ocamlformat', 'osmo-mgw'})

    def test_next_extension_excludes_unverified_drafts(self):
        rows = {r['package'] for r, *_ in intake.verified_rows(review_named('malin-independent-ubuntu-reuse-003-extension-520-539-corrected-v2.json'))}
        self.assertLessEqual(len(rows), 15)
        self.assertTrue(rows.isdisjoint({'phpab', 'pike8.0-core', 'planarity',
                                        'pyqt5.qsci-dev', 'pipsi'}))

    def test_540_extension_excludes_unverified_drafts(self):
        rows = {r['package'] for r, *_ in intake.verified_rows(review_named('malin-independent-ubuntu-reuse-003-extension-540-559-corrected-v2.json'))}
        self.assertLessEqual(len(rows), 17)
        self.assertTrue(rows.isdisjoint({'astroalign', 'flake8-builtins', 'python3-django-sass-processor'}))

    def test_equivalent_followup_links_original_review(self):
        rows = {r['package'] for r, *_ in intake.verified_rows(review_named('malin-independent-ubuntu-reuse-003-extension-520-539-equivalent-followup-v1.json'))}
        self.assertEqual(rows, {'php-dragonmantank-cron-expression', 'pong2'})

    def test_next_extension_followup_links_all_five(self):
        rows = {r['package'] for r, *_ in intake.verified_rows(review_named('malin-independent-ubuntu-reuse-003-extension-520-539-followup-v4.json'))}
        self.assertEqual(rows, {'phpab', 'pike8.0-core', 'planarity', 'pyqt5.qsci-dev', 'pipsi'})

    def test_corrected_report_excludes_prior_incorrect_rows(self):
        path = intake.REVIEWS[5]
        rows = [r['package'] for r, *_ in intake.verified_rows(path)]
        self.assertEqual(set(rows), {'r-bioc-wrench', 'r-cran-distr',
                                     'r-cran-seuratobject', 'r-cran-tokenizers'})

    def test_stale_predecessor_chain_rejected(self):
        prior = json.loads(intake.REVIEWS[5].read_text())
        prior['rows'][1]['candidate_sha256'] = '0' * 64
        real = Path.read_text
        with patch.object(intake.Path, 'read_text', autospec=True) as read:
            def contents(path, *args, **kwargs):
                if path == intake.REVIEWS[5]:
                    return json.dumps(prior)
                return real(path, *args, **kwargs)
            read.side_effect = contents
            with self.assertRaisesRegex(ValueError, 'Stale predecessor row'):
                list(intake.verified_rows(intake.REVIEWS[4]))

    def test_tpp_requires_prior_incorrect_revision(self):
        new_path = next(p for p in intake.REVIEWS if p.name.endswith('tpp-followup-v2.json'))
        prior_path = intake.ROOT / 'malin-independent-ubuntu-reuse-local-audit-003-corrected-160-179-v3-followup.json'
        prior = json.loads(prior_path.read_text())
        next(row for row in prior['rows'] if row['package'] == 'tpp')['verdict'] = 'equivalent'
        real = Path.read_text
        with patch.object(intake.Path, 'read_text', autospec=True) as read:
            def contents(path, *args, **kwargs):
                return json.dumps(prior) if path == prior_path else real(path, *args, **kwargs)
            read.side_effect = contents
            with self.assertRaisesRegex(ValueError, 'Unverified predecessor chain'):
                list(intake.verified_rows(new_path))

    def test_stale_review_hash_rejected(self):
        report = json.loads(intake.REVIEWS[0].read_text())
        report['batch_sha256'] = '0' * 64
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'stale.json'
            path.write_text(json.dumps(report))
            with self.assertRaisesRegex(ValueError, 'Stale or incomplete'):
                list(intake.verified_rows(path))

    def test_existing_reviewed_revision_with_competitor_is_blocked(self):
        import sqlite3
        row, report, path, batch, qa = next(
            item for item in intake.verified_rows(intake.REVIEWS[4])
            if item[0]['package'] == 'r-cran-rcppgsl')
        db = sqlite3.connect(':memory:')
        db.execute('CREATE TABLE jobs(package TEXT,source TEXT,candidate TEXT,status TEXT)')
        db.executemany('INSERT INTO jobs VALUES(?,?,?,?)', [
            (row['package'], row['source_sha256'], intake.candidate_sha(row), 'qa_pending'),
            (row['package'], row['source_sha256'], 'other', 'qa_pending')])
        signed = {(row['package'], row['description_md5'],
                   row['original_short'], row['original_long'])}
        with patch.object(intake, 'signed_keys', return_value=signed), \
             patch.object(intake, 'descriptions', return_value=[]), \
             patch.object(intake, 'verified_rows', return_value=[(row, report, path, batch, qa)]):
            actions = intake.plan(db, reviews=(intake.REVIEWS[4],))
        self.assertEqual(actions[0]['action'], 'blocked_competing_revision')
        db.close()

    def test_new_hold_blocks_apply_before_queue_mutation(self):
        import sqlite3
        db = sqlite3.connect(':memory:')
        db.execute('CREATE TABLE jobs(package TEXT,source TEXT,candidate TEXT,status TEXT)')
        row = {'package': 'sample', 'source_sha256': 'source',
               'candidate_short': 'short', 'candidate_long': ' long'}
        action = {'action': 'insert', 'row': row, 'source': 'source',
                  'candidate': 'candidate', 'review': Path('proof.json')}
        with patch.object(intake, 'source_held', return_value=True):
            with self.assertRaisesRegex(RuntimeError, 'became held'):
                intake.apply_actions(db, [action])
        self.assertEqual(db.execute('SELECT COUNT(*) FROM jobs').fetchone()[0], 0)
        db.close()


if __name__ == '__main__':
    unittest.main()
