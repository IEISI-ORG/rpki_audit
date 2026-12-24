"""
tests/test_country_source.py

Country codes come from the RIR delegation file (2026-12-24), with the bgp.tools cc column as fallback.

Before this, they came from iptoasn.com. When the DNS filter blocked it, the loader silently read an
old per-ASN cache and published Kiwibank as a US network. No network access is used.
"""
import io
import os
import tempfile
import time
import unittest
from contextlib import redirect_stdout
from unittest import mock

import rov_utils

DELEGATED = """2|nro|20261224|999|19700101|20261224|+0000
nro|*|asn|*|4|summary
apnic|NZ|asn|4771|1|19960101|assigned|A91
apnic|NZ|asn|141183|1|20200101|assigned|A92
ripencc|de|asn|3320|2|19930101|allocated|B1
apnic|ZZ|asn|64496|16|20000101|assigned|X
iana|ZZ|asn|404381|4199595619|20190101|available|X
apnic|AU|asn|131072|100000|20100101|assigned|HUGE
arin||asn|1000|1|20000101|reserved|X
apnic|NZ|ipv4|1.0.0.0|256|20110101|assigned|A91
"""


def _response(text: str) -> mock.Mock:
    resp = mock.Mock(text=text, content=text.encode())
    resp.raise_for_status.return_value = None
    return resp


def _quietly(fn, *args, **kwargs):
    with redirect_stdout(io.StringIO()):
        return fn(*args, **kwargs)


class TestParseDelegatedAsns(unittest.TestCase):
    def test_keeps_only_assigned_and_allocated_asns(self):
        parsed = rov_utils.parse_delegated_asns(io.StringIO(DELEGATED))
        self.assertEqual(parsed, {4771: "NZ", 141183: "NZ", 3320: "DE", 3321: "DE"})


class TestLoadRirCountries(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.tmp.name, "nro", "nro-delegated-stats")
        floor = mock.patch.object(rov_utils, "NRO_MIN_ASNS", 3)
        floor.start()
        self.addCleanup(floor.stop)
        self.addCleanup(self.tmp.cleanup)

    def _write_cache(self, text: str, age_days: float = 0):
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        with open(self.path, "w") as f:
            f.write(text)
        stamp = time.time() - age_days * 86400
        os.utime(self.path, (stamp, stamp))

    def _load(self, **get):
        with mock.patch.object(rov_utils.requests, "get", **get) as fake:
            return _quietly(rov_utils.load_rir_countries, self.path), fake

    def test_download_is_cached(self):
        countries, _ = self._load(return_value=_response(DELEGATED))
        self.assertEqual(countries[4771], "NZ")
        self.assertTrue(os.path.exists(self.path))

    def test_download_is_not_put_through_charset_detection(self):
        # ftp.ripe.net serves the file as application/octet-stream with no charset, so
        # requests' .text would guess the encoding over all 57 MB, once per access.
        resp = rov_utils.requests.Response()
        resp.status_code = 200
        resp.headers["content-type"] = "application/octet-stream"
        resp._content = DELEGATED.encode()

        def guess(_self):
            raise AssertionError("charset detection ran")

        with mock.patch.object(rov_utils.requests.Response, "apparent_encoding", property(guess)):
            countries, _ = self._load(return_value=resp)
        self.assertEqual(countries[4771], "NZ")
        with open(self.path) as f:
            self.assertEqual(f.read(), DELEGATED)

    def test_fresh_cache_is_not_downloaded_again(self):
        self._write_cache(DELEGATED, age_days=1)
        countries, fake = self._load(return_value=_response(""))
        self.assertEqual(countries[4771], "NZ")
        fake.assert_not_called()

    def test_truncated_download_keeps_the_old_copy(self):
        self._write_cache(DELEGATED, age_days=30)
        countries, _ = self._load(return_value=_response("apnic|US|asn|4771|1|19960101|assigned|A91\n"))
        self.assertEqual(countries[4771], "NZ")
        with open(self.path) as f:
            self.assertEqual(f.read(), DELEGATED)

    def test_failed_download_uses_the_old_copy(self):
        self._write_cache(DELEGATED, age_days=30)
        countries, _ = self._load(side_effect=rov_utils.requests.ConnectionError("refused"))
        self.assertEqual(countries[4771], "NZ")

    def test_failed_download_without_a_copy_is_empty(self):
        countries, _ = self._load(side_effect=rov_utils.requests.ConnectionError("refused"))
        self.assertEqual(countries, {})


class TestAssignCountries(unittest.TestCase):
    def test_rir_wins_then_bgptools_then_unknown(self):
        meta = {asn: {"name": "n", "cc": "XX"} for asn in (1, 2, 3)}
        rov_utils.assign_countries(meta, rir={1: "NZ"}, bgptools_cc={1: "US", 2: "AU"}, routed=set())
        self.assertEqual([meta[a]["cc"] for a in (1, 2, 3)], ["NZ", "AU", "XX"])

    def test_routed_registered_asn_missing_from_bgptools_gets_a_row(self):
        meta = {}
        rov_utils.assign_countries(meta, rir={1: "NZ", 2: "AU"}, bgptools_cc={}, routed={1, 9})
        self.assertEqual(meta, {1: {"name": "Unknown", "cc": "NZ"}})


class TestTopologyMetadata(unittest.TestCase):
    def test_rir_overrides_the_cached_country_in_asn_meta(self):
        # asn_meta.json is built from data/parsed/, which still holds AS141183 as US
        meta = {141183: {"name": "Kiwibank", "cc": "US"}, 64500: {"name": "n", "cc": "AU"}}
        rov_utils.apply_rir_countries(meta, {141183: "NZ"})
        self.assertEqual(meta[141183]["cc"], "NZ")
        self.assertEqual(meta[64500]["cc"], "AU")


class TestLoadMetadata(unittest.TestCase):
    def test_uses_rir_then_bgptools_and_nothing_else(self):
        csv_text = ('asn,name,class,cc\n'
                    'AS141183,Kiwibank Limited,Unknown,US\n'
                    'AS64500,Namibian Example,Unknown,NA\n'
                    'AS64501,No Country,Unknown,\n')
        urls = []

        def fake_get(url, **kwargs):
            urls.append(url)
            return _response(DELEGATED if "nro" in url else csv_text)

        with tempfile.TemporaryDirectory() as tmp, \
             mock.patch.object(rov_utils.requests, "get", fake_get), \
             mock.patch.object(rov_utils, "DIR_BGPTOOLS_CACHE", tmp), \
             mock.patch.object(rov_utils, "FILE_NRO_CACHE", os.path.join(tmp, "nro")), \
             mock.patch.object(rov_utils, "NRO_MIN_ASNS", 3), \
             mock.patch.object(rov_utils, "load_bgp_asns", lambda: set()):
            meta, countries = _quietly(rov_utils.load_metadata)

        self.assertEqual(meta[141183]["cc"], "NZ")
        self.assertEqual(meta[64500]["cc"], "NA")
        self.assertEqual(meta[64501]["cc"], "XX")
        self.assertEqual(countries, {"NZ", "NA"})
        self.assertEqual(urls, [rov_utils.URL_ASNS_CSV, rov_utils.URL_NRO_DELEGATED])


if __name__ == "__main__":
    unittest.main()
