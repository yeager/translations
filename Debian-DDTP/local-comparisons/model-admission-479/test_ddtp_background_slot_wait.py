import os
import tempfile
import unittest
from contextlib import contextmanager
from pathlib import Path
from unittest.mock import patch
from ddtp_model_http import model_slot

class BackgroundWaitTest(unittest.TestCase):
 def test_background_can_reserve_admission_while_foreground_drains(self):
  waits=[]
  @contextmanager
  def slot(path,wait):
   waits.append(wait)
   yield
  with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ,{'DDTP_MODEL_PRIORITY':'background'}), patch('ddtp_model_http._model_slot',slot):
   with model_slot(Path(tmp)/'model'):pass
  self.assertEqual(waits,[1800])
