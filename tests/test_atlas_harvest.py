"""
tests/test_atlas_harvest.py

Selection logic of atlas_harvest.py: which third-party Atlas measurements to
download. No network access.
"""
import unittest
import urllib.parse

import atlas_harvest as ah
import rov_utils


def msm(i, desc, status="Stopped"):
    return {"id": i, "description": desc, "status": {"name": status}}


class TestIsOurs(unittest.TestCase):
    def test_own_measurements(self):
        for d in ("RPKI Invalid Trace v4 - AS8657", "RPKI Valid Ping v6 - AS1",
                  "rpki_audit NZ beacon baseline ping cf_invalid v4",
                  "RIS beacon invalid ping (rpki_audit check)"):
            self.assertTrue(ah.is_ours(d), d)

    def test_third_party(self):
        for d in ("RIPE RPKI experiment ICMP beacon test - x", "HE Network Tools Site",
                  "Traceroute measurement to 103.21.244.19", "", None):
            self.assertFalse(ah.is_ours(d), d)


class TestPlan(unittest.TestCase):
    def test_skips_ours_and_downloaded_stopped(self):
        ms = [msm(1, "RPKI Invalid Ping v4 - AS1"), msm(2, "HE Network Tools Site"),
              msm(3, "Traceroute measurement to x"), msm(4, "ROV invalid traceroute", "Ongoing")]
        plan = ah.plan_downloads(ms, have={2, 4})
        self.assertEqual([(m["id"], window) for m, window in plan], [(3, False), (4, True)])

    def test_ongoing_always_refetched_with_window(self):
        plan = ah.plan_downloads([msm(9, "daily trace", "Ongoing")], have={9})
        self.assertEqual([(m["id"], w) for m, w in plan], [(9, True)])

    def test_failed_measurements_skipped(self):
        plan = ah.plan_downloads([msm(5, "x", "Failed"), msm(6, "y", "No suitable probes")], have=set())
        self.assertEqual(plan, [])


    def test_daily_limit_new_measurements_first(self):
        self.assertEqual(ah.MAX_PER_RUN, 500)
        ms = [msm(1, "a", "Ongoing")] + [msm(i, "b") for i in range(2, 8)]
        plan = ah.plan_downloads(ms, have=set(), limit=3)
        self.assertEqual([m["id"] for m, _ in plan], [2, 3, 4])

    def test_skipped_measurements_not_retried(self):
        plan = ah.plan_downloads([msm(1, "a"), msm(2, "b")], have=set(), skip={1})
        self.assertEqual([m["id"] for m, _ in plan], [2])


class TestFinalIds(unittest.TestCase):
    """What never needs fetching again, read from index.json."""

    def test_fetch_made_while_ongoing_is_not_final(self):
        index = {"1": {"results": 5, "windowed": True}, "2": {"results": 0, "windowed": False},
                 "3": {"results": 7}, "4": {"results": None, "skipped": "too big"}}
        self.assertEqual(ah.final_ids(index), {2, 3})

    def test_measurement_that_stopped_since_is_fetched_once_more(self):
        have = ah.final_ids({"8": {"results": 40, "windowed": True}})
        plan = ah.plan_downloads([msm(8, "daily trace", "Stopped")], have)
        self.assertEqual([(m["id"], w) for m, w in plan], [(8, False)])


class TestResultsUrl(unittest.TestCase):
    """Atlas rejects a result request covering 7 days or more (HTTP 400, seen 2026-12)."""

    NOW = 1_800_000_000
    DAY = 86_400

    def query(self, m, windowed):
        parts = urllib.parse.urlsplit(ah.results_url(m, windowed, now=self.NOW))
        self.assertTrue(parts.path.endswith(f"/measurements/{m['id']}/results/"))
        return {k: int(v[0]) for k, v in urllib.parse.parse_qs(parts.query).items() if k != "format"}

    def test_ongoing_asks_for_less_than_seven_days(self):
        q = self.query({"id": 1, "start_time": self.NOW - 400 * self.DAY, "stop_time": None}, True)
        self.assertEqual(set(q), {"start"})
        self.assertLess(self.NOW - q["start"], 7 * self.DAY)
        # analyze_harvest counts the last ATLAS_TTL_DAYS and each fetch replaces the file
        self.assertGreaterEqual(self.NOW - q["start"], rov_utils.ATLAS_TTL_DAYS * self.DAY - 2 * 3600)

    def test_stopped_long_measurement_asks_for_its_last_days(self):
        stop = self.NOW - 100 * self.DAY
        q = self.query({"id": 2, "start_time": stop - 30 * self.DAY, "stop_time": stop}, False)
        self.assertEqual(q["stop"], stop)
        self.assertLess(q["stop"] - q["start"], 7 * self.DAY)

    def test_stopped_without_stop_time_ends_at_the_status_change(self):
        """msm 66032611 (2026-12-22): status "Stopped", stop_time null."""
        end = self.NOW - 500 * self.DAY
        m = {"id": 4, "start_time": end - 90 * self.DAY, "stop_time": None,
             "status": {"name": "Forced to Stop", "when": end}}
        q = self.query(m, False)
        self.assertEqual(q["stop"], end)
        self.assertLess(q["stop"] - q["start"], 7 * self.DAY)

    def test_stopped_short_measurement_is_fetched_whole(self):
        for stop_time in (self.NOW - self.DAY + 60, None):
            m = {"id": 3, "start_time": self.NOW - self.DAY, "stop_time": stop_time}
            self.assertEqual(self.query(m, False), {})


class TestReadCapped(unittest.TestCase):
    """2026-10-15: one-off measurement 185673939 (1 probe) returned ~4.3 GB, read whole into memory."""

    def test_under_cap(self):
        self.assertEqual(ah.read_capped([b"[1,", b"2]"], cap=10), b"[1,2]")

    def test_over_cap_raises(self):
        with self.assertRaises(ah.ResponseTooLarge):
            ah.read_capped(iter([b"x" * 6, b"y" * 6]), cap=10)

    def test_default_cap(self):
        self.assertEqual(ah.MAX_RESPONSE_BYTES, 100_000_000)


if __name__ == "__main__":
    unittest.main()
