"""
tests/test_bgptools_rules.py

bgp.tools usage rules (https://bgp.tools/kb/api): identify the client, download once a day,
no scraping of its HTML pages, and credit bgp.tools where its data is published. No network access.
"""
import glob
import io
import os
import re
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from contextlib import redirect_stdout
from datetime import date, datetime
from unittest import mock

sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from test_forensic_hops import load_forensic  # noqa: E402

load_forensic()  # the real forensic module: another test leaves a stub in sys.modules

import analyze_harvest  # noqa: E402
import globalping_report  # noqa: E402
import globalping_verify  # noqa: E402
import rov_utils  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_TEXT = "asn,name\nAS1,One\n"


def _response(text: str) -> mock.Mock:
    resp = mock.Mock(text=text, content=text.encode())
    resp.raise_for_status.return_value = None
    return resp


def _source(name: str) -> str:
    with open(os.path.join(ROOT, name)) as f:
        return f.read()


class TestDailyCache(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = os.path.join(self.tmp.name, "asns.csv")
        with open(self.path, "w") as f:
            f.write(CSV_TEXT)

    def _stamp(self, after_midnight: float):
        midnight = datetime.combine(date.today(), datetime.min.time()).timestamp()
        os.utime(self.path, (midnight + after_midnight,) * 2)

    def _fetch(self, body: str = CSV_TEXT):
        with mock.patch.object(rov_utils.requests, "get", return_value=_response(body)) as get, \
             redirect_stdout(io.StringIO()):
            df = rov_utils.fetch_csv("http://x", "t", cache_paths=(self.path,), once_a_day=True)
        self.assertEqual(list(df["name"]), ["One"])
        return get

    def test_todays_copy_is_reused(self):
        self._stamp(1)
        self._fetch().assert_not_called()

    def test_yesterdays_copy_is_downloaded_again(self):
        # even one written a minute before midnight: the 06:00 run always refreshes
        self._stamp(-60)
        self._fetch().assert_called_once()

    def test_bad_response_never_replaces_the_good_copy(self):
        for body in ("<html><body>Maintenance</body></html>", "", "asn,name\n"):
            with self.subTest(body=body):
                self._stamp(-60)
                self._fetch(body)                       # falls back to the good copy
                with open(self.path) as f:
                    self.assertEqual(f.read(), CSV_TEXT)
                self._fetch(body).assert_called_once()  # and the next run tries again

    def test_unreadable_copy_from_today_is_downloaded_again(self):
        with open(self.path, "w"):
            pass
        self._fetch().assert_called_once()

    def test_audit_loaders_reuse_todays_bgptools_copies(self):
        for name in ("asns.csv", "rpkirov.csv"):
            with open(os.path.join(self.tmp.name, name), "w") as f:
                f.write(CSV_TEXT)
        urls = []

        def get(url, **kwargs):
            urls.append(url)
            return _response(CSV_TEXT)

        with mock.patch.object(rov_utils.requests, "get", get), \
             mock.patch.object(rov_utils, "DIR_BGPTOOLS_CACHE", self.tmp.name), \
             mock.patch.object(rov_utils, "DIR_APNIC", self.tmp.name), \
             mock.patch.object(rov_utils, "load_rir_countries", lambda: {}), \
             mock.patch.object(rov_utils, "load_bgp_asns", lambda: set()), \
             redirect_stdout(io.StringIO()):
            rov_utils.load_metadata()
            rov_utils.load_security_status()
        self.assertEqual([u for u in urls if "bgp.tools" in u], [])


class TestRovTagFile(unittest.TestCase):
    def test_first_asn_of_the_headerless_file_is_loaded(self):
        # tags/rpkirov.csv has no header row; pandas took the first network as one and dropped it
        body = 'AS399016,Canadian Fiber Optics Corp.\nAS398101,"GoDaddy.com, LLC"\n'
        with tempfile.TemporaryDirectory() as tmp, \
             mock.patch.object(rov_utils.requests, "get", return_value=_response(body)), \
             mock.patch.object(rov_utils, "DIR_BGPTOOLS_CACHE", tmp), \
             mock.patch.object(rov_utils, "DIR_APNIC", tmp), \
             redirect_stdout(io.StringIO()):
            downloaded = rov_utils.load_security_status()[0]
            cached = rov_utils.load_security_status()[0]    # the second call reads today's copy
        self.assertEqual(downloaded, {399016, 398101})
        self.assertEqual(cached, {399016, 398101})


class TestUsageRules(unittest.TestCase):
    def test_no_script_scrapes_bgptools_pages(self):
        offenders = [os.path.basename(p) for p in glob.glob(os.path.join(ROOT, "*.py"))
                     if "bgp.tools/as/" in _source(os.path.basename(p))]
        self.assertEqual(offenders, [])

    def test_requests_to_bgptools_identify_the_project(self):
        call = re.compile(r'requests\.get\((?:URL_ASNS_CSV|URL_ROV_TAGS|f?"https://bgp\.tools)[^)]*\)')
        offenders = [(os.path.basename(p), c) for p in glob.glob(os.path.join(ROOT, "*.py"))
                     for c in call.findall(_source(os.path.basename(p))) if "BGPTOOLS_HEADERS" not in c]
        self.assertEqual(offenders, [])


class TestCreditLoop(unittest.TestCase):
    def test_failed_conversion_adds_no_second_credit(self):
        loop = _source("do_reports")
        loop = loop[loop.index("FILES=reports/*.html"):]
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, "reports"))
            for name, text in (("x.html", "<p>hi</p>"), ("x.md", "old report\n")):
                with open(os.path.join(tmp, "reports", name), "w") as f:
                    f.write(text)
            subprocess.run(["bash", "-c", "pandoc() { return 1; }\n" + loop], cwd=tmp,
                           check=False, capture_output=True)
            with open(os.path.join(tmp, "reports", "x.md")) as f:
                self.assertEqual(f.read(), "old report\n")


class TestCredit(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def _read(self, *parts: str) -> str:
        with open(os.path.join(self.tmp.name, *parts)) as f:
            return f.read()

    def test_converted_reports_are_credited(self):
        self.assertIn(rov_utils.BGPTOOLS_CREDIT, _source("do_reports"))

    def test_other_published_reports_are_credited(self):
        for script, report in (("he_ipv6_analysis.py", "he_ipv6_peering.md"),
                               ("nz_beacon_baseline.py", "nz_beacon_baseline.md")):
            self.assertIn("rov_utils.BGPTOOLS_CREDIT", _source(script), script)
            self.assertIn(rov_utils.BGPTOOLS_CREDIT, _source(os.path.join("reports", report)), report)
        self.assertIn(rov_utils.BGPTOOLS_CREDIT, _source(os.path.join("reports", "nz_unsigned_asns.md")))

    def test_harvest_report_is_credited(self):
        audit = os.path.join(self.tmp.name, "audit.csv")
        with open(audit, "w") as f:
            f.write("asn,name,cc,cone,verdict,decided_by\n")
        with mock.patch.object(rov_utils, "FILE_AUDIT_FINAL", audit), \
             mock.patch.object(analyze_harvest, "FILE_REPORT", os.path.join(self.tmp.name, "h.md")):
            analyze_harvest.write_report({}, Counter(), 0)
        self.assertIn(rov_utils.BGPTOOLS_CREDIT, self._read("h.md"))

    def test_globalping_reports_are_credited(self):
        paths = globalping_verify.Paths(data=self.tmp.name, reports=self.tmp.name)
        globalping_report.write_compare(paths)
        globalping_report.write_coverage(paths, probes=[])
        for name in ("globalping_vs_atlas.md", "globalping_coverage.md"):
            self.assertIn(rov_utils.BGPTOOLS_CREDIT, self._read(name), name)


if __name__ == "__main__":
    unittest.main()
