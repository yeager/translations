import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from ddtp_model_http import model_slot,request_json

class ModelSlotTest(unittest.TestCase):
 def test_waiting_background_can_close_admission(self):
  import fcntl
  with tempfile.TemporaryDirectory() as d:
   path=Path(d)/'lock'
   with Path(str(path)+'.admission').open('a') as gate:
    fcntl.flock(gate,fcntl.LOCK_EX)
    with patch.dict('os.environ',{'DDTP_MODEL_PRIORITY':'critical'}):
     with self.assertRaises(TimeoutError):
      with model_slot(path,0):pass
   with patch.dict('os.environ',{'DDTP_MODEL_PRIORITY':'critical'}):
    with model_slot(path,0):pass

 def test_background_does_not_hold_priority_while_legacy_slot_busy(self):
  import fcntl
  with tempfile.TemporaryDirectory() as d:
   path=Path(d)/'lock'
   with path.open('a') as legacy, patch.dict('os.environ',{'DDTP_MODEL_PRIORITY':'background'}):
    fcntl.flock(legacy,fcntl.LOCK_EX)
    with self.assertRaises(TimeoutError):
     with model_slot(path,0):pass
    with Path(str(path)+'.priority').open('a') as priority:
     fcntl.flock(priority,fcntl.LOCK_SH|fcntl.LOCK_NB)

 def test_background_yields_to_critical(self):
  with tempfile.TemporaryDirectory() as d:
   path=Path(d)/'lock'
   with patch.dict('os.environ',{'DDTP_MODEL_PRIORITY':'critical'}):
    with model_slot(path,0):
     with patch.dict('os.environ',{'DDTP_MODEL_PRIORITY':'background'}):
      with self.assertRaises(TimeoutError):
       with model_slot(path,0):pass
   with patch.dict('os.environ',{'DDTP_MODEL_PRIORITY':'background'}):
    with model_slot(path,0):pass

 def test_busy_slot_times_out_and_releases(self):
  with tempfile.TemporaryDirectory() as d:
   path=Path(d)/'lock'
   with model_slot(path,0):
    with self.assertRaises(TimeoutError):
     with model_slot(path,0):pass
   with model_slot(path,0):pass
 def test_exception_releases_slot(self):
  with tempfile.TemporaryDirectory() as d:
   path=Path(d)/'lock'
   with self.assertRaises(ValueError):
    with model_slot(path,0):raise ValueError()
   with model_slot(path,0):pass
 def test_request_uses_slot(self):
  from contextlib import contextmanager
  state=[]
  @contextmanager
  def slot():
   state.append('locked')
   try:yield
   finally:state.append('released')
  import io
  def response(*args,**kwargs):
   self.assertEqual(state,['locked'])
   return io.BytesIO(b'{"ok":true}')
  with patch('ddtp_model_http.model_slot',slot),patch('urllib.request.urlopen',response):
   self.assertEqual(request_json('unused'),{'ok':True})
  self.assertEqual(state,['locked','released'])
if __name__=='__main__':unittest.main()
