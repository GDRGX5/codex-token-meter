import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import chatgpt_usage as meter

MODEL = "gpt-6.3-astra"


class Astra63(unittest.TestCase):
    def setUp(self):
        self.catalog = meter.PriceCatalog(ROOT / "prices.json")

    def test_threshold(self):
        for n, rates in [(272000, (8, .4, 10, 40)), (272001, (16, .8, 20, 60))]:
            with self.subTest(n=n):
                tokens = meter.TokenSnapshot(input_tokens=n, cached_input_tokens=100000,
                    cache_write_input_tokens=20000, output_tokens=5000, total_tokens=n+5000)
                counts = (n-120000, 100000, 20000, 5000)
                expected = sum(a*b for a,b in zip(counts, rates))/1000000
                self.assertAlmostEqual(self.catalog.estimate(MODEL, tokens), expected)

    def test_exact_id(self):
        self.assertIsNotNone(self.catalog.find(" GPT-6.3-ASTRA "))
        self.assertIsNone(self.catalog.find(MODEL + "-unknown"))

    def test_compact(self):
        self.check_reports((",", ":"))

    def test_spaced(self):
        self.check_reports((", ", ": "))

    def check_reports(self, separators):
        with tempfile.TemporaryDirectory() as temp:
            home = Path(temp)
            folder = home / "sessions" / "2026" / "12" / "15"
            folder.mkdir(parents=True)
            usage = dict(input_tokens=100000, output_tokens=10000, total_tokens=110000)
            events = [
                ("session_meta", dict(id="test-session")),
                ("turn_context", dict(model=MODEL)),
                ("event_msg", dict(type="token_count", info=dict(
                    total_token_usage=usage, last_token_usage=usage))),
            ]
            path = folder / "rollout-2026-12-15T10-00-00-00000000-0000-0000-0000-000000000001.jsonl"
            path.write_text("\n".join(json.dumps(dict(timestamp=f"2026-12-15T02:00:0{i}Z",
                type=t, payload=p), separators=separators) for i,(t,p) in enumerate(events)), encoding="utf-8")
            diag = meter.ScanDiagnostics()
            files = meter.discover_session_files(home, None, None)
            records = meter.calculate_records(meter.load_raw_events(files, diag), self.catalog, diag)
            args = (records, diag, home, self.catalog, "test")
            data = meter.report_payload(*args)
            self.assertAlmostEqual(data["models"][MODEL]["known_cost_usd"], 1.2)
            self.assertEqual(data["total"]["unpriced_requests"], 0)
            for lang in ("en", "zh-TW"):
                self.assertIn(MODEL, meter.text_report(*args, lang))
