import sqlite3
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path

from ddtp_model_http import _queued_turn


class ModelQueueTests(unittest.TestCase):
    def test_dead_process_ticket_is_recovered(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/'model'
            code = ("import os,sys,time; from pathlib import Path; "
                    "from ddtp_model_http import _queued_turn; "
                    "ctx=_queued_turn(Path(sys.argv[1]),time.monotonic()+5,True); "
                    "ctx.__enter__(); os._exit(0)")
            subprocess.run([sys.executable,'-c',code,str(path)],check=True,timeout=10)
            with _queued_turn(path,time.monotonic()+2,False):
                with sqlite3.connect(str(path)+'.queue.sqlite3') as db:
                    self.assertEqual(db.execute('SELECT count(*) FROM tickets').fetchone()[0],1)

    def test_background_gets_turn_under_foreground_load(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'model'
            order=[]; threads=[]; errors=[]
            def work(name,bg):
                try:
                    with _queued_turn(path,time.monotonic()+5,bg):
                        order.append(name)
                        time.sleep(.01)
                except Exception as exc:errors.append(exc)
            with _queued_turn(path,time.monotonic()+5,False):
                for i in range(7):
                    t=threading.Thread(target=work,args=(str(i),False))
                    t.start();threads.append(t)
                t=threading.Thread(target=work,args=('background',True))
                t.start();threads.append(t)
                time.sleep(.2)
            for t in threads:t.join(6)
            self.assertFalse(errors)
            self.assertEqual(len(order),8)
            self.assertLessEqual(order.index('background'),2)

    def test_database_contention_retries(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/'model'
            with _queued_turn(path,time.monotonic()+3,False):pass
            ready = threading.Event()
            def hold_database():
                with sqlite3.connect(str(path)+'.queue.sqlite3') as db:
                    db.execute('BEGIN IMMEDIATE')
                    ready.set()
                    time.sleep(1.3)
            thread = threading.Thread(target=hold_database)
            thread.start()
            self.assertTrue(ready.wait(3))
            try:
                with _queued_turn(path,time.monotonic()+5,True):pass
            finally:
                thread.join()

    def test_timeout_removes_ticket(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'model'
            with _queued_turn(path,time.monotonic()+2,False):
                with self.assertRaises(TimeoutError):
                    with _queued_turn(path,time.monotonic(),True):pass
                with sqlite3.connect(str(path)+'.queue.sqlite3') as db:
                    self.assertEqual(db.execute('SELECT count(*) FROM tickets').fetchone()[0],1)


if __name__=='__main__':unittest.main()
