# Globalping vs RIPE Atlas

Generated 2026-12-26 by `globalping_verify.py --compare`. Globalping is in shadow mode: its results are **not used in verdicts**. This report decides whether they may be (`plan/globalping_plan.md` section 7).

**Result: NOT YET** (verdicts as `_classify_probe` gives them). With the beacon origin ruled out as a drop point on both sides: NOT YET.

186 Globalping results; 173 have an Atlas result no more than 7 days apart; 121 are conclusive on both sides; 121 agree.

## Pass criteria

| Criterion | Threshold | As classified | | Origin ruled out | |
|---|---|---|---|---|---|
| Sample | >= 60 ASes, >= 25 Atlas-SECURE and >= 25 Atlas-VULNERABLE | 121 ASes: 19 Atlas-SECURE, 102 Atlas-VULNERABLE | NOT YET | 121 ASes: 19 Atlas-SECURE, 102 Atlas-VULNERABLE | NOT YET |
| Overall agreement | >= 95% | 100.0% (121/121) | PASS | 100.0% (121/121) | PASS |
| Globalping SECURE confirmed by Atlas | >= 90% | 100.0% (19/19) | PASS | 100.0% (19/19) | PASS |
| Globalping VULNERABLE confirmed by Atlas | >= 95% | 100.0% (102/102) | PASS | 100.0% (102/102) | PASS |
| Repeatability | >= 20 targets re-run 24 h later, >= 95% same | 100.0% (23/23) | PASS | 100.0% (23/23) | PASS |

"Origin ruled out": `_classify_probe` names the first AS of the valid path that the invalid trace did not reach as the drop point. When that AS is Cloudflare (AS13335, the origin of both beacons) and the invalid trace ended inside the target, the probe is read as SECURE (Upstream Filtered), which counts against the target. The second pair of columns reads those probes as SECURE (Target Filtered), on the Atlas side too. Which reading is right is an open decision (TODO.md).

## Globalping against Atlas, AS level

| Globalping \ Atlas | SECURE | VULNERABLE | INCONCLUSIVE |
|---|---|---|---|
| SECURE | 19 | 0 | 1 |
| VULNERABLE | 0 | 102 | 2 |
| INCONCLUSIVE | 6 | 42 | 1 |

## By probe type

Each Globalping probe against the Atlas verdict for the AS. A probe is conclusive when it reads VULNERABLE, SECURE (Target Filtered) or SECURE (Upstream Filtered).

| Network | Probe is | probes | no data | off-path | conclusive | agree with Atlas |
|---|---|---|---|---|---|---|
| datacenter | customer | 78 | 1 | 52 | 21 | 100.0% (21/21) |
| datacenter | in-target | 32 | 2 | 3 | 25 | 100.0% (25/25) |
| eyeball | customer | 137 | 1 | 77 | 52 | 100.0% (52/52) |
| eyeball | in-target | 146 | 0 | 17 | 120 | 99.2% (119/120) |

## Disagreements

0 as classified; 0 with the origin ruled out (none). Each one needs reading at trace level: Globalping fault, Atlas fault, or a real difference. Globalping measurements: `https://api.globalping.io/v1/measurements/<id>`; Atlas: `https://atlas.ripe.net/measurements/<id>/`.

Atlas side: 0 of the 46 SECURE (Target Filtered) probe readings in the Atlas-SECURE results compared here were stored with an empty invalid path. An empty path can mean the invalid traceroute had not arrived when the result was fetched; the classifier then names the first AS of the valid path as the boundary. Check the trace on atlas.ripe.net before counting such a disagreement against Globalping.


## Hop ASNs: Globalping's against the local mapping

2,930 public hops carried a Globalping ASN; 32 differed from the local mapping (PeeringDB IX LAN holder, else iptoasn).

| local | Globalping | on an IX LAN | hops |
|---|---|---|---|
| 8966 | 5384 | no | 6 |
| 24445 | 9808 | no | 5 |
| 13335 | 513 | yes | 3 |
| 2027 | 20766 | no | 2 |
| 13335 | 8240 | yes | 2 |
| 13335 | 197961 | yes | 2 |
| 135478 | 4787 | no | 2 |
| 13335 | 26042 | yes | 2 |
| 1100 | 701 | no | 1 |
| 13335 | 10217 | yes | 1 |
| 58453 | 9808 | no | 1 |
| None | 155006 | no | 1 |
| None | 57304 | no | 1 |
| None | 218931 | no | 1 |
| 262448 | 396509 | no | 1 |
| 215652 | 20804 | no | 1 |

Network names and tags: [bgp.tools](https://bgp.tools).
