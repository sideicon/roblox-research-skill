"""Chart and creator checks against synthetic data and the saved example."""
import datetime, unittest, json, subprocess, tempfile, io, contextlib
from urllib.error import HTTPError
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "skills" / "roblox-research"
sys.path.insert(0, str(BASE / "scripts"))
import trends, creator_feeds as feeds, trend_board as board
CAPTURE = ROOT / "examples" / "hide-a-t-rex-from-mom" / "trends.json"
SAMPLE = json.loads(CAPTURE.read_text(encoding="utf-8"))
A,B=trends.SORTS
def readxml(body):
    cid=next(iter(feeds.PANEL))
    obj=dict(channelId=cid,issues=[],videos=[])
    start=datetime.datetime(2026,1,1,tzinfo=datetime.timezone.utc)
    end=start+datetime.timedelta(days=1)
    feeds._parse(body,obj,start,end)
    return obj
def video(date='2026-01-02T00:00:00Z',v='12345678901'):
    return f'<entry><yt:videoId>{v}</yt:videoId><yt:channelId>{next(iter(feeds.PANEL))}</yt:channelId><title>Fishing</title><published>{date}</published><media:group><media:description>https://www.roblox.com/games/1234/game https://www.roblox.com/games/1234/a</media:description></media:group></entry>'
def wrap(entries):
    return ('<feed xmlns="http://www.w3.org/2005/Atom" xmlns:yt="http://www.youtube.com/xml/schemas/2015" xmlns:media="http://search.yahoo.com/mrss/"><yt:channelId>'+next(iter(feeds.PANEL))[2:]+'</yt:channelId><title>Flamingo</title>'+entries+'</feed>').encode()
class Test(unittest.TestCase):
    def test_dupes_future(self):
        f=readxml(wrap(video()+video()+video("2026-01-02T00:00:01Z",'00000000000')+video("2025-12-31T23:59:59Z","11111111111")))
        self.assertEqual([v["places"] for v in f["videos"]],[[1234]])
        self.assertIn("duplicate"," ".join(f['issues']))
    def test_truncation(self):
        self.assertIn("truncated",str(readxml(wrap(video()))["issues"]))
    def test_feed_no_identity(self):
        for body in [wrap(video()).replace(b'<yt:channelId>',b'<yt:channelId>Broken'),b'<!DOCTYPE feed>','a'.encode()*1_000_001]:
            with self.assertRaises(ValueError): readxml(body)
    def test_partial_charts(self):
        def partial(url):
            if A in url: raise TimeoutError()
            return {'sortId':B,'games':[{'name':'Catch','rootPlaceId':55,'universeId':35,'playerCount':0}]},None
        d=trends.charts(partial)
        self.assertEqual(d[A]['games'],[])
        self.assertEqual(d[B]['games'][0]['playing'],0)
        page=board.render(dict(schema='roblox-trends-1',charts=d))
        self.assertIn('Unknown',page)
        self.assertIn('>0</b>',page)
    def test_duplicate_id(self):
        a=dict(rootPlaceId=33,universeId=99,name='M')
        warnings=[]
        games=trends.chart_rows(dict(sortId=A,games=[a,a,dict(a,universeId=1,isSponsored=True),dict(a,universeId=2)]),A,warnings)
        self.assertEqual([g["rank"] for g in games],[4])
        self.assertIsNone(games[0]["playing"])
        self.assertTrue(warnings)
    def test_rate_limit(self):
        body = io.BytesIO(b"Busy")

        def throttle(url):
            raise HTTPError(url, 429, "Busy", {}, body)

        self.assertEqual(list(trends.charts(throttle)),[A])
        self.assertTrue(body.closed)
    def test_injection(self):
        bad={"rank":1,"universeId":51,"rootPlaceId":31,"name":'<svg onload=alert(1)>',"genre":'<b>test</b>'}
        page=board.render(dict(schema='roblox-trends-1',charts={A:{'games':[bad]}}))
        self.assertNotIn('<svg',page)
        self.assertNotIn('<b>test</b>',page)
        self.assertIn('&lt;svg',page)
        bad['rootPlaceId']='javascript:bad'
        with self.assertRaises(ValueError):board.render(dict(schema='roblox-trends-1',charts={A:{'games':[bad]}}))
    def test_real_report(self):
        out=io.StringIO()
        with contextlib.redirect_stdout(out):trends.summarize(SAMPLE,20)
        for content in ['30.9%','32.9%','87 distinct uploads','both shortlists 3','11/11']:
            self.assertIn(content,out.getvalue())
        raw=board.render(SAMPLE)
        self.assertEqual(raw.count('watch?v='),87)
        self.assertEqual(raw.count('data-flags='),285)
        self.assertIn('30.9%',raw)
    def test_no_overwrites(self):
        with tempfile.TemporaryDirectory() as td:
            target=Path(td)/'x.html'
            target.write_text('keep')
            for cmd in [[trends.__file__],[board.__file__,str(CAPTURE)]]:
                r=subprocess.run([sys.executable,'-B',*cmd,'--out',str(target)],capture_output=True)
                self.assertEqual(r.returncode,2)
                self.assertEqual(target.read_text(),'keep')
if __name__=="__main__":unittest.main(verbosity=2)
