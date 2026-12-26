"""Regression checks for damaged responses, source dates and chart scope."""
from datetime import datetime, timezone
from email.utils import formatdate
from html.parser import HTMLParser
from http.client import IncompleteRead
from io import BytesIO
import json
import unittest
from unittest.mock import patch


from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "skills" / "roblox-research"
sys.path.insert(0, str(BASE / "scripts"))
import creator_feeds
import snapshot
import trend_board
import trends


class SnapshotTests(unittest.TestCase):
    @staticmethod
    def payload():
        return {"data": [{"id": 51, "rootPlaceId": 81, "name": "Dock",
                          "creator": {"name": "Studio"}, "playing": 0, "visits": 300}]}

    def test_interrupted_art_preserves_verified_counts(self):
        def read(url):
            if url.startswith(snapshot.GAMES):
                return self.payload(), formatdate(usegmt=True)
            self.assertIn("thumbnails.roblox.com", url)
            raise IncompleteRead(b"partial")

        doc = snapshot.collect([("universe", 51)], include_art=True, reader=read)
        self.assertTrue(doc["countsRetrievedUtc"])
        game, = doc["games"]
        self.assertEqual((game["universeId"], game["playing"], game["visits"]), (51, 0, 300))
        self.assertTrue(doc["issues"], "Interrupted artwork should leave a visible warning")
        for field in ("icon", "gallery"):
            self.assertNotIn("url", game.get(field) or {})

    def test_missing_http_date_warns_but_preserves_zero(self):
        doc = snapshot.collect([("universe", 51)], include_art=False,
                               reader=lambda url: (self.payload(), None))
        self.assertEqual(doc["games"][0]["playing"], 0)
        self.assertRegex(" ".join(doc["issues"]), r"(?i)date|timestamp|freshness")


def chart_entry(uid, count=10):
    return {"universeId": uid, "rootPlaceId": uid + 1000, "name": f"Game {uid}",
            "genreL1": "Action", "playerCount": count}


class ChartTests(unittest.TestCase):
    def rows(self, *entries):
        warnings = []
        key = "top-playing-now"
        rows = trends.chart_rows({"sortId": key, "games": list(entries)}, key, warnings)
        return rows, warnings

    def test_sponsored_copy_keeps_organic_position(self):
        ad = dict(chart_entry(1, 900), isSponsored=True)
        game = chart_entry(1, 20)
        for expected, entries in [(1, (game, ad)), (2, (ad, game))]:
            with self.subTest(organic_rank=expected):
                rows, _ = self.rows(*entries, chart_entry(2))
                self.assertEqual([(r["rank"], r["playing"]) for r in rows],
                                 [(expected, 20), (3, 10)])

    def test_malformed_rows_do_not_shift_ranks_or_invent_counts(self):
        rows, warnings = self.rows(None, {"name": "No IDs"}, chart_entry(3, False),
                                   dict(chart_entry(4), rootPlaceId=False), chart_entry(5, 0))
        self.assertEqual([(r["rank"], r["playing"]) for r in rows], [(3, None), (5, 0)])
        self.assertTrue(warnings)

    def test_two_organic_rows_for_one_universe_are_ambiguous(self):
        rows, warnings = self.rows(chart_entry(1), chart_entry(1, 99), chart_entry(2))
        self.assertEqual([r["rank"] for r in rows], [3])
        self.assertTrue(warnings)


class FeedTests(unittest.TestCase):
    def sample(self, *times):
        channel = "UC" + "1" * 22
        entries = "".join(
            f"<entry><yt:channelId>{channel}</yt:channelId><yt:videoId>{i:011}</yt:videoId>"
            f"<title>Clip {i}</title><published>{stamp}</published></entry>"
            for i, stamp in enumerate(times, 1))
        raw = (f'<feed xmlns="http://www.w3.org/2005/Atom" '
               f'xmlns:yt="http://www.youtube.com/xml/schemas/2015">'
               f'<yt:channelId>{channel}</yt:channelId><title>Sample</title>{entries}</feed>')
        response = BytesIO(raw.encode("utf-8"))
        response.headers = {"Date": formatdate(usegmt=True)}
        start = datetime(2026, 1, 1, tzinfo=timezone.utc)
        end = datetime(2026, 1, 8, tzinfo=timezone.utc)
        with patch.object(creator_feeds._CLIENT, "open", return_value=response) as opened:
            item, = creator_feeds.collect_feeds([channel], start, end)
        opened.assert_called_once()
        return item

    def test_future_only_is_unknown_coverage(self):
        item = self.sample("2099-01-09T00:00:00Z")
        self.assertNotEqual(item["status"], "ok")
        self.assertTrue(item["issues"])
        self.assertFalse(item["videos"])
        self.assertIsNone(item["oldestUtc"])

    def test_older_feed_can_have_zero_uploads_in_window(self):
        item = self.sample("2025-12-30T00:00:00Z")
        self.assertEqual(item["status"], "ok")
        self.assertEqual(item["videos"], [])

    def test_valid_entries_survive_an_out_of_window_future_date(self):
        item = self.sample("2099-01-09T00:00:00Z", "2026-01-02T00:00:00Z",
                           "2025-12-31T23:59:59Z")
        self.assertEqual(item["status"], "ok")
        self.assertEqual([r["title"] for r in item["videos"]], ["Clip 2"])
        self.assertEqual(item["oldestUtc"], "2025-12-31T23:59:59Z")


class BoardContents(HTMLParser):
    """Inspect the rendered figures and filter flags, ignoring CSS and nonce values."""
    def __init__(self, page):
        super().__init__()
        self.words = []
        self.flags = []
        self.skip = False
        self.feed(page)
        self.close()
        self.text = " ".join(" ".join(self.words).split()).lower()

    def handle_starttag(self, tag, attrs):
        if tag in ("style", "script"):
            self.skip = True
        if tag == "tr" and "data-flags" in dict(attrs):
            self.flags.append(set(dict(attrs)["data-flags"].split()))

    def handle_endtag(self, tag):
        if tag in ("style", "script"):
            self.skip = False

    def handle_data(self, data):
        if not self.skip:
            self.words.append(data)


def sample_board():
    # Universe 1 overlaps in the first five. Universe 6 overlaps only at rank six.
    # Its 900 players would change the top-five Action share from 60% to 6%.
    charts = {}
    for key, ids in zip(("top-playing-now", "top-trending"),
                        ([1, 2, 3, 4, 5, 6], [7, 1, 8, 9, 10, 6])):
        games = [{"rank": rank, "universeId": uid, "rootPlaceId": uid + 1000,
                  "name": f"Game {uid}", "genre": "Action" if uid == 1 else "Puzzle",
                  "playing": {1: 60, 6: 900}.get(uid, 10)}
                 for rank, uid in enumerate(ids, 1)]
        charts[key] = {"games": games, "issues": [], "retrievedUtc": "2026-01-08T00:00:00Z"}
    return {"schema": "roblox-trends-1", "charts": charts, "issues": [], "channels": [],
            "startUtc": "2026-01-01T00:00:00Z", "endUtc": "2026-01-08T00:00:00Z",
            "finishedUtc": "2026-01-08T00:00:01Z"}


class BoardTests(unittest.TestCase):
    def check_five(self, page):
        board = BoardContents(page)
        self.assertRegex(board.text, r"(?:first|top) 5\b")
        self.assertNotRegex(board.text, r"(?:first|top) 20s?\b")
        self.assertRegex(board.text, r"both top 5s? 1\b")
        self.assertEqual(board.text.count("5 / 5 valid"), 2)
        self.assertEqual(board.text.count("60.0%"), 2)
        self.assertEqual(board.text.count("40.0%"), 2)
        self.assertEqual(sum("first" in flags for flags in board.flags), 10)
        self.assertEqual(sum("both" in flags for flags in board.flags), 2)

    def test_explicit_cutoff_overrides_saved_limit(self):
        doc = sample_board()
        doc["limit"] = 20
        self.check_five(trend_board.render(doc, limit=5))

    def test_persisted_cutoff_used_when_not_overridden(self):
        with patch.object(trends, "charts", return_value=sample_board()["charts"]):
            doc = trends.capture(7, [], no_creators=True, limit=5)
        self.assertEqual(doc["limit"], 5)
        self.check_five(trend_board.render(json.loads(json.dumps(doc))))

    def test_invalid_saved_limits_are_rejected(self):
        for limit in (0, -1, 101, True, "5"):
            with self.subTest(limit=limit), self.assertRaises(ValueError):
                trend_board.render(dict(sample_board(), limit=limit))

    def test_legacy_capture_defaults_to_twenty(self):
        board = BoardContents(trend_board.render(sample_board()))
        self.assertRegex(board.text, r"(?:first|top) 20\b")
        self.assertEqual(sum("both" in flags for flags in board.flags), 4)


if __name__ == "__main__":
    with patch("socket.create_connection", side_effect=AssertionError("Network disabled")), \
            patch("socket.getaddrinfo", side_effect=AssertionError("DNS disabled")):
        unittest.main()
