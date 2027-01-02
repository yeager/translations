import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch, MagicMock
import polib

spec = importlib.util.spec_from_file_location("upload", Path(__file__).with_name("upload.py"))
u = importlib.util.module_from_spec(spec)
spec.loader.exec_module(u)

def po(*entries):
    p = polib.POFile()
    for entry in entries:
        p.append(polib.POEntry(**entry))
    return p

class Tests(unittest.TestCase):
    def test_fill_and_preserve(self):
        target = po(dict(msgid="Hello", msgstr="Hej"), dict(msgid="Bye", msgstr="Hej då"))
        live = po(dict(msgid="Hello", msgstr=""), dict(msgid="Bye", msgstr="Adjö"))
        merged, planned, conflicts = u.merge(target, live)
        self.assertEqual(len(planned), 1)
        self.assertEqual(conflicts, 1)
        self.assertEqual(merged[0].msgstr, "Hej")
        self.assertEqual(merged[1].msgstr, "Adjö")

    def test_source_change_refused(self):
        with self.assertRaises(ValueError):
            u.merge(po(dict(msgid="Hello", msgstr="Hej")), po(dict(msgid="Hi", msgstr="")))

    def test_plural_and_context(self):
        target = po(dict(msgctxt="count", msgid="file", msgid_plural="files",
                         msgstr_plural={0:"fil", 1:"filer"}))
        live = po(dict(msgctxt="count", msgid="file", msgid_plural="files",
                       msgstr_plural={0:"", 1:""}))
        merged, planned, conflicts = u.merge(target, live)
        self.assertEqual(merged[0].msgstr_plural, {0:"fil", 1:"filer"})
        self.assertEqual(len(planned), 1)
        self.assertEqual(conflicts, 0)

    def test_selects_aligned_draft_only_for_matching_source(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            po(dict(msgid="Old", msgstr="Gammal")).save(str(root/"website-docs.sv.po"))
            po(dict(msgid="New", msgstr="Ny")).save(str(root/"website-docs.source-aligned.sv.po"))
            with patch.object(u, "ROOT", root):
                self.assertEqual(u.select_target("website-docs", po(dict(msgid="Old")))[0].msgstr, "Gammal")
                self.assertEqual(u.select_target("website-docs", po(dict(msgid="New")))[0].msgstr, "Ny")
                with self.assertRaises(ValueError):
                    u.select_target("website-docs", po(dict(msgid="Unknown")))

    def test_partial_plural_preserved(self):
        target = po(dict(msgid="file", msgid_plural="files", msgstr_plural={0:"fil", 1:"filer"}))
        live = po(dict(msgid="file", msgid_plural="files", msgstr_plural={0:"annan", 1:""}))
        merged, planned, conflicts = u.merge(target, live)
        self.assertFalse(planned)
        self.assertEqual(conflicts, 1)
        self.assertEqual(merged[0].msgstr_plural[0], "annan")

    def test_real_targets_complete(self):
        for slug in u.SLUGS:
            p = polib.pofile(str(u.ROOT / (slug + ".sv.po")))
            self.assertTrue(p)
            self.assertEqual(len(u.index(p)), len(p))
            self.assertTrue(all(e.translated() for e in p))

    def test_source_aligned_draft_is_complete(self):
        p = polib.pofile(str(u.ROOT / "website-docs.source-aligned.sv.po"))
        self.assertEqual(len(p), len(u.index(p)))
        self.assertTrue(all(e.translated() for e in p))

    def test_backoff_before_network(self):
        with tempfile.TemporaryDirectory() as d:
            state = Path(d)/"state.json"
            state.write_text(json.dumps({"not_before": 99999999999}))
            with patch.object(u, "STATE", state), patch.object(u.requests, "Session") as session:
                self.assertEqual(u.main(), 75)
                session.assert_not_called()

    def test_fuzzy_existing_preserved(self):
        target = po(dict(msgid="Hello", msgstr="Hej"))
        live = po(dict(msgid="Hello", msgstr="Hej", flags=["fuzzy"]))
        merged, planned, conflicts = u.merge(target, live)
        self.assertFalse(planned)
        self.assertEqual(conflicts, 1)
        self.assertIn("fuzzy", merged[0].flags)

    def test_missing_and_rate_limit(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            token = root/".config/weblate/hosted.token"
            token.parent.mkdir(parents=True)
            token.write_text("test")
            token.chmod(0o600)
            session = MagicMock()
            session.request.side_effect = [
                MagicMock(status_code=404, headers={}),
                MagicMock(status_code=429, headers={"Retry-After":"120"}),
            ]
            with patch.object(u, "STATE", root/"state.json"), patch.object(u, "SHARED_COOLDOWN", root/"cooldown.json"), patch.object(u, "FIRST_RUN", 0), \
                 patch.object(Path, "home", return_value=root), patch.object(u.requests, "Session", return_value=session):
                with self.assertRaises(SystemExit) as exc:
                    u.main()
                self.assertEqual(exc.exception.code, 75)
                state = json.loads((root/"state.json").read_text())
                self.assertEqual(state["components"]["website-docs"]["status"], "language-not-created")
                self.assertGreater(state["not_before"], u.time.time())
                self.assertEqual(session.request.call_count, 2)

    def test_upload_and_readback(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            token = root/".config/weblate/hosted.token"
            token.parent.mkdir(parents=True)
            token.write_text("test")
            token.chmod(0o600)
            target = po(dict(msgid="Hello", msgstr="Hej"))
            live = po(dict(msgid="Hello", msgstr=""))
            target.save(str(root/"website-docs.sv.po"))
            session = MagicMock()
            def request(method, url, **kwargs):
                r = MagicMock(status_code=200)
                nonlocal live
                if method == "POST":
                    self.assertEqual(kwargs["data"]["conflicts"], "ignore")
                    live = polib.pofile(kwargs["files"]["file"][1].decode())
                r.content = str(live).encode()
                return r
            session.request.side_effect = request
            with patch.object(u, "ROOT", root), patch.object(u, "STATE", root/"state.json"), \
                 patch.object(u, "SLUGS", ("website-docs",)), patch.object(u, "FIRST_RUN", 0), \
                 patch.object(Path, "home", return_value=root), patch.object(u.requests, "Session", return_value=session):
                self.assertEqual(u.main(), 0)
                self.assertEqual(json.loads((root/"state.json").read_text())["status"], "verified")
                self.assertEqual(u.main(), 0)
                self.assertEqual(session.request.call_count, 3)

    def test_pending_task_resumes_without_second_upload(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            token = root/".config/weblate/hosted.token"
            token.parent.mkdir(parents=True)
            token.write_text("test")
            token.chmod(0o600)
            target = po(dict(msgid="Hello", msgstr="Hej"))
            target.save(str(root/"website-docs.sv.po"))
            live = po(dict(msgid="Hello", msgstr=""))
            session = MagicMock()
            task = u.BASE + "/api/tasks/test/"
            polls = 0
            posts = 0
            def request(method, url, **kwargs):
                nonlocal live, polls, posts
                r = MagicMock(status_code=200)
                if method == "POST":
                    posts += 1
                    live = polib.pofile(kwargs["files"]["file"][1].decode())
                    r.status_code = 202
                    r.json.return_value = {"task_url": task}
                elif url == task:
                    polls += 1
                    r.json.return_value = {"completed": polls > 1}
                else:
                    r.content = str(live).encode()
                return r
            session.request.side_effect = request
            with patch.object(u, "ROOT", root), patch.object(u, "STATE", root/"state.json"), \
                 patch.object(u, "SHARED_COOLDOWN", root/"cooldown.json"), \
                 patch.object(u, "SLUGS", ("website-docs",)), patch.object(u, "FIRST_RUN", 0), \
                 patch.object(u, "TASK_POLLS", 1), patch.object(u.time, "sleep"), \
                 patch.object(Path, "home", return_value=root), patch.object(u.requests, "Session", return_value=session):
                self.assertEqual(u.main(), 75)
                state = json.loads((root/"state.json").read_text())
                self.assertEqual(state["components"]["website-docs"]["task_url"], task)
                self.assertEqual(u.main(), 0)
                self.assertEqual(posts, 1)

if __name__ == "__main__":
    unittest.main()
