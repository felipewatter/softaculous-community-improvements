import itertools
import json
import subprocess
import sys
import unittest
from pathlib import Path

import diagnostics as d

HERE = Path(__file__).resolve().parent


def cli(data):
    return subprocess.run([sys.executable, str(HERE / "diagnostics.py")],
                          input=data, capture_output=True, check=False)


class OfflineTests(unittest.TestCase):
    def setUp(self):
        self.raw = (HERE / "example.json").read_bytes()
        self.doc = json.loads(self.raw)
        self.site = self.doc["sites"][0]

    def test_cli(self):
        run = cli(self.raw)
        self.assertEqual(run.returncode, 0)
        self.assertEqual(json.loads(run.stdout), d.analyze(self.doc))

    def test_php_redirect_and_mismatch(self):
        state = d.php_status(self.site["php"])
        self.assertEqual(state, dict(status="mismatch", missing=["http"], redirected=True))

    def test_redirect_cannot_prove_match(self):
        self.site["php"]["https"] = "8.3.1"
        self.assertEqual(d.php_status(self.site["php"])["status"], "incomplete")

    def test_patch_levels(self):
        self.assertEqual(d.php_status(self.doc["sites"][1]["php"])["status"], "match")

    def test_evidence(self):
        copy = self.site["copy"]
        self.assertEqual(d.evidence(copy)["status"], "listed")
        copy["integrity"] = True
        self.assertEqual(d.evidence(copy)["status"], "integrity")
        copy["restore"] = True
        self.assertEqual(d.evidence(copy)["status"], "restore")
        copy["listed"] = False
        self.assertEqual(d.evidence(copy), dict(status="review", failed=["listed"]))

    def test_all_evidence_combinations(self):
        for flags in itertools.product((None, True, False), repeat=4):
            result = d.evidence(dict(zip(("recorded","listed","integrity","restore"), flags)))
            self.assertEqual(result["status"] == "restore", flags[-1] is True and False not in flags)
            self.assertEqual(result["status"] == "review", False in flags)

    def test_health(self):
        for before, after, status in [(True, False, "regression"), (False, False, "already_unavailable"),
                                      (None, False, "unavailable_no_baseline"), (True, None, "unknown"),
                                      (False, True, "available")]:
            self.assertEqual(d.availability(dict(before=before, after=after)), status)

    def test_reserve_and_window(self):
        self.assertEqual(d.analyze(self.doc)["preview"][1]["defer"], ["time", "space"])

    def test_skip_then_exact_fit(self):
        result = d.preview([(1, 6, 2), (2, 1, 9), (3, 5, 5)], 5, 8, 3)
        self.assertEqual(result[0]["defer"], ["time"])
        self.assertEqual(result[1]["defer"], ["space"])
        self.assertEqual(result[2]["start_min"], 0)

    def test_no_overcommit(self):
        for minutes, free in itertools.product(range(10), repeat=2):
            jobs = [(1, 3, 3), (2, 2, 5), (3, 1, 1)]
            time = space = 0
            for row, (_, duration, size) in zip(d.preview(jobs, minutes, free, 2), jobs):
                if not row["defer"]:
                    self.assertEqual(row["start_min"], time)
                    time += duration
                    space += size
            self.assertLessEqual(time, minutes)
            self.assertLessEqual(space, max(0, free - 2))

    def test_trends(self):
        for samples, value in [([], "insufficient"), ([0,0,0,1], "no_baseline"),
                               ([1,2,50,4], "spike"), ([2,2,2,3], "below_spike_threshold")]:
            self.assertEqual(d.trend(samples), value)

    def test_counts(self):
        result = d.analyze(self.doc)
        self.assertEqual(result["known_pending"], dict(core=1, plugins=4, themes=1))
        self.assertEqual(result["sites_missing_counts"]["themes"], 1)

    def test_event_replay(self):
        self.assertEqual(len(d.analyze(self.doc)["events"]), 2)
        self.doc["events"][1]["site"] = 2
        self.assertRaises(ValueError, d.analyze, self.doc)

    def test_orphan_event(self):
        self.doc["events"][0]["site"] = 3
        self.assertRaises(ValueError, d.analyze, self.doc)

    def test_duplicate_site(self):
        self.doc["sites"].append(self.site)
        self.assertRaises(ValueError, d.analyze, self.doc)

    def test_invalid_numbers(self):
        for n in (-1, True, 1.5, "3", 10**13):
            self.site["pending"]["core"] = n
            self.assertRaises(ValueError, d.analyze, self.doc)

    def test_reject_unexpected_data_without_echo(self):
        self.site["unexpected"] = "private-value"
        for raw in (json.dumps(self.doc).encode(), b'{"schema":1,"schema":1}', b'\xff', b'[',
                    b" " * 2000001):
            result = cli(raw)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, b"")
            self.assertNotIn(b"private-value", result.stderr)
            self.assertNotIn(b"Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
