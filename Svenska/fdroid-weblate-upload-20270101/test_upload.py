import importlib.util,json,tempfile,unittest
from pathlib import Path
from unittest.mock import patch,MagicMock
spec=importlib.util.spec_from_file_location('upload',Path(__file__).with_name('upload.py'))
u=importlib.util.module_from_spec(spec);spec.loader.exec_module(u)
class UploadTests(unittest.TestCase):
 def test_merge_preserves_unrelated(self):
  base={'a':'gammal','b':'oförändrad'};target={'a':'ny','b':'oförändrad'}
  merged,delta,conflicts=u.merge(base,target,{'a':'A','b':'B'},{'a':'gammal','b':'annan'},{'a':'A','b':'B'})
  self.assertEqual(merged,{'a':'ny','b':'annan'});self.assertFalse(conflicts)
 def test_conflicts_and_idempotence(self):
  b={'a':'old'};t={'a':'new'};s={'a':'A'}
  self.assertTrue(u.merge(b,t,s,{'a':'other'},s)[2])
  self.assertTrue(u.merge(b,t,s,b,{'a':'changed'})[2])
  self.assertFalse(u.merge(b,t,s,t,s)[2])
 def test_rate_limit_persisted(self):
  with tempfile.TemporaryDirectory() as d:
   f=Path(d)/'state.json';session=MagicMock()
   response=MagicMock(status_code=429,headers={'Retry-After':'120'});session.request.return_value=response
   with patch.object(u,'statefile',f),patch.object(u,'state',{},create=True),patch.object(u,'session',session,create=True),patch.object(u.time,'time',return_value=1000):
    with self.assertRaises(SystemExit) as exc:u.request('GET',u.BASE+'/api/example/')
    self.assertEqual(exc.exception.code,75)
    self.assertEqual(json.loads(f.read_text())['not_before'],1120)
 def test_server_failure_persisted(self):
  with tempfile.TemporaryDirectory() as d:
   f=Path(d)/'state.json';session=MagicMock();session.request.return_value=MagicMock(status_code=503)
   with patch.object(u,'statefile',f),patch.object(u,'state',{},create=True),patch.object(u,'session',session,create=True),patch.object(u.time,'time',return_value=1000):
    with self.assertRaises(SystemExit) as exc:u.request('GET',u.BASE+'/api/example/')
    self.assertEqual(exc.exception.code,75)
    self.assertEqual(json.loads(f.read_text())['not_before'],1600)
 def test_upload_and_readback(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);token=root/'.config/weblate/hosted.token';token.parent.mkdir(parents=True);token.write_text('fixture');token.chmod(0o600)
   for suffix,val in [('baseline',{'a':'old'}),('target',{'a':'new'}),('source',{'a':'A'})]:
    (root/('website.'+suffix+'.json')).write_text(json.dumps(val))
   live={'a':'old','unrelated':'concurrent'};posts=[]
   def request(method,url,**kw):
    if method=='POST':
     payload=json.loads(kw['files']['file'][1]);posts.append(payload);live.update(payload)
     return MagicMock(status_code=200)
    return MagicMock()
   def getfile(slug,lang):return {'a':'A'} if lang=='en' else dict(live)
   with patch.object(u,'EARLIEST',0),patch.object(u,'root',root),patch.object(u,'statefile',root/'state.json'),patch.object(u,'SLUGS',('website',)),patch.object(Path,'home',return_value=root),patch.object(u,'request',side_effect=request),patch.object(u,'getfile',side_effect=getfile):
    u.main()
    self.assertEqual(posts,[{'a':'new','unrelated':'concurrent'}])
    self.assertEqual(json.loads((root/'state.json').read_text())['status'],'verified')
    u.main();self.assertEqual(len(posts),1)
if __name__=='__main__':unittest.main()
