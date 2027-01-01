import os,tempfile,threading,time,unittest
from pathlib import Path
from unittest.mock import patch
from ddtp_model_http import _model_slot,_fair_slot

class FairnessTests(unittest.TestCase):
 def test_waiting_foreground_precedes_next_background(self):
  with tempfile.TemporaryDirectory() as tmp:
   path=Path(tmp)/'model'; order=[]; entered=threading.Event(); release=threading.Event()
   def slot(bg):
    return _fair_slot(path,5,bg)
   def first():
    with slot(True):entered.set();release.wait(3)
   def later(bg):
    with slot(bg):order.append('background' if bg else 'foreground')
   a=threading.Thread(target=first);a.start();self.assertTrue(entered.wait(2))
   b=threading.Thread(target=later,args=(False,));b.start()
   time.sleep(.15)
   c=threading.Thread(target=later,args=(True,));c.start()
   release.set()
   for t in (a,b,c):t.join(3);self.assertFalse(t.is_alive())
   self.assertEqual(order,['foreground','background'])
 def test_zero_timeout_still_acquires_free_slot(self):
  with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ,{'DDTP_MODEL_PRIORITY':'background'}):
   with _model_slot(Path(tmp)/'model',0):pass
if __name__=='__main__':unittest.main()
