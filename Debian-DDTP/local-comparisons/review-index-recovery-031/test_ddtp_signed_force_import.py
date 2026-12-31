import unittest
from ddtp_current_submitted_revisions import merge_signed_force_correction
from ddtp_queue_correct_worker import sha,candidate_sha

class SignedForceImportTests(unittest.TestCase):
 def test_only_exact_verified_save_is_imported(self):
  old=dict(package='example',original_short='source',original_long='text',
           candidate_short='gammal',candidate_long='texten',source_sha256=sha('source','text'))
  row=dict(old,candidate_short='ny',signed_previous_sha256=candidate_sha(old))
  receipt=dict(package='example',account='yeager',status='saved_verified',
               source_sha256=old['source_sha256'],candidate_sha256=candidate_sha(row),
               description_id=12,timestamp=20)
  records,rows={},{}
  self.assertFalse(merge_signed_force_correction(records,rows,row,dict(receipt,status='fetched'),old))
  self.assertFalse(merge_signed_force_correction(records,rows,row,dict(receipt,account='other'),old))
  self.assertTrue(merge_signed_force_correction(records,rows,row,receipt,old))
  self.assertEqual(rows['example']['description_id'],12)
  self.assertFalse(merge_signed_force_correction(records,rows,row,receipt,old))

 def test_newer_different_revision_is_not_replaced(self):
  old=dict(package='example',original_short='source',original_long='text',
           candidate_short='gammal',candidate_long='texten',source_sha256=sha('source','text'))
  row=dict(old,candidate_short='ny',signed_previous_sha256=candidate_sha(old))
  receipt=dict(package='example',account='yeager',status='saved_verified',
               source_sha256=old['source_sha256'],candidate_sha256=candidate_sha(row),
               description_id=12,timestamp=20)
  records={'example':dict(description_id=12,source_sha256=old['source_sha256'],timestamp=10)}
  rows={'example':dict(old,candidate_short='annan')}
  self.assertFalse(merge_signed_force_correction(records,rows,row,receipt,old))
if __name__=='__main__':unittest.main()
