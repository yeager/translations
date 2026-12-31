import unittest
from ddtp_structure_gate import structure_issues
from ddtp_revision_selection import obsolete,already_done
from ddtp_queue_correct_worker import candidate_sha

class StructureTests(unittest.TestCase):
 def test_first_description_line_can_be_list_item(self):
  source='* First item.\n * Second item.'
  target='  * Första punkten.\n  * Andra punkten.'
  self.assertFalse(structure_issues(source,target))
  self.assertTrue(structure_issues(source,'  * Bara en punkt.'))
 def test_taglib_wrapped_sentence_is_not_an_extra_item(self):
  source='Features:\n  - Extensible design, add other formats or extend\n  - current formats as a library user.\n  - Full support.'
  target='Funktioner:\n  - Utbyggbar utformning.\n  - Fullständigt stöd.'
  self.assertFalse(structure_issues(source,target))
  self.assertTrue(structure_issues(source,'Funktioner:\n  - Bara en funktion.'))
 def test_unrelated_current_formats_remains_a_marker(self):
  self.assertTrue(structure_issues('Intro:\n  - first\n  - current formats as a library user.',
                                   'Inledning:\n  - första'))
 def test_flattened_list_rejected(self):
  self.assertTrue(structure_issues('Intro:\n  * one\n  * two','Inledning: ett; två'))
  self.assertFalse(structure_issues('Intro:\n  * one\n  * two','Inledning:\n  * ett\n  * två'))
 def test_paragraph_count(self):
  self.assertTrue(structure_issues('One\n .\n Two','Ett och två'))
 def test_replacement_only_after_rejection(self):
  old=dict(package='p',source_sha256='s',candidate_short='a',candidate_long='b')
  new=dict(old,candidate_short='c')
  m={'p':dict(old_batch='old.json',source_sha256='s',old_candidate_sha256=candidate_sha(old),
              new_candidate_sha256=candidate_sha(new),note='Reviewed layout')}
  self.assertTrue(obsolete(old,'old.json',m))
  self.assertFalse(obsolete(new,'new.json',m))
  j={'p':dict(status='structure_needs_check',candidate_sha256=candidate_sha(old))}
  self.assertFalse(already_done(new,j,m))
  for status in ('saved_verified','attempt_started','needs_check_existing'):
   j['p']['status']=status
   self.assertTrue(already_done(new,j,m))
if __name__=='__main__':unittest.main()
