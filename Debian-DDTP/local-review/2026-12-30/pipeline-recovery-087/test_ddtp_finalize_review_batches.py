import json,tempfile,unittest
from pathlib import Path
from ddtp_finalize_review_batches import disposition, initialize_empty_public_check
from ddtp_queue_correct_worker import candidate_sha

def row():
    return dict(package='example',source_sha256='source',candidate_short='Kort',candidate_long=' Lång')

class FinalizationTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.root=Path(self.temp.name)
    def tearDown(self):
        self.temp.cleanup()
    def test_empty_public_check_only_for_no_receipts(self):
        path=self.root/'public.jsonl'
        initialize_empty_public_check(path,[{'status':'saved_verified'}])
        self.assertFalse(path.exists())
        initialize_empty_public_check(path,[])
        self.assertEqual(path.read_text(),'')
        path.write_text('existing evidence\n')
        initialize_empty_public_check(path,[])
        self.assertEqual(path.read_text(),'existing evidence\n')
    def test_exact_saved_revision_required(self):
        r=row()
        receipt=dict(package='example',source_sha256='source',candidate_sha256=candidate_sha(r),status='saved_verified')
        self.assertEqual(disposition([r],[receipt],{},self.root),([receipt],[]))
        self.assertIsNone(disposition([r],[dict(receipt,candidate_sha256='different')],{},self.root))
        self.assertIsNone(disposition([r],[dict(receipt,status='attempt_started')],{},self.root))
    def test_supersession_requires_matching_replacement(self):
        old=row();new=dict(old,candidate_long=' Ny')
        name='DDTP-archive-yeager-reviewed-999.json'
        (self.root/name).write_text(json.dumps([new]))
        proof=dict(batch=name,source_sha256='source',candidate_sha256=candidate_sha(new))
        receipts,superseded=disposition([old],[],{'example':proof},self.root)
        self.assertFalse(receipts)
        self.assertEqual(superseded[0]['replacement_batch'],name)
        self.assertIsNone(disposition([old],[],{'example':dict(proof,source_sha256='other')},self.root))
        self.assertIsNone(disposition([old],[],{'example':dict(proof,candidate_sha256='other')},self.root))
    def test_replacement_path_cannot_escape_root(self):
        proof=dict(batch='../DDTP-archive-yeager-reviewed-999.json',source_sha256='source',candidate_sha256='other')
        self.assertIsNone(disposition([row()],[],{'example':proof},self.root))

if __name__=='__main__':unittest.main()
