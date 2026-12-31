import ast
import re
import sqlite3
import unittest
from pathlib import Path

class CuratedSourcePinTests(unittest.TestCase):
    def test_curated_queries_reject_changed_source(self):
        for number in range(47, 61):
            path = Path(f'ddtp_curate_offline_priority_{number:03}.py')
            with self.subTest(script=path.name):
                tree = ast.parse(path.read_text())
                pins = next(ast.literal_eval(n.value) for n in tree.body
                            if isinstance(n, ast.Assign) and any(
                                isinstance(t, ast.Name) and t.id == 'EXPECTED_SOURCE'
                                for t in n.targets))
                texts = next(n.value for n in tree.body if isinstance(n, ast.Assign)
                             and any(isinstance(t, ast.Name) and t.id == 'TEXT' for t in n.targets))
                self.assertTrue(set(ast.literal_eval(texts)) <= set(pins))
                query = next(ast.literal_eval(n.args[0]) for n in ast.walk(tree)
                             if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
                             and n.func.attr == 'execute' and n.args
                             and isinstance(n.args[0], ast.Constant)
                             and 'SELECT source,candidate,item,rank,release' in str(n.args[0].value))
                db = sqlite3.connect(':memory:')
                db.execute('CREATE TABLE jobs(package,source,candidate,item,rank,release,status)')
                for package in ast.literal_eval(texts):
                    source = pins[package]
                    self.assertRegex(source, r'^[0-9a-f]{64}$')
                    db.execute('DELETE FROM jobs')
                    db.execute('INSERT INTO jobs VALUES(?,?,?,?,?,?,?)',
                               (package, '0' * 64, 'candidate', '{}', 1, 'release', 'model_pending'))
                    self.assertIsNone(db.execute(query, (package, source)).fetchone())
                    db.execute('UPDATE jobs SET source=?', (source,))
                    self.assertIsNotNone(db.execute(query, (package, source)).fetchone())
                db.close()

if __name__ == '__main__':
    unittest.main()
