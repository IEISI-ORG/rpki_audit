"""List a country's networks that originate routes no ROA covers.

For every network of the country in the audit CSV, the prefixes it originates
are read from the RIPE RIS dumps in output/ (all five collectors) and checked
against rpki-client's VRP export (console.rpki-client.org/vrps.json) with the
RFC 6811 rules. A network is RPKI-less when every prefix it originates is
NotFound: no ROA covers any of them. Networks with some unsigned prefixes are
listed separately.

Order: customer cone (transitive closure of data/downstream_graph.json), then
announced IPv4 space, then announced IPv6 space, all descending. The audit's
`cone` column is not used: for NZ it carries phantom cones (Vetta Group 1,854
against 14 in the graph).

Usage: python3 analyze_unsigned_asns.py [--cc NZ] [--min-peers 2]
Output: reports/<cc>_unsigned_asns.md and reports/<cc>_unsigned_asns.csv
"""
import argparse
import csv
import glob
import ipaddress
import json
import logging
import os
import subprocess
import time
from collections import defaultdict
from datetime import datetime, timezone

import requests

import rov_utils

logger = logging.getLogger(__name__)

URL_VRPS = "https://console.rpki-client.org/vrps.json"
FILE_VRPS = "data/rpki/vrps.json"
VRPS_TTL_S = 86400
DIR_RIB = "data/rib"


def fetch_vrps(path: str = FILE_VRPS) -> dict:
    """rpki-client's VRP export, downloaded again when older than a day."""
    if not os.path.exists(path) or time.time() - os.path.getmtime(path) > VRPS_TTL_S:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        logger.info("Downloading %s", URL_VRPS)
        resp = requests.get(URL_VRPS, headers=rov_utils.HEADERS, timeout=300)
        resp.raise_for_status()
        with open(path + ".tmp", "wb") as fh:
            fh.write(resp.content)
        os.replace(path + ".tmp", path)
    with open(path) as fh:
        return json.load(fh)


def build_vrp_index(roas: list) -> dict:
    """{(version, prefixlen, network int): [(asn, maxLength)]}."""
    index = defaultdict(list)
    for r in roas:
        net = ipaddress.ip_network(r["prefix"], strict=False)
        index[(net.version, net.prefixlen, int(net.network_address))].append((int(r["asn"]), int(r["maxLength"])))
    return index


def rpki_state(prefix: str, origin: int, index: dict) -> str:
    """RFC 6811 origin validation: valid, invalid or notfound."""
    net = ipaddress.ip_network(prefix, strict=False)
    bits = net.max_prefixlen
    addr = int(net.network_address)
    covered = False
    for plen in range(net.prefixlen, -1, -1):
        mask = ((1 << bits) - 1) ^ ((1 << (bits - plen)) - 1)
        for asn, maxlen in index.get((net.version, plen, addr & mask), ()):
            covered = True
            if asn == origin and asn != 0 and net.prefixlen <= maxlen:
                return "valid"
    return "invalid" if covered else "notfound"


def extract_origins(asns: set, cc: str) -> str:
    """rrc|peer|prefix|origin lines for the given origins, cached until a dump is newer."""
    dumps = sorted(glob.glob("output/rrc*-bview.gz"))
    out = os.path.join(DIR_RIB, f"{cc.lower()}_origins.txt")
    if os.path.exists(out) and os.path.getmtime(out) > max(os.path.getmtime(d) for d in dumps):
        return out
    os.makedirs(DIR_RIB, exist_ok=True)
    asn_file = out + ".asns"
    with open(asn_file, "w") as fh:
        fh.write("\n".join(str(a) for a in sorted(asns)) + "\n")
    awk = ("NR==FNR{want[$1]=1;next} {n=split($7,p,\" \"); o=p[n]; "
           "if(o in want) print R\"|\"$4\"|\"$6\"|\"o}")
    with open(out + ".tmp", "w") as fh:
        for dump in dumps:  # one collector at a time (CLAUDE.md: no parallel heavy jobs)
            rrc = os.path.basename(dump).split("-")[0]
            logger.info("Reading %s", dump)
            bgp = subprocess.Popen(["bgpdump", "-m", dump], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
            subprocess.run(["awk", "-F|", "-v", f"R={rrc}", awk, asn_file, "-"],
                           stdin=bgp.stdout, stdout=fh, check=True)
            bgp.wait()
    os.replace(out + ".tmp", out)
    os.remove(asn_file)
    return out


def load_origins(path: str, min_peers: int) -> tuple[dict, int]:
    """{origin: {prefix}} for pairs seen by >= min_peers RIS peers; also the dropped pair count."""
    peers = defaultdict(set)
    with open(path) as fh:
        for line in fh:
            rrc, peer, prefix, origin = line.rstrip("\n").split("|")
            peers[(prefix, int(origin))].add((rrc, peer))
    by_origin, dropped = defaultdict(set), 0
    for (prefix, origin), seen in peers.items():
        if len(seen) >= min_peers:
            by_origin[origin].add(prefix)
        else:
            dropped += 1
    return by_origin, dropped


def cone_sizes(asns: set) -> tuple[dict, dict]:
    """Transitive customer closure and direct customer count per ASN."""
    downstream, _ = rov_utils.load_graph(rov_utils.FILE_GRAPH)
    cone, direct = {}, {}
    for asn in asns:
        seen, stack = set(), [asn]
        while stack:
            for c in downstream.get(stack.pop(), []):
                if int(c) not in seen:
                    seen.add(int(c))
                    stack.append(int(c))
        cone[asn], direct[asn] = len(seen), len(downstream.get(asn, []))
    return cone, direct


def summarise(asn: int, prefixes: set, index: dict) -> dict:
    """Per-network prefix counts, RPKI states and announced space."""
    nets = {4: [], 6: []}
    states = defaultdict(int)
    unsigned = {4: [], 6: []}
    for p in prefixes:
        net = ipaddress.ip_network(p, strict=False)
        nets[net.version].append(net)
        st = rpki_state(p, asn, index)
        states[st] += 1
        if st == "notfound":
            unsigned[net.version].append(net)
    v4 = sum(n.num_addresses for n in ipaddress.collapse_addresses(nets[4]))
    v6 = sum(n.num_addresses for n in ipaddress.collapse_addresses(nets[6]))
    u4 = sum(n.num_addresses for n in ipaddress.collapse_addresses(unsigned[4]))
    u6 = sum(n.num_addresses for n in ipaddress.collapse_addresses(unsigned[6]))
    return {
        "v4_prefixes": len(nets[4]), "v6_prefixes": len(nets[6]),
        "v4_slash24": v4 // 256, "v6_slash48": v6 >> 80,
        "unsigned_v4_slash24": u4 // 256, "unsigned_v6_slash48": u6 >> 80,
        "unsigned_v4_prefixes": len(unsigned[4]), "unsigned_v6_prefixes": len(unsigned[6]),
        "valid": states["valid"], "invalid": states["invalid"], "notfound": states["notfound"],
        "shortest_v4": f"/{min(n.prefixlen for n in nets[4])}" if nets[4] else "",
        "shortest_v6": f"/{min(n.prefixlen for n in nets[6])}" if nets[6] else "",
    }


def space(count: int, prefixes: int, unit: str) -> str:
    """Readable space in /24s or /48s: 'none' without prefixes, '< unit' below one unit."""
    if not prefixes:
        return "none"
    return f"{count:,} x {unit}" if count else f"< {unit}"


def write_reports(cc: str, rows: list, meta: dict) -> None:
    """Markdown list for people and a CSV with every routed network."""
    csv_path = f"reports/{cc.lower()}_unsigned_asns.csv"
    fields = ["rank", "status", "asn", "name", "cone", "direct_customers", "v4_slash24", "v6_slash48",
              "v4_prefixes", "v6_prefixes", "shortest_v4", "shortest_v6", "valid", "invalid", "notfound",
              "unsigned_v4_slash24", "unsigned_v6_slash48", "verdict"]
    with open(csv_path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

    none = [r for r in rows if r["status"] == "no ROA"]
    part = [r for r in rows if r["status"] == "partly signed"]
    full = [r for r in rows if r["status"] == "fully signed"]
    sum24 = sum(r["v4_slash24"] for r in none)
    sum48 = sum(r["v6_slash48"] for r in none)
    md = [
        f"# {cc} networks without RPKI ROAs",
        "",
        f"Generated {meta['generated']} by `analyze_unsigned_asns.py --cc {cc}`.",
        "",
        f"- Routes: RIPE RIS dumps from rrc00, rrc14, rrc19, rrc23 and rrc24 ({meta['dumps']}). A prefix counts "
        f"when at least {meta['min_peers']} RIS peers carry it with this origin ({meta['dropped']} pairs seen by fewer were left out).",
        f"- ROAs: rpki-client VRP export, built {meta['vrp_time']} ({meta['vrps']:,} VRPs, five RIR trust anchors).",
        "- Each route is checked with RFC 6811. **No ROA** means every prefix the network originates is NotFound.",
        "- Order: customer cone (all customers below the network in the project's inferred topology), "
        "then announced IPv4 space, then IPv6 space.",
        "- Space is the announced address space with overlaps removed, in IPv4 /24s and IPv6 /48s.",
        "- Verdict is the audit's ROV verdict for the network (whether it filters invalid routes), "
        "which is separate from signing.",
        "",
        "## Summary",
        "",
        f"- {cc} networks in the audit: {meta['total']}",
        f"- Originating routes in RIS: {len(rows)}; not seen originating anything: {meta['total'] - len(rows)}",
        f"- **No ROA: {len(none)}** ({len(none) / max(len(rows), 1):.0%} of routed networks), "
        f"{sum24:,} IPv4 /24s and {sum48:,} IPv6 /48s",
        f"- Partly signed: {len(part)}; fully signed: {len(full)}",
        "",
        "## Networks with no ROA",
        "",
        "| # | ASN | Network | Cone | IPv4 space | IPv6 space | Prefixes (v4/v6) | ROV verdict |",
        "|---:|---|---|---:|---|---|---|---|",
    ]
    for i, r in enumerate(none, 1):
        md.append(f"| {i} | AS{r['asn']} | {r['name']} | {r['cone']} | {space(r['v4_slash24'], r['v4_prefixes'], '/24')} "
                  f"| {space(r['v6_slash48'], r['v6_prefixes'], '/48')} | {r['v4_prefixes']}/{r['v6_prefixes']} "
                  f"| {r['verdict']} |")
    md += [
        "",
        "## Networks with some unsigned prefixes",
        "",
        "Same order. Unsigned space is the NotFound part only.",
        "",
        "| # | ASN | Network | Cone | Unsigned IPv4 | Unsigned IPv6 | Valid / Invalid / NotFound | ROV verdict |",
        "|---:|---|---|---:|---|---|---|---|",
    ]
    for i, r in enumerate(part, 1):
        md.append(f"| {i} | AS{r['asn']} | {r['name']} | {r['cone']} "
                  f"| {space(r['unsigned_v4_slash24'], r['unsigned_v4_prefixes'], '/24')} "
                  f"| {space(r['unsigned_v6_slash48'], r['unsigned_v6_prefixes'], '/48')} "
                  f"| {r['valid']} / {r['invalid']} / {r['notfound']} "
                  f"| {r['verdict']} |")
    md.append("")
    with open(f"reports/{cc.lower()}_unsigned_asns.md", "w") as fh:
        fh.write("\n".join(md))
    logger.info("Wrote %s and reports/%s_unsigned_asns.md", csv_path, cc.lower())


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--cc", default="NZ")
    parser.add_argument("--min-peers", type=int, default=2)
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="[*] %(message)s")
    cc = args.cc.upper()

    audit = rov_utils.load_audit_csv()
    net = audit[audit["cc"] == cc].set_index("asn")
    asns = {int(a) for a in net.index}

    origins, dropped = load_origins(extract_origins(asns, cc), args.min_peers)
    vrps = fetch_vrps()
    index = build_vrp_index(vrps["roas"])
    cone, direct = cone_sizes(asns)

    rows = []
    for asn, prefixes in origins.items():
        r = summarise(asn, prefixes, index)
        r.update(asn=asn, name=net.at[asn, "name"], verdict=net.at[asn, "verdict"],
                 cone=cone[asn], direct_customers=direct[asn])
        if r["valid"] + r["invalid"] == 0:
            r["status"] = "no ROA"
        elif r["notfound"]:
            r["status"] = "partly signed"
        else:
            r["status"] = "fully signed"
        rows.append(r)
    order = {"no ROA": 0, "partly signed": 1, "fully signed": 2}
    rows.sort(key=lambda r: (order[r["status"]], -r["cone"], -r["v4_slash24"], -r["v6_slash48"], r["asn"]))
    for i, r in enumerate(rows, 1):
        r["rank"] = i

    dumps = sorted(glob.glob("output/rrc*-bview.gz"))
    meta = {
        "generated": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "dumps": datetime.fromtimestamp(max(os.path.getmtime(d) for d in dumps), timezone.utc)
                         .strftime("%Y-%m-%d"),
        "vrp_time": vrps["metadata"]["buildtime"], "vrps": len(vrps["roas"]),
        "min_peers": args.min_peers, "dropped": dropped, "total": len(asns),
    }
    write_reports(cc, rows, meta)


if __name__ == "__main__":
    main()
