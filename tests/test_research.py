"""Offline checks for competitor snapshots, art and reward calculations."""
import unittest, json, subprocess, tempfile, math
from io import BytesIO
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "skills" / "roblox-research"
sys.path.insert(0, str(BASE / "scripts"))
from snapshot import parse_target,collect,artwork
from urllib.error import HTTPError
from odds import model
from board import render

def fake(url):
    if "/places/11/" in url or "/places/12/" in url: data={'universeId':91}
    elif "/places/20/" in url: data={'universeId':92}
    elif "games.roblox" in url:
        data={'data':[{'id':92, 'rootPlaceId':20,'name':'Fish','playing':None,'visits':40},
            {'id':91,'rootPlaceId':11,'name':'<script>alert()</script>','playing':0,'visits':20}]}
    elif 'gameicons' in url: data={'data':[{'targetId':20,'state':'Pending','imageUrl':'https://tr.rbxcdn.com/test'},{'targetId':11,'state':'Completed','imageUrl':'https://tr.rbxcdn.com/test'}]}
    elif 'multiget' in url: data={'data':[{'universeId':91,'thumbnails':[{'targetId':701,'state':'Completed','imageUrl':'https://notrbxcdn.com/test'}]}]}
    else: raise ValueError("unexpected")
    return data,None
targets=[('place',11),('place',20),('place',12),('universe',91)]
class Test(unittest.TestCase):
    def test_ids(self):
        self.assertEqual(parse_target("https://www.roblox.com/en-us/games/123/hi?a=1"),('place',123))
        self.assertEqual(parse_target("u:21"),('universe',21))
        for s in ('0','-1','u:0','https://roblox.com.evil.example/games/123','https://roblox.com@evil.example/games/35','https://other.example/123','1,42','99999999999999999999'):
            with self.assertRaises(ValueError): parse_target(s)
    def test_capture(self):
        data=collect(targets,reader=fake)
        self.assertEqual([r['universeId'] for r in data['games']],[91,92])
        self.assertEqual([g['playing'] for g in data['games']],[0,None])
        self.assertEqual(data['games'][0]['inputPlaces'],[11,12])
        self.assertIn('non-root',' '.join(data['issues']))
        self.assertEqual(data['games'][0]['gallery']['state'],'Unverified URL')
        self.assertEqual(data['games'][1]['icon']['state'],'Pending')
    def test_art_block(self):
        self.assertNotIn('url',artwork({'state':'Completed','imageUrl':'javascript:alert(1)'}))
        self.assertNotIn('url',artwork({'state':'Completed','imageUrl':'https://tr.rbxcdn.com.evil.org/x'}))
    def test_rate_limit(self):
        body = BytesIO(b"Too many")

        def throttle(url):
            raise HTTPError(url, 429, "Too many", {}, body)

        d=collect(targets,reader=throttle)
        self.assertTrue(body.closed)
        self.assertFalse(d['games'])
        self.assertEqual(len(d['requests']),1)
        self.assertIn('429',str(d['issues']))
    def test_partial(self):
        def outage(url):
            if 'thumbnail' in url: raise TimeoutError()
            return fake(url)
        self.assertEqual(len(collect(targets,reader=outage)['games']),2)
    def test_dupes(self):
        def twice(url):
            d,h=fake(url)
            if 'games.roblox' in url: d['data'].append(d['data'][1])
            return d,h
        d=collect(targets,reader=twice)
        self.assertEqual([g['universeId'] for g in d['games']],[92])
    def test_board(self):
        data=collect(targets,reader=fake)
        page=render(data,'</title><script>hi</script>')
        self.assertNotIn('<script>',page)
        self.assertNotIn('notrbxcdn',page)
        self.assertEqual(page.count('<img '),1)
        self.assertEqual(page.count('<article>'),2)
        self.assertIn('Unknown',page)
        self.assertIn('<b>0</b>',page)
    def test_malformed(self):
        for bad in [{}, {'schema':1,'games':[]},{'schema':1,'games':[{'rootPlaceId':'javascript:;'}]}]:
            with self.assertRaises(ValueError): render(bad,'Test')
    def test_odds(self):
        m=model(1,100,2,20)
        self.assertAlmostEqual(m['uncapped']['missPercentAfterAttempts'],36.60323412732295)
        self.assertEqual(m['uncapped']['attemptsToFirst']['p90'],230)
        self.assertEqual(m['capped']['activeMinutesToFirst']['p90'],40)
        self.assertEqual(m['capped']['missPercentAfterAttempts'],0)
        self.assertAlmostEqual(m['capped']['attemptsToFirst']['mean'],sum(.99**i for i in range(20)))
    def test_edges(self):
        self.assertEqual(model(0,30,1,7)['capped']['attemptsToFirst']['mean'],7)
        self.assertEqual(model(100,1)['uncapped']['attemptsToFirst']['p95'],1)
        self.assertEqual(model(50,1)['uncapped']['attemptsToFirst']['p50'],1)
        self.assertEqual(model(0.5,20)['uncapped']['attemptsToFirst']['p90'],460)
        for p in [float('nan'),float('inf'),-1,101]:
            with self.assertRaises(ValueError): model(p,5)
    def test_waits(self):
        for p in [.0001,.01,.5,1,5,15,50,90,96,99.9]:
            item=model(p,20)['uncapped']['attemptsToFirst']
            for q in [50,90,95]:
                n=item['p'+str(q)]
                self.assertLessEqual(n*math.log1p(-p/100),math.log1p(-q/100)+1e-12)
                self.assertGreater((n-1)*math.log1p(-p/100),math.log1p(-q/100)-1e-12)
    def test_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            target=Path(d)/'test.html'
            target.write_text('keep')
            data=Path(d)/'snapshot.json'
            data.write_text(json.dumps(collect(targets,reader=fake)))
            for script, arg in [('snapshot.py','123'),('board.py',str(data))]:
                r=subprocess.run([sys.executable,'-B',str(BASE/'scripts'/script),arg,'--out',str(target)],capture_output=True)
                self.assertEqual(r.returncode,2)
                self.assertEqual(target.read_text(),'keep')
if __name__=='__main__': unittest.main(verbosity=2)
