import unittest
from datetime import datetime
from ddtp_public_check_window import select_window, review_times, publication_times
from ddtp_verify_public import candidate_hash

class WindowTests(unittest.TestCase):
 def test_rechecks_not_starved_by_new_submissions(self):
  rows=[dict(package=f'pkg{i}',description_id=i,popcon_rank=i,
             original_short='text editor',original_long='edit text',
             candidate_short='textredigerare',candidate_long='redigera text') for i in range(50)]
  key=lambda r:(r['package'],r['description_id'],candidate_hash(r))
  checks={key(rows[-1]):dict(status='verified',timestamp_utc='2026-01-01T00:00:00+00:00')}
  result=select_window(rows,checks,1800000000,25,{key(rows[-1]):1800000000})
  self.assertEqual(len(result),25)
  self.assertIn(rows[-1],result)
  self.assertEqual(select_window(rows,checks,1800000000,1,{key(rows[-1]):1800000000}),[rows[-1]])
 def test_recheck_after_later_review(self):
  row=dict(package='example',description_id=1,original_short='text editor',
           original_long='edit text',candidate_short='textredigerare',candidate_long='redigera text')
  key=('example',1,candidate_hash(row))
  checks={key:dict(status='verified',timestamp_utc='2026-01-01T00:00:00+00:00')}
  self.assertEqual(select_window([row],checks,1800000000,reviewed_at={key:1800000000}),[row])
  self.assertEqual(select_window([row],checks,1800000000,reviewed_at={key:1700000000}),[])
 def test_verified_before_exact_ordered_chain_is_rechecked(self):
  row=dict(package='correction',description_id=7,original_short='source',
           original_long=' source body',candidate_short='mål',candidate_long=' måltext')
  key=('correction',7,candidate_hash(row))
  checks={key:dict(status='verified',timestamp_utc='2027-01-01T10:00:00+00:00')}
  later=datetime.fromisoformat('2027-01-01T12:00:00+00:00').timestamp()
  self.assertEqual(select_window([row],checks,later+60,complete_at={key:later}),[row])
  self.assertEqual(select_window([row],checks,later+60,
                                 complete_at={('correction',8,key[2]):later}),[])
  self.assertEqual(select_window([row],checks,later+60,
                                 complete_at={('correction',7,'other-candidate'):later}),[])
  self.assertEqual(select_window([row],{key:dict(status='verified',
                        timestamp_utc='2027-01-01T13:00:00+00:00')},later+60,
                        complete_at={key:later}),[])
 def test_review_times_require_exact_revision(self):
  saved=[dict(package='x',description_id=5,source_sha256='s',candidate_sha256='c',status='saved_verified')]
  reviews=[dict(package='x',source_sha256='s',candidate_sha256='wrong',status='published',timestamp=10),
           dict(package='x',source_sha256='s',candidate_sha256='c',status='reviewed',
                review_count_before=1,review_count_after=2,timestamp=20)]
  self.assertEqual(review_times(saved,reviews),{('x',5,'c'):20})
 def test_pending_before_review_is_rechecked_without_waiting_an_hour(self):
  row=dict(package='example',description_id=1,original_short='text editor',
           original_long='edit text',candidate_short='textredigerare',candidate_long='redigera text')
  key=('example',1,candidate_hash(row))
  checks={key:dict(status='pending',timestamp_utc='2026-01-01T00:00:00+00:00')}
  self.assertEqual(select_window([row],checks,1767225610,reviewed_at={key:1767225605}),[row])
  self.assertEqual(select_window([row],checks,1767225610,reviewed_at={key:1767225590}),[])
 def test_fresh_and_retry_fairness(self):
  rows=[dict(package=f'pkg{i}',description_id=i,popcon_rank=i,
             original_short='text editor',original_long='edit text',
             candidate_short='textredigerare',candidate_long='redigera text') for i in range(10)]
  checks={(r['package'],r['description_id'],candidate_hash(r)):
          dict(status='pending',timestamp_utc='2026-01-01T00:00:00+00:00') for r in rows[:5]}
  result=select_window(rows,checks,1800000000,5)
  self.assertEqual(len(result),5)
  self.assertEqual([r['package'] for r in result],['pkg5','pkg6','pkg7','pkg0','pkg1'])
 def test_verified_skipped(self):
  row=dict(package='example',description_id=1,original_short='text editor',original_long='edit text',
           candidate_short='textredigerare',candidate_long='redigera text')
  checks={('example',1,candidate_hash(row)):dict(status='verified')}
  self.assertEqual(select_window([row],checks,1800000000),[])
 def test_published_revision_prioritized_without_trusting_other_hashes(self):
  rows=[dict(package=f'pkg{i}',description_id=i,popcon_rank=i,
             original_short='text',original_long='text',
             candidate_short='text',candidate_long='text') for i in range(10)]
  h=candidate_hash(rows[-1])
  saved=[dict(package='pkg9',source_sha256='s',candidate_sha256=h,
              description_id=9,status='saved_verified')]
  review=dict(package='pkg9',source_sha256='s',candidate_sha256=h,description_id=9,
              account='alma',owner='yeager',status='published',review_count_before=2,timestamp=100)
  times=publication_times(saved,[review,dict(review,candidate_sha256='wrong')])
  self.assertEqual(times,{('pkg9',9,h):100})
  self.assertEqual(select_window(rows,{},200,limit=2,published_at=times)[0],rows[-1])
  other=('pkg8',8,candidate_hash(rows[8]))
  self.assertEqual(select_window(rows,{},200,limit=2,published_at=times,
                                 complete_at={other:150})[0],rows[8])
if __name__=='__main__':unittest.main()
