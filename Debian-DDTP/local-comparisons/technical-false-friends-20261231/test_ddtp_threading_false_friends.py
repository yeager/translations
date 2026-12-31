import unittest
from ddtp_surface_language import issues

class FalseFriendTests(unittest.TestCase):
 def test_technical_threading_and_clients(self):
  row=dict(original_short='Library',original_long='Build servers and clients with threading.',
           candidate_short='Bibliotek',candidate_long='Bygg servrar och kunder med gängning.')
  found=issues(row)
  self.assertTrue(any('threading' in x for x in found))
  self.assertTrue(any('klienter' in x for x in found))
  row['candidate_long']='Bygg servrar och klienter med threading.'
  self.assertFalse(any('threading avser' in x or 'klienter' in x for x in issues(row)))

if __name__=='__main__':unittest.main()
