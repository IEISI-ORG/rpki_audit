# CLAUDE.md

This file provides guidance for AI assistants working on the **Global ROV Audit & Triangulation Tool**.

## Project Overview
A high-performance toolkit for auditing global RPKI adoption (ROV and ROA) using "Valley-Free" BGP dependency analysis to measure "Herd Immunity" and detect security regressions.

## Core Architecture
- **Go 1.20+**: Performance-intensive MRT parsing and Customer Cone calculation.
- **Python 3.10+**: Multi-source data triangulation, forensic automation, and reporting.
- **Forensics**: Active data-plane verification via **RIPE Atlas** probes in downstream customer cones.

## Building and Running
- **Compile Go**: `make build` (Generates `bgp-extractor`, `cone-calculator`, `fetch-roa`).
- **Data Pipeline**: `bash do_data_gathering` (Full sync: Topology -> ROA -> Timeseries -> Packing).
- **Report Suite**: `bash do_reports` (Generates all HTML/Markdown reports in `reports/`).
- **Policy Check**: `python3 tests/test_policy_integrity.py` (Verify Tier 1 gravity and classification).
- **Forensic Test**: `python3 verify_forensic_smart.py <ASN>` (Customer-cone perspective test).
- **Forensic Batch**: `python3 batch_verify_smart_v4.py` (Re-verify stale/high-priority targets).
- **Globalping shadow run**: `python3 globalping_verify.py` (`--dry-run`, `--compare`, `--coverage`; not used in verdicts).

### Heavy jobs: one at a time, with a memory cap
`lab` has 30 GiB RAM and 30 GiB swap. On 2026-10-15 parallel jobs from this repo filled both and the hardware watchdog
reset the host (see `~/sysadm/2026-10-15-lab-watchdog-reset-memory-exhaustion.md`). On 2026-12-23 an uncapped scratch
script did it again, after expanding every block in `nro-delegated-stats`, `available` and `reserved` included, into a
dict of 2^32 entries (`~/sysadm/2026-12-23-lab-post-reboot-check.md`).
- Since 2026-12-24 `user-1000.slice` (login shells, Claude sessions, `systemd-run --user`) and
  `system.slice/cron.service` (all cron jobs) are each limited to 20 GiB plus 4 GiB swap (read from the cgroup files).
  The two limits are separate, so a session job and a cron job can still exhaust the host together.
- **Cap scratch scripts too**, not only the big jobs below: `-p MemoryMax=4G -p MemorySwapMax=512M`. When reading
  `nro-delegated-stats`, keep only `assigned` and `allocated` rows.
- **Never run big jobs in parallel.** Big = the five `bgpdump | bgp-extractor` extractions, `cone-calculator`,
  `run_audit`/`rov_no_scrape_v22.analyze()` (and scratch wrappers such as `run_audit_graph.py`), `do_data_gathering`,
  `caida_crosscheck.py`. Run the extractors one collector after another, and never start an audit while an extractor or
  another audit is running.
- **Cap every big job**: `systemd-run --user --scope -p MemoryMax=16G -p MemorySwapMax=2G python3 ...` (or `ulimit -v`).
  Don't set `MemoryHigh`: on 2026-12-23 it throttled the job instead of letting it be killed.
  Measure with `/usr/bin/time -v` and note the peak RSS in the plan file. `build_topology_from_go.py` peaks at ~1.1 GiB;
  a full audit on the step-2 graph reached ~15 GiB.
- **Do not abandon a background job.** If a wait loop times out, keep waiting with `Monitor` or kill the job. The
  07:33 audit on 2026-10-15 was left running after its wait loop expired and was the likely runaway.
- Check headroom before starting: `free -g` should show at least 20 GiB available and 0 swap used.

## BGP Topology Semantics (READ THIS BEFORE TOUCHING TOPOLOGY CODE)

### AS-Path Direction in RIPE RIS TABLE_DUMP2 Dumps
A path is written `[PEER_0, PEER_1, ..., ORIGIN_N]` where:
- `PEER_0` is the AS **nearest to the route collector** (observer / peer of the collector)
- `ORIGIN_N` is the AS that **originated the prefix** (rightmost = origin)

| Direction  | Data-plane traffic | Route announcements |
|---|---|---|
| LEFT → RIGHT | flows toward the origin/destination | ← flows outward from origin |
| RIGHT | upstream / provider direction | source of the announcement |
| LEFT  | downstream / customer direction | destination of the announcement |

### For any ASN X at position i in path [P0…Pn]:

- **Left neighbor** `path[i-1]` = toward the collector = **data-plane downstream** (X's customer or X's peer at the peak).  
  ⚠️ Do NOT call this "upstream" — that is the opposite of standard BGP convention.
- **Right neighbor** `path[i+1]` = toward the origin = **data-plane upstream** (X's provider or X's peer at the peak).  
  ⚠️ Do NOT call this "downstream".

### Gao-Rexford Valley-Free Constraint
A valid BGP path must have the shape (no valley allowed):

```
(customer→provider)* → (peer↔peer)? → (provider→customer)*
```

Once a path goes **downhill** (provider → customer), it can **never go uphill again**.  
A "valley" = downhill segment followed by an uphill segment = routing policy violation.

Tier 1s appear near the **peak** (center) of valley-free paths.  
Stubs appear at the **edges** (leftmost = near collector, rightmost = origin).

### Topology Inference Rules (degree rules: cone-calculator.go, and the fallback in build_topology_from_go.py)
Since 2026-10-15 `build_topology_from_go.py` infers providers from paths first (see **Path
inference** under Multi-Collector below). The rules here only give providers to ASes the path
inference leaves without one. `cone-calculator.go` still applies them directly.
Applied in this priority order:

1. **Non-transit ASNs** (RIRs, root servers, IXP ASNs listed in `isNonTransit`/`IS_NON_TRANSIT`) → skip (no cone relationship)
2. **Tier 1 ↔ non-Tier-1** → Tier 1 is **always** the provider (bypasses degree-ratio check entirely)
3. **Tier 1 ↔ Tier 1** → peering link, drop (no cone relationship)
4. `degree(A) > 4 × degree(B)` → A is provider of B
5. `degree(B) > 4 × degree(A)` → B is provider of A
6. Otherwise → peering link, drop

**The 4× ratio threshold is STRICT `>`** — exactly 4× counts as peering.

### Degree Semantics for Provider Inference
The "degree" used in the ratio check is the **total unique neighbor count** in the undirected adjacency graph built from `relationships.csv`.  It is NOT the left-count or right-count — those are recorded but not used for provider inference (future improvement: using `right_count ≈ 0` as a Tier-1 signal).

### Per-link rule and the CAIDA cross-check
`build_topology_from_go.infer_link(as1, as2, degrees, link_regions)` is the single implementation
of rules 1–6 above and returns `(provider, customer, rule)`. `build_graph()` applies it plus the
export-evidence rules and the path inference (see Multi-Collector below); `build_topology()` and
`caida_crosscheck.py` both call it.
`caida_crosscheck.py` labels every observed link with that rule (or `pruned`) and compares it with
CAIDA's monthly AS relationships and customer cones (`data/caida/`), writing
`reports/caida_crosscheck.md`. First run (2026-10-14, CAIDA 20261001): `ratio_4x` links agree with
CAIDA 88%; `ratio_8x` 18%; `tier1` 75% (21% are CAIDA peerings); 67% of links dropped as `peer`
are CAIDA transit; phantom pruning wipes whole providers (Angola Cables, EdgeUno). `TIER_1_ASNS`
had 9 ASes outside CAIDA's inferred clique; on 2026-10-14 it was set to the 18 ASes that form a
complete mesh of observed links with no provider per CAIDA (`TESTED_TIER1` in
`tests/test_gao_rexford.py` pins it; change it only with new evidence). Corroboration: six of them publish AS0
ASPA records (no providers): 174, 1299, 3257, 3320, 6830, 7018 (checked 2026-10-15). CAIDA is used as a second
opinion to test, not as ground truth. Remaining fixes are listed in TODO.md.
`caida_export_test.py` tests CAIDA's labels (and signed ASPA) against observed exports in RIS
paths, per address family (`reports/caida_vs_project.md`, 2026-10-14): CAIDA p2c labels are
confirmed 98–99%; its p2p labels hold except Hurricane Electric over IPv6, where HE passes its
peers' routes upward (it sends its full IPv6 table to peers). `bgp-extractor` mixes IPv4 and IPv6
paths, which inflates HE's cone (TODO).
`he_ipv6_analysis.py` measures that policy at scale from `exports.csv`/`triples.csv` (no new extraction;
`reports/he_ipv6_peering.md`, 2026-10-16): HE is mid-path in 35.2% of IPv6 RIS paths (IPv4 15.2%), passes
4,670 of 4,672 CAIDA peers' IPv6 routes to non-customers (IPv4: 5 of 7,512), and >= 50% of the RIS IPv6
paths toward 2,976 ASes run through it, 1,397 of them its IPv4 peers (inbound to them: RIS shows how routes
toward a network run, not what it installs). 24 of those peers publish ASPA without HE, so a validating
network receiving their routes from HE as a peer or customer drops them (HE's customers get Unknown). The
audit's graph and dirty-feed logic are IPv4 only for HE (`EVIDENCE_REQUIRED_ASNS`), so HE's filtered IPv6
feed to its peers (operator knowledge: full table to peers) is not credited.

### Tests
- `tests/test_gao_rexford.py` — Unit + integration tests for all of the above rules.  Run on every topology-related change.
- `tests/test_policy_integrity.py` — Tier 1 cone gravity + verdict classification.

## Multi-Collector Topology Pipeline

### Why multiple collectors?

RIPE RIS collectors sit inside IXPs and peer with ASNs over the IXP fabric. IXP route
servers strip their own ASN from AS paths (RFC 7947), so a route exchanged at AMS-IX
looks indistinguishable from a transit route in the dump. The degree-ratio heuristic
then misclassifies IXP peers as provider→customer relationships ("IXP phantom cones").

**The fix:** use collectors at geographically diverse IXPs. A real T1→stub transit link
appears in dumps from Singapore, Uruguay, and Frankfurt simultaneously. An AMS-IX
phantom only appears in European-biased collectors.

### Collectors (`rov_utils.RRC_COLLECTORS`)
| RRC | Location | IXP | Region |
|---|---|---|---|
| rrc00 | Amsterdam | RIPE-NCC Multihop | EU |
| rrc14 | Palo Alto | PAIX | NA |
| rrc19 | Johannesburg | NAP Africa JB | AF |
| rrc23 | Singapore | Equinix SG | APAC |
| rrc24 | Montevideo | LACNIC Multihop | AMER |

### Consensus rules (`rov_utils.RRC_CONFIRM_REGIONS = 2`)
- Link seen in ≥2 distinct regions → confirmed transit → use `PROVIDER_RATIO` (4×)
- Link seen in only 1 region → suspect IXP peering → never transit by ratio (rule `single_region`, dropped).
  The old 8× rule (`ratio_8x`) was removed 2026-10-14: it agreed with CAIDA 18% of the time, and
  dropping it lifted provider precision against signed ASPA from 69.7% to 83.7%. It also created
  most of the IXP phantoms: without it, pruning removes ~300 links and no longer wipes out real
  providers (Angola Cables, EdgeUno, Durand). Details under the CAIDA topology item in TODO.md.
- Tier-1 override is always applied regardless of collector count
- **Export evidence** (since 2026-10-14). `bgp-extractor` also writes `exports.csv`: per (X, C, AF),
  the paths where X passed C's route on to another AS (`Beyond`) and where that AS was a Tier 1 and
  X wasn't (`ToTier1`; by valley-free routing C is X's customer, or it's a leak).
  `build_topology_from_go.build_graph()` uses it after `infer_link`:
  - **restored**: a dropped `single_region`/`peer` link becomes p2c when Tier 1 exports show one
    direction only and the provider has the larger degree. Every non-Tier-1 edge then points up
    the degree order and nothing enters a Tier 1, so the graph stays loop-free (94% CAIDA-same).
  - **pruned**: a non-Tier-1 provider's link that is never passed beyond the collector end of a
    path. This per-link test replaced `_prune_ixp_phantoms` (which now only runs when no
    `exports.csv` exists). 57% of the links it removes are links CAIDA has the other way round.
  - **evidence_required**: a provider in `rov_utils.EVIDENCE_REQUIRED_ASNS` (HE AS6939) keeps a
    customer only with an IPv4 Tier 1 export. HE passes its peers' routes upward in IPv6 only.
  - Result: provider precision vs signed ASPA 83.7% → 89.7%, recall 53.2% → 54.4% (CAIDA:
    90.2% / 63.7%). Go test: `go test bgp-extractor.go bgp-extractor_test.go constants.go`;
    Python: `tests/test_topology_evidence.py`. `cone-calculator.go` (rrc00 only) does none of this.
- **Path inference** (since 2026-10-15, AS Rank style). `bgp-extractor` also writes `triples.csv`
  (`AF,Y,X,C`: X passed the route it learned from C on to Y, every path position, distinct).
  `build_graph(..., triples)` runs `infer_top_down`. X provides C when X passed C's route to one
  of X's known providers or to a Tier 1 (a Tier 1 is never a customer, so it is X's provider or
  peer; valley-free routing exports only customer routes up and across). ASes are ranked (Tier 1s,
  then transit degree, degree, ASN). Pass 0 visits them top-down and accepts only C ranked below X,
  so X's providers are known when X is visited and the graph is loop-free by construction. Later
  passes repeat until nothing changes and also accept C ranked above X when C's transit degree is
  at most `rov_utils.PATH_UP_RANK_MAX_RATIO` (2) times X's; every edge after pass 0 is
  loop-checked. This catches a provider that RIS sees less of than its customer (One NZ AS9500 →
  AS4768). Tier 1s and non-transit ASes are never customers; `EVIDENCE_REQUIRED_ASNS` count IPv4
  triples only. This replaces the Tier 1 override and the degree ratio.
  - Rules on the 11 Oct dumps: `path` 158,311 links (92% CAIDA-same, 0.3% CAIDA peering); the
    step-2 `ratio_4x` / `restored` labels kept only for an AS with no `path` provider, when the
    provider ranks above it and no loop forms (1,726 links, 70% CAIDA-same); `tier1` kept when the
    customer is a stub, i.e. never seen mid-path (AS Rank step 9; 1,245 links, 97% CAIDA-same; a
    stub has no customers, so no cone nests); `ratio_stub` (item 4, 2026-10-16): a `ratio_4x` link to
    a stub without path evidence, kept when >= 3 of the 5 collector regions see it
    (`rov_utils.STUB_RATIO_MIN_REGIONS`; 2,969 links, signed ASPA 132 confirmed / 7 denied, CAIDA 82.5%
    same; links seen in exactly 2 regions: ASPA 33 / 87, 43% CAIDA peering, not kept; notes in
    `plan/item4_ratio_stub_notes.md`); every other former p2c link is `unconfirmed` (7,585).
  - **IXP ASNs are never providers** (item 2, 2026-10-16): `analyze_harvest.py` saves its IXP ASN list
    (two signals, see Public measurements) to `data/atlas/ixp_asns.json` (`rov_utils.FILE_IXP_ASNS`);
    `build_graph(..., never_providers)` labels any link one of them would provide `ixp_asn` and
    `infer_top_down` skips them. No file → empty set and a warning. On 2026-10-16: 60 ASNs, no link
    changed (26 are NON_TRANSIT, the other 34 had no customers); it guards later data.
- **IPv6 graph** (2026-10-16, Terry: separate IPv6 columns). `build_topology()` also writes
  `data/downstream_graph_v6.json` (`rov_utils.FILE_GRAPH_V6`): `build_graph` on the AF=6 rows of `exports.csv`
  (`load_exports_v6`: adjacency, regions, IPv6 evidence bits) and `triples.csv` (`load_triples(af=6)`), with
  `evidence_required=frozenset()` because HE gives its peers IPv6 transit (`reports/he_ipv6_peering.md`).
  11 Oct dumps: 38,311 ASes, 66,908 p2c links, HE 5,136 IPv6 customers (main graph 1,999); signed ASPA on
  IPv6 ASes 94.7% / 55.5% (main graph 94.9% / 60.0%). The main graph is unchanged (still mixed families,
  HE IPv4-only). The audit judges each network a second time with its IPv6 providers through the same
  pipeline (`rov_utils.audit_verdict`): `v6_verdict`, `v6_dirty_feeds`, `v6_total_feeds`, blank outside the
  IPv6 graph. Filtering status is per AS (Atlas tests are IPv4; router ROV policy covers both families).
  First run: 37,913 IPv6 verdicts; 1,726 SECURE-class in IPv6 only, 564 of them with HE as an IPv6-only
  provider; 148 worse in IPv6. Build 32 s / 1.33 GiB with both graphs; audit 8.5 min / 5.2 GiB.
  The country reports (`analyze_country_deep_dive_v2.py`) show an IPv6 summary over the networks seen in
  IPv6, an IPv6 verdict column in the top-20 table and an "IPv6 DIFFERENCES" section (class changes).
  - Result vs step 2: ASPA precision 90.0% → 94.5%, recall 54.3% → 59.9% (CAIDA 90.2 / 63.7);
    CAIDA agreement 89.5% → 92.1%. Direct customer counts are close to CAIDA's (Lumen 6,179 vs
    6,508; NTT 1,374 vs 1,444; HE 1,999 vs 2,255; Spark 44 vs 46; REANNZ 32 vs 33).
  - Rejected in the harness: the degree ratio as a general fallback (precision 91%), IPv4 triples
    only (10,665 ASes without a provider), no rank order and no loop check (loops of 1,808 ASes),
    up-rank edges without the ratio cap (recall 61.4 but NZ cones of ~20,000).
  - No `triples.csv` (old binary) → step-2 behaviour (degree rules + export evidence).
- **Cone sizes**: our graph cone is the transitive closure of p2c links. CAIDA's published ppdc cone
  counts only customers seen below the provider in paths, so it is far smaller than a closure (DT:
  closure of CAIDA's own labels 59,652, ppdc 4,312). Compare against the closure;
  `caida_crosscheck.py` reports both.

### Valley-free and why it cannot detect this
A path `[AS48362, AS57344, origin]` is genuinely valley-free (downhill all the way).
The valley-free constraint catches **shape** violations, not **semantic** ones.
It cannot tell whether the descent was via a paying transit relationship or free IXP
peering — both produce identical AS paths after the route server strips its ASN.

## Known Data Quality Issue: IXP Phantom Cone Inflation

The degree-ratio heuristic in `build_topology_from_go.py` (and `cone-calculator.go`) **over-counts cone sizes for IXP participants**. A network that peers with hundreds of networks via an IXP route server acquires an inflated degree count, causing the 4× ratio rule to misclassify IXP peers as provider→customer relationships.

**Symptom**: Small networks (hosting companies, hobbyist ASNs, municipal utilities) appear with cone sizes of 10,000–60,000 in the audit results.

**Detection**: `rov_utils.cone_quality(asn, downstream, providers_of)` returns `excl_pct` — the % of direct customers with ≤ 2 total providers. Legitimate transit has captive customers (high `excl_pct`); IXP phantoms have peers with 10–20 providers each (low `excl_pct`).

**Mitigation**: All report scripts must filter using `excl_pct >= rov_utils.CONE_QUALITY_THRESHOLD` (5%) for non-Tier-1 networks. The `analyze_herd_immunity_v2.py` script does this. **Tier 1s are exempt** — their Tier 2 customers legitimately multi-home.

**Partly fixed 2026-10-14/15**: the `ratio_8x` rule is gone, phantom links are pruned per link from
`exports.csv` evidence, and providers come from path inference (Multi-Collector section). The
`excl_pct` filter still applies to the audit's `cone` column, which comes from `cone-calculator.go`. Older idea: use the `Left_Count`/`Right_Count` columns from `output/asn_stats.csv` (produced by `bgp-extractor`) during topology building to detect IXP participants and demote those links to peering rather than provider→customer.

## Country by ASN (since 2026-12-24)

`load_metadata()` takes each network's country from the RIRs' combined delegation file (NRO,
`rov_utils.load_rir_countries()`, 7-day cache in `data/nro/`), then bgp.tools' `cc` column, else `XX`.
`build_topology_from_go.py` applies the same file to `asn_meta.json`. The code is not only a label: it picks the
economy whose APNIC time series a network is judged on (`x={cc}{asn}`), so changing source means re-fetching
`data/apnic/timeseries/` for the networks that move (the cache is keyed by ASN alone).
- Keep only `assigned`/`allocated` rows. `available` blocks hold 4.2 billion ASNs (the 23 Dec crash).
- Read `cc` with `keep_default_na=False`: Namibia is `NA`.
- iptoasn.com was the source until a DNS blocklist added on 2026-12-12 blocked it
  (`docs/iptoasn_blocklist_check.md`). The loader then read an old per-ASN cache without failing, and the 13 and
  20 Dec snapshots carry wrong countries. `data/atlas/ip2asn/` (IP-to-ASN) is still the 15 Oct copy from iptoasn.

## APNIC Timeseries Data Quality

### Minimum sample size (`rov_utils.APNIC_MIN_SAMPLES = 30`, `APNIC_REGRESSION_CURRENT_MIN_SAMPLES = 100`)
The APNIC ROV measurement API returns per-day rows with multiple rolling windows:
`'7'`, `'14'`, `'28'`, `'112'` days. Each window has `seen`, `filtered`, and
`filter_rate = seen / (seen + filtered)`.

**A 7-day window can have as few as 2–6 total observations** for sparse networks (e.g.
Telstra International AS4637 had `seen=2, filtered=4` → 6 samples → 33% "rate" that is
pure noise). `_fetch_apnic_ts_rates()` now uses **adaptive window selection**: it picks
the shortest window where `seen + filtered >= APNIC_MIN_SAMPLES`, falling back through
14 → 28 → 112 days. Data points with no window meeting the threshold are stored with
`rate = None` and excluded from all statistics.

Cache format is now `[[date, rate, samples, window_days], ...]` (dated, since
2026-10-11). Two undated legacy formats, `[[rate, samples], ...]` and `[float, ...]`,
are accepted until their 7-day TTL expires, except for countries listed in
`APNIC_EXCLUDED_WINDOWS`, which are re-fetched at once because an undated series
cannot be masked. Statistics live in the pure function `_ts_stats(raw, cc)`
(tests: `tests/test_apnic_timeseries.py`).

`APNIC_REGRESSION_CURRENT_MIN_SAMPLES = 100` is a separate, stricter threshold used
only when determining `current_for_regression` in `sync_apnic_timeseries()`. Large
transit ASNs can have weeks where APNIC ad impressions drop to 30-50/day (barely above
the 30-sample floor), producing 0% rates that are noise not signal. The regression check
requires `n >= 100` for the most recent data point (within 30 days); if no such point
exists, the regression flag is skipped rather than trusting a marginal reading.

### APNIC measures user-visible filtering, not ASN-level ROV policy
`filter_rate` reflects whether end-users in that ASN could reach the RPKI-invalid
beacon — it **cannot distinguish** between:
- **Direct filtering**: the ASN itself drops invalid routes (the ASN has ROV policy)
- **Inherited filtering**: the ASN's upstream drops invalid routes, protecting the ASN's users without the ASN doing anything

A network that is purely passively behind a filtering upstream will show a high
`filter_rate`. If that upstream changes routing, the score collapses to 0% even though
the ASN's own policy never changed. This is the most common cause of `current=0%,
hist_max=100%` patterns in the regression data — inherited filtering was lost, not a
genuine ROV policy rollback.

**Implication**: "ACTIVE LOCAL ROV" verdicts based solely on APNIC data cannot confirm
the ASN itself is filtering. For herd immunity (are users protected?) this is fine; for
per-ASN policy auditing, Atlas forensics provide stronger evidence.

### Regression detection uses a 1-year lookback
`sync_apnic_timeseries()` computes `historical_max = max(rates[-365:])`, **not**
`max(rates)` over all time. 6 years of daily data includes 2019–2020 measurement noise
spikes that never reflected real ROV deployment. Using the all-time max falsely flagged
2,803 networks as REGRESSED (including AT&T, whose stable 55–58% current score had an
all-time spike to 100% from early-era noise).

A genuine regression is: **was consistently enforcing ROV in the past 12 months, and
the current score has dropped by > 30 points**.

### Excluded measurement windows (`APNIC_EXCLUDED_WINDOWS`)
The APNIC Labs test window of **5–18 Aug 2026** lifted readings for non-filtering NZ
and AU networks. Left in, it would flag them REGRESSED (current vs 1-year max) until
Aug 2027. Each entry is `(first_day, last_day, {country codes}, reason)`. A daily point is
dropped from all statistics when its **rolling window** `[date - window_days + 1, date]`
overlaps the range. So the 7-day reading for 22 Aug is dropped too, and for sparse
networks on the 112-day window the effect lasts into December. Only the listed
countries are masked.

## ROVista: removed (2026-11-28)

ROVista (rovista.netsecurelab.org, an IP-ID side channel) was taken out of the verdicts on 2026-10-14
(its 100% readings matched on-path Atlas results for 6 of 34 ASes; APNIC 73 of 74) and removed from the
pipeline on 2026-11-28 under Terry's 30-day rule: its newest measurement was 2026-10-09. The sync, the
`rovista_score` column, the DISPUTED verdict and its Atlas queue tier are gone. Measurement evidence is
APNIC alone (`rov_utils.verdict_evidence`: `>= 95` filtering, `< 30` not). The last cached overview stays
in `data/rovista/` (gitignored); the history is under the ROVista item in TODO.md. Re-adding it needs
fresh measurements and a new Atlas comparison.

## RIPE Atlas Forensic Methodology

### 7-day TTL on all results
`load_atlas_verdicts()` reads `data/atlas/as_NNNN.json` files and checks the embedded
`timestamp` field. Results older than `ATLAS_TTL_DAYS = 7` are **discarded entirely**
(not used in the audit) and their ASNs returned in the `stale` set so
`batch_verify_smart_v4.py` can re-queue them. This prevents stale "VULNERABLE" verdicts
from permanently overriding fresh APNIC/bgp.tools data.

### Full path taxonomy (`_classify_probe` in `verify_forensic_path_v2.py`)
Each probe produces one of **10 verdicts** based on the traceroute paths to
`valid.rpki.isbgpsafeyet.com` (`path_v`) and `invalid.rpki.isbgpsafeyet.com` (`path_i`):

| Verdict | Meaning | Counts as for target |
|---|---|---|
| `INCONCLUSIVE (Probe Down)` | Valid destination unreachable | skip |
| `INCONCLUSIVE (Off-Path)` | Target ASN not in `path_v` — probe routes around target | skip |
| `INCONCLUSIVE (Partial)` | Ping score 10–90%; inconsistent | skip |
| `VULNERABLE` | Target in `path_i` AND invalid reachable — **target confirmed non-ROV** | non-ROV |
| `VULNERABLE (Bypass Route)` | Invalid reachable but path avoided target — target's ROV unknown | non-ROV (network leaks) |
| `SECURE (Target Filtered)` | Target is the drop boundary — **target confirmed doing ROV** | ROV |
| `SECURE (Upstream Filtered)` | Target forwarded invalid prefix; upstream dropped it — **target NOT doing ROV** | non-ROV |
| `SECURE (Pre-Target Filtered)` | Something before target filtered it; target's ROV unknown | skip |
| `INCONCLUSIVE (No Invalid Path)` | Invalid unreachable but no public hop of the invalid trace (or no trace result) came back | skip |
| `INCONCLUSIVE (Target Boundary)` | Invalid trace stopped inside the target and the next AS isn't the beacon origin: the target or that AS dropped it | skip |

**`SECURE (Upstream Filtered)` is treated as non-ROV** for the target: the invalid trace
passed through the target into the next AS, so the target forwarded it. This is recorded
in both `load_atlas_verdicts` (maps to `vulnerable`) and in `non_rov_hops`.

**Stop rules (Terry, 2026-11-28).** A trace that stops *inside* the target shows only that
the packet got there. It used to read `SECURE (Upstream Filtered)`, which counted against
the target. It now reads `SECURE (Target Filtered)` when the next AS on the valid
path is the beacon origin (`BEACON_ORIGIN_ASNS`: Cloudflare 13335, RIS 12654), which
doesn't filter its own prefix; otherwise `INCONCLUSIVE (Target Boundary)`. An empty
invalid path is `INCONCLUSIVE (No Invalid Path)`. Before this, `run_forensic_test`
fetched results after a fixed 60 s, so slow invalid traces were stored empty and read as
Target Filtered (16 of 20 fresh SECURE results on 2026-11-28, e.g. AS11426 msm 244803033
probe 10312: 73 s trace, stored `[]`). `wait_for_results` now waits until every scheduled
probe has reported, Atlas stops the measurement (status id >= 4), every probe that
reported anywhere has reported in all four measurements (from 90 s on), or 330 s pass;
fetches have a 30 s timeout and a failed fetch keeps the results already received. The
nightly batch runs longer (~1.5–3 h), so `harvest` no longer waits for `reports` (the two
deadlocked until the 6 h timeout on 22 Nov) and `full` waits for the 02:00 `atlas` run. Results stored before the
fix weren't re-fetched (Terry's choice) and age out under the 7-day TTL. The `172.` hop
fix of the same day adds AS13335 to paths that end at a Cloudflare 172.64.0.0/13 edge hop.

### `non_rov_hops` — global non-ROV evidence
Every ASN in `path_i` forwarded the invalid prefix and is confirmed non-ROV at that hop,
except the target when the trace stopped inside it (since 2026-11-28; it may be where the
packet was dropped). The last AS of other silent traces is still counted (TODO.md).
These are aggregated across all probes in `analyze_results()` and stored as
`non_rov_hops: [int]` in the result file. Over time, running Atlas tests across many
targets builds a map of ASNs confirmed to be forwarding RPKI-invalid prefixes.

⚠️ **Known false entries** (2026-10-13): 54 of the 517 ASNs in `non_rov_hops` are
rated SECURE, including AS174, AS1299 and AS7018, which are well-known ROV deployers.
The cause has not been investigated (candidates: IP-to-AS mapping of hops, or the AS
that dropped the packet being recorded as a forwarder). Don't treat membership as proof
until this is fixed. Only 203 of 801 result files carry the field.

### Off-path probe detection
Before classifying a probe, `_classify_probe` checks whether the target ASN appears in
`path_v`. If not, the probe routed around the target entirely (multi-homed customer using
a different provider for this destination). **This probe tells us nothing about the
target's ROV policy** and is discarded as `INCONCLUSIVE (Off-Path)`.

This was the root cause of false VULNERABLE verdicts for NTT (AS2914), PCCW (AS3491),
and Vodafone (AS1273): all Atlas probes were routing directly to Cloudflare via Bharti
Airtel or other providers, never traversing the target.

### Evidence hierarchy (`rov_utils.filtering_status`, since 2026-10-15)
One ladder decides whether a network filters; the first rung that applies wins:
1. **policy**: `HARDCODED_SECURE` (Cloudflare 13335, 14789) → filtering.
2. **atlas**: a result <= 7 days. Any VULNERABLE verdict or "SECURE (Upstream Filtered)" → not filtering;
   any other SECURE verdict → filtering. MIXED / INCONCLUSIVE decide nothing.
3. **apnic**: `verdict_evidence()` >= 95 → filtering, < 30 → not filtering, unless the series is volatile
   from noise (a regression is a measured drop and still counts).
4. **declared**: bgp.tools ROV tag (`rov_set`) or isbgpsafeyet (`cf_set`) → filtering.
5. **none**: unknown, which counts as a dirty feed for customers.

`safe_asns` (customers' dirty feeds) and each network's `is_safe` both come from it. The audit CSV's
`decided_by` column names the rung. A tag no longer shields a network from Atlas, volatility or
REGRESSED. The old guard (tag + APNIC >= 60% overrode an Atlas VULNERABLE result as a "probe-path
artefact") is gone. `rov_utils.evidence_overrides()` then applies REGRESSED (regression and not
filtering now) and, last, INCONSISTENT (tagged, but atlas or apnic says not filtering). Decided by Terry
2026-10-15 (design: `plan/evidence_hierarchy_design.md`); tests: `tests/test_evidence_hierarchy.py`.
First run: SECURE 21,750 → 17,103. Declared networks (bgp.tools tag or isbgpsafeyet) whose measurements have fallen moved, e.g.
Rostelecom, Korea Telecom, Turk Telekom, SK Broadband, OVH and Verizon/Frontier (APNIC ~0-10%), and
AT&T AS7018 (isbgpsafeyet "safe", so REGRESSED rather than INCONSISTENT; APNIC 62% → 6% in 90 days; a fresh Atlas probe on 2026-10-15 reached the invalid beacon via
6269 → 7018 → 13335, one on-path probe).

### Measurement provenance and IPv6
Each result file stores `measurement_ids` (`ping_valid`, `ping_invalid`, `trace_valid`,
`trace_invalid`), `probe_ids` and `af`, so a verdict can be re-checked on atlas.ripe.net.
Files written before 2026-10-11 have none. `batch_verify_smart_v4.py --af 6` runs the
same test over IPv6 and writes to `data/atlas/v6/`. That directory is outside
`load_atlas_verdicts()`'s glob, so IPv6 results do not change audit verdicts.
`--asns` / `--cc` select targets explicitly. The default smart selection ranks by cone
size and never reaches small-cone countries such as NZ.

### IX hops: resolve via PeeringDB, check the route-server looking glass
An IX hop in a traceroute never shows **who** dropped or forwarded an invalid route. Route-server
ROV, the participant's own import filter, and the origin not announcing on that session all
produce the same traceroute. Before attributing anything to a network on an IX path:
- **Resolve IX LAN hops via PeeringDB `netixlan`** (ip → ASN). Atlas gives no ASN, and IX LAN
  prefixes are usually unannounced, so RIPEstat returns nothing (e.g. AKL-IX `43.243.21.0/24`).
  PeeringDB flags such as `is_rs_peer` can be stale, so confirm against the looking glass.
- **Check the IX route-server looking glass**, using Cloudflare's intentionally invalid beacon
  (`103.21.244.0/24`, `2606:4700:7000::/48`) as the control. Where AS13335 has an RS session up
  and its other routes are accepted, the beacon appears as accepted (no RS ROV) or filtered as
  RPKI-invalid (RS ROV). If Cloudflare isn't on the RS, its absence means nothing.
- Report only what is measured. E.g. One NZ AS9500 (2026-10-11): valid via Cloudflare's AKL-IX
  port, invalid via another session → "VULNERABLE"; the reason the IX path isn't used is
  undetermined. Not "filters on IX peering".
- IX.nz route servers (AS63830, Alice-LG at `lg.ix.nz`, BIRD) drop RPKI-invalids (reject reason
  `63830:64513:14`). BIRD applies IRR checks first, so an IRR rejection can mask an RPKI one.

### Public measurements (`atlas_harvest.py`, `analyze_harvest.py`)
`rov_cron.sh harvest` (daily 04:30) downloads at most 500 third-party Atlas measurements to the beacons
(100 MB response cap, 4 GB `ulimit -v`; the uncapped first run held a 4.3 GB response on 2026-10-15)
into `data/atlas/harvest/`, then `analyze_harvest.py` lists the ASes on traces that reached Cloudflare's
invalid host in the last `ATLAS_TTL_DAYS` (`reports/atlas_harvest_analysis.md`). Hop IPs are mapped with
iptoasn.com (`data/atlas/ip2asn/`), probe home ASNs from the RIPE probe archive (`data/atlas/probes/`).
Counting rules need more than one data point (Terry, 2026-10-15): the probe's own AS counts only with a hop of its own on the trace (a destination-only trace named Swisscom, which in-network Atlas tests showed filtering); a single hop between two other ASes doesn't count (border-router address); IX LAN hops go to the participant holding the address (PeeringDB `netixlan`, files in `data/atlas/peeringdb/`); an ASN counts as an IXP ASN, and never a forwarder, only with two independent signals, one from outside PeeringDB: PeeringDB info_type "Route Server"; an AS0 ASPA record; the exchange operator's own network (owned by the exchange's PeeringDB organisation, or announcing an IX LAN prefix while PeeringDB lists it on that LAN; counted once, since an operator numbering the LAN from its own space makes both true; iptoasn alone maps IX LANs numbered out of Cogent's 38/8 to Cogent); marked member_type "ixp" in the exchange's own IX-F member export (exchanges also mark management, content and transit ASNs that way, which the provider and transit checks reject). It must also have no providers (own ASPA, or our graph unless it signed AS0: an exchange's cache-fill or operator ASN buys transit, Terry 2026-10-15), not carry traffic in RIS (`asn_stats.csv`: mid-path for >= 3 neighbours; IXP ASNs appear mid-path only for 1-2 members with non-transparent route-server sessions, e.g. AMS-IX 6777) and not be a Tier 1: 60 ASNs. `fetch_ixp_data.py` refreshes the PeeringDB files and IX-F exports monthly (`rov_cron.sh ixp`, 1st at 05:15; 69 of 86 public exports fetched on 2026-10-15; a failed download keeps last month's file). The 27 with PeeringDB info_type "Route Server" and an AS0 ASPA record are in `NON_TRANSIT_ASNS` / `isNonTransit()` (2026-10-15); AuvernIX 201376 among them fails the transit check (3 neighbours). Tier 1s are never IXP ASNs: six publish AS0 (174, 1299, 3257, 3320, 6830, 7018), which supports their Tier 1 status. Check on 2026-10-15: the 7 current IPv4 forwarders were all VULNERABLE in in-network Atlas tests (2Connect 20845 was missed). Not used in verdicts.

### Country beacon baseline (`nz_beacon_baseline.py`)
Every connected Atlas probe in a country (`--cc`, default NZ; IPv4 and IPv6) pings and
ICMP-traceroutes two valid/invalid pairs: Cloudflare's isbgpsafeyet.com pair and the RIPE NCC
RIS beacons (AS12654: `93.175.146.1` valid, `93.175.147.1` invalid; `2001:7fb:fd02::1` /
`2001:7fb:fd03::1`). Raw results, `probes.csv` and `ases.csv` go to
`data/atlas/baseline/<cc>_<date>/` (outside the audit's glob), the summary to
`reports/<cc>_beacon_baseline.md`. `--reanalyse <dir>` rebuilds outputs without credits.
- Cloudflare announces its invalid prefix directly to its peers, so the cf test mostly
  measures the network's Cloudflare session.
- Only ~52 of 327 RIS peers carry the RIS invalid prefix (mostly via AS8455), so failing to
  reach it usually means no upstream offered it, not local ROV.
- Stop ASNs are where a trace went silent. Per the IX section above, that isn't attribution.

### Probe selection (`batch_verify_smart_v4.py`)
Probes are selected from the target's **customer cone** using `downstream_graph.json`
(the phantom-pruned topology), not the stale packed ASN data. **Single-homed customers
are preferred**: a probe in an ASN with exactly one provider (the target) *must* route
through the target — its traceroute provides clean, unambiguous attribution. Multi-homed
customers are used as fallback but the off-path check will discard any that route around
the target.

### Target selection (`batch_verify_smart_v4.select_targets`)
The 02:00 cron runs 50 targets a night in this order:
1. **Stale** results (older than `ATLAS_TTL_DAYS`).
2. REGRESSED / CORE: UNPROTECTED, then VULNERABLE / UNRELIABLE, then Unverified, by cone.

ASes with no usable probes are written to `data/atlas/no_probes.json` (`v6/` for
`--af 6`) and skipped by smart selection for 7 days; `--asns` / `--cc` ignore the list.
Tests: `tests/test_batch_targets.py`.

## Globalping (shadow mode, not in verdicts)

`globalping_verify.py` runs the Atlas forensic test from Globalping probes (api.globalping.io, jsDelivr). **Nothing reads
its results into verdicts**: no `rov_utils` function loads `data/globalping/`, and that directory is outside
`load_atlas_verdicts()`'s glob. It stays that way until `--compare` passes the criteria below and Terry decides the
ladder position (plan: `plan/globalping_plan.md`; Terry, 2026-11-28: gather the data and validate before using it).

**Method.** Two ICMP MTRs per probe (3 packets): one to the valid beacon address, then one to the invalid address with
`locations` = the first measurement's ID, so the same probes answer in the same order. Results are paired by index and
the probe location records must match (Globalping has no probe ID). Reach = `100 * rcv / total` on the hop whose address
is the target. Public hops are mapped with `analyze_harvest.as_runs` (iptoasn + PeeringDB IX LAN holders); Globalping's
own hop `asn` (Team Cymru) is kept and differences are recorded (2 of 357 hops on the first run). Each probe goes through
`verify_forensic_path_v2._classify_probe` unchanged, and the AS verdict uses `analyze_results`' precedence.
- `failed`, `offline` and `in-progress` results, an unpaired probe and a finished result without hops are no data
  (`INCONCLUSIVE (Probe Down)`), never SECURE.
- No result carries `non_rov_hops` (`write_result` refuses one that does).
- The probe's AS is a GeoIP reading: it is used to pick probes, and the classifier only sees mapped hops.
- Probes: single-homed direct customers first, then probes inside the target, then multi-homed customers; 3 per target.
- Default targets: ASes with a conclusive Atlas result <= 7 days old that Globalping can reach, SECURE first.

**What the API does** (test measurements, 2026-11-28, 25 tests):
- An MTR to an unreachable address comes back `finished`, ending in silent hops (`resolvedAddress` null, 100% loss). It
  is not reported `failed`, so reach must come from the destination hop.
- MTR hops carry `asn` for routed addresses; private hops and IX LAN hops have an empty list. Traceroute hops have no
  ASN and stop at 20 hops.
- Per-location `limit` works and results keep the location order. An IPv6 literal works (`ipVersion: 6` is added by the
  API); all 5 NZ probes picked had IPv6.
- Cloudflare's invalid name resolves to several addresses (103.21.244.8 and .9 seen); a run resolves once and records them.

**Files** (all under `data/globalping/`, gitignored): `raw/<id>.json.gz`, `probes/<date>.json.gz`, `as_<ASN>.json`
(Atlas result schema plus `source: "globalping"`, `targets`, `verdict_origin_adjusted`, and per probe the location
record, tags, both paths, hop lists and `hop_asn_disagreements`), `runs.jsonl`, `no_probes.json`, `budget.json`.
`--reanalyse` rebuilds the result files from `raw/` without a request. `--data-dir` points at another data directory.

**Budget.** Anonymous: 250 tests an hour per source IP, shared with `~/pacific-peering` (Wednesdays about 01:40). One
test is one probe's result, so a target costs 6. The run calls `GET /v1/limits` first and does not start when fewer
tests remain than its budget (default 200), follows `X-RateLimit-Remaining`, counts the day's tests in `budget.json`
and stops on a 429. An optional `globalping_token` in `secrets.yaml` is sent when present; none exists.

**Validation** (`--compare` -> `reports/globalping_vs_atlas.md`; `--coverage` -> `reports/globalping_coverage.md`).
Pass criteria, on ASes conclusive on both sides and measured within 7 days of each other: >= 60 ASes with >= 25
Atlas-SECURE and >= 25 Atlas-VULNERABLE; overall agreement >= 95%; Globalping SECURE confirmed >= 90%; Globalping
VULNERABLE confirmed >= 95%; 20 targets re-run 12-48 hours later with >= 95% the same class. The report prints
PASS / NOT YET.
- First run (2026-11-28, 100 tests, 22 targets): 18 conclusive on both sides, 8 agree: **NOT YET**. All 10
  disagreements are Atlas SECURE against Globalping VULNERABLE.
- Seven of the ten come from the Atlas side. `run_forensic_test` fetches results after a fixed 60 s; an invalid
  traceroute to an unreachable address is often not in by then, so `path_i` is stored empty and `_classify_probe` reads
  SECURE (Target Filtered). Of 29 such probe readings in fresh Atlas SECURE results, 26 had an empty stored path, and
  for 20 the trace now on atlas.ripe.net has mapped hops; re-classified with them, 10 of 18 SECURE results become
  VULNERABLE and one INCONCLUSIVE. Globalping, which waits for the MTR, gives those readings directly.
- Behind that is the boundary rule: an invalid trace that ends inside the target is read as SECURE (Upstream
  Filtered), which counts against the target. When the next AS is Cloudflare, the origin of both beacons, it cannot
  be the filter. `verdict_origin_adjusted` re-reads only that case as SECURE (Target Filtered), beside the unchanged
  verdict; `--compare` shows both. Which reading is right is Terry's decision (TODO.md).
- The other three (LakeNetworks AS6517, PLDT AS9299, T-Mobile Polska AS12912) are probes inside the target reaching
  the invalid beacon where Atlas's on-path probe did not: unread at trace level.

**Cron.** `rov_cron.sh globalping` (03:20 daily, skips Sundays, `ulimit -v 2000000`, peak RSS 0.28 GiB). Installed in the
crontab on 2026-11-28 (Terry); the first run is Mon 30 Nov 03:20. Log: `logs/globalping.log`.

Tests: `tests/test_globalping.py` (synthetic MTR JSON, no network).

## Key Development Conventions
### 1. Performance & Data Storage
- **Packed Data**: 120k+ ASN records are consolidated into `data/as_data.jsonl.gz`.
- **Ingestion**: ALWAYS use `rov_utils.load_all_asn_data()` for high-performance loading (<1s).
- **TTL Policy**: All external data fetches enforce a **7-day TTL**: APNIC scores, APNIC timeseries, Atlas forensic results, bgp.tools tags.
- **Upstream outages**: `fetch_csv(..., cache_paths=...)` saves each good bgp.tools download (`asns.csv`, `rpkirov.csv`) to `data/bgptools/` and falls back to it on failure. `rov_no_scrape_v22.py` refuses to write the audit (exit 1) when 0 ROV tags loaded or the row count drops below 90% of the existing file. Added after the 2026-10-11 bgp.tools outage, which produced an 88k-row audit with every name "Unknown", and the cron job committed it.
- **bgp.tools User-Agent**: requests to bgp.tools use `BGPTOOLS_HEADERS` (project name + repo URL), per their API rules. Other sources keep `HEADERS`.

### 2. Safety Verdicts & Topology
- **Centralized Logic**: Use `rov_utils.classify_verdict()` to bucket strings into `SECURE`, `VULNERABLE`, or `PARTIAL`.
- **Primary Labels**: `REGRESSED`, `VOLATILE`, `UNRELIABLE`, `SECURE`, `PASSIVE`, `FORTUITOUS`.
- **STUB: FORTUITOUS ROV**: A stub whose APNIC score is high (>=95%) but has no direct confirmation of local ROV (`rov_set`, `cf_set`, or Atlas "Target Filtered"). The protection is real (users are safe) but comes from the upstream's filtering, not the stub's own routers. Applied in `rov_no_scrape_v22.py` after `assign_verdict`. `classify_verdict()` maps this to `SECURE`. Stubs with direct evidence stay `STUB: ACTIVE LOCAL ROV`.
- **PROVIDER UNKNOWN (In BGP)** (since 2026-10-15): no inferred provider and no cone, but the AS appears in RIS paths (`rov_utils.load_bgp_asns()`, the ASNs in `output/rrc*/asn_stats.csv`). These were labelled NOT ROUTED. NOT ROUTED now means absent from every RIS path (or no extractor output). `classify_verdict()` maps it to `UNKNOWN`.
- **INCONSISTENT**: tagged in bgp.tools `rov_set` (declared ROV intent) while the deciding rung of the evidence hierarchy, Atlas or APNIC (< 30%), says it doesn't filter. Since 2026-10-15 Atlas can also make a network INCONSISTENT, and an INCONSISTENT network counts as a dirty feed for its customers (China Telecom AS4134 joined the tag list on 2026-10-15 at APNIC 0.24%; 127 stubs behind it had moved to PASSIVE). Either partial deployment, stale declaration, or misconfiguration. Applied last. `classify_verdict()` maps this to `VULNERABLE`. Examples: AS7303 Telecom Argentina (8%), AS3292 TDC Denmark (0%), AS32 Stanford (1%), PLDT AS9299.
- **Transit networks that filter**: `assign_verdict` checks `is_safe` before dirty feeds for transit networks (since 2026-10-14), so a filtering transit network is `ACTIVE LOCAL ROV` (or `VOLATILE`) whatever its upstreams do. `PARTIAL: VULNERABLE (Mixed)` now means a transit network that doesn't filter and has some dirty upstream feeds. Stubs keep the old order (`STUB: VOLATILE` = safe behind a dirty feed).
- **STUB: VOLATILE also means "safe behind a dirty feed"**: `assign_verdict` returns it for `is_safe` stubs with `dirty_feeds > 0`, not only for volatile timeseries. While ROVista counted, ~800 stubs landed here: they measure as filtering although a provider doesn't filter, which is the case where the measurement most likely reflects local ROV.
- **Infrastructure Blacklist**: Root Servers and RIRs (AS3333, AS4608, etc.) are marked as non-transit in `cone-calculator.go` (`isNonTransit` logic). Cloudflare AS13335 is **not** non-transit (since 2026-10-15): it sells transit (Magic Transit, BYOIP) to ~1,000 ASes; it stays in `HARDCODED_SECURE`. Evidence: `reports/cloudflare_transit_rov.md`.
- **REGRESSED override**: `rov_utils.evidence_overrides()` labels a network REGRESSED when the 1-year APNIC timeseries shows a drop of > 30 points (`regression=True` in `ts_map`) and the evidence hierarchy doesn't say it filters now. Since 2026-10-15 a bgp.tools tag no longer shields it (before, `rov_set`/`cf_set` members were always `is_safe`). INCONSISTENT is applied after it, so a tagged regressed network shows INCONSISTENT. APNIC regression for networks with `current=0%, hist_max=100%` can be an inherited-filtering artifact: see the APNIC data quality note above.

### 3. CI & Quality
- **Linter**: Python code is linted with `ruff`.
- **Formatting**: Go code is formatted with `gofmt`.
- **Policy Integrity**: Every commit must pass `tests/test_policy_integrity.py` to ensure Tier 1 cones haven't regressed.

## bgp.tools usage rules (2026-12-24)

From https://bgp.tools/kb/api; `tests/test_bgptools_rules.py` checks them.
- Send `rov_utils.BGPTOOLS_HEADERS` on every request. Never scrape its HTML pages (two scrapers were removed).
- `asns.csv` and `rpkirov.csv` are downloaded once a day (`fetch_csv(once_a_day=True)`: a copy saved today is
  reused); delete the copy in `data/bgptools/` to force a download. Only a response with `AS<n>,` rows is saved.
- Reports that show its data end with `BGPTOOLS_CREDIT` (`do_reports` for converted reports, plus the harvest and
  Globalping writers). A new report writer needs it too.
- Open: the User-Agent has no contact email yet; Terry chooses the address.

## bgp.tools Classification Tags
- **API docs**: https://bgp.tools/kb/api — all bulk endpoints, User-Agent requirement
- **Tag list**: https://bgp.tools/tags.txt — 15 tags including `cdn`, `gov`, `uni`, `mobile`, `corp`, `ddosm`
- **Pipeline**: `rov_utils.fetch_bgp_tools_tags()` downloads all tags → `pack_asn_data.py` injects `tags: [...]` into each packed record
- **Cache**: `data/tags/<tag>.csv` with 7-day TTL
- **Access**: `d.get('tags', [])` on any record from `load_all_asn_data()`
- **Warning**: CDN-tagged ASNs (e.g. OVH AS16276) also sell transit — do NOT auto-add tag lists to `IS_NON_TRANSIT`

## Key Files
- `rov_utils.py`: Central shared library (constants, fetchers, classification, TTL management).
- `rov_no_scrape_v22.py`: Main global audit engine (v22).
- `cone-calculator.go`: Go implementation of Customer Cone gravity logic.
- `build_topology_from_go.py`: Multi-collector topology builder with IXP phantom pruning.
- `verify_forensic_path_v2.py`: RIPE Atlas forensic engine — full path taxonomy (10 outcomes).
- `batch_verify_smart_v4.py`: Prioritised Atlas re-verification scheduler.
- `globalping_client.py`, `globalping_verify.py`, `globalping_report.py`: Globalping shadow mode (not in verdicts).
- `triangulate_top_giants.py`: Multi-perspective forensic triangulation.
- `sync_transit_timeseries.py`: Proactive regression scanner for all transit providers.
- `TODO.md`: Roadmap and pending regression investigations.

## Standardized Columns (Audit CSV)
- `asn`: Autonomous System Number
- `verdict`: Core safety status (REGRESSED, SECURE, VULNERABLE, VOLATILE, etc.)
- `cone`: Customer cone size (Network Gravity)
- `apnic_score`: APNIC measured filtering rate, 0–100; `-1` = no data. (`rovista_score` was dropped on 2026-11-28.)
- `regression`: Boolean flag for historical RPKI drop (1-year lookback, >30pt drop).
- `atlas_result`: RIPE Atlas forensic consensus verdict (path taxonomy, 7-day TTL).
- `non_rov_hops`: ASNs on the invalid traceroute path — confirmed forwarding RPKI-invalid prefixes.
- `v6_verdict` / `v6_dirty_feeds` / `v6_total_feeds`: the same verdict from the IPv6 graph's providers (blank when the AS isn't in it).
