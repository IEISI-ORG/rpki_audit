# Globalping vs RIPE Atlas

Generated 2026-12-12 by `globalping_verify.py --compare`. Globalping is in shadow mode: its results are **not used in verdicts**. This report decides whether they may be (`plan/globalping_plan.md` section 7).

**Result: NOT YET** (verdicts as `_classify_probe` gives them). With the beacon origin ruled out as a drop point on both sides: NOT YET.

170 Globalping results; 154 have an Atlas result no more than 7 days apart; 109 are conclusive on both sides; 105 agree.

## Pass criteria

| Criterion | Threshold | As classified | | Origin ruled out | |
|---|---|---|---|---|---|
| Sample | >= 60 ASes, >= 25 Atlas-SECURE and >= 25 Atlas-VULNERABLE | 109 ASes: 19 Atlas-SECURE, 90 Atlas-VULNERABLE | NOT YET | 109 ASes: 19 Atlas-SECURE, 90 Atlas-VULNERABLE | NOT YET |
| Overall agreement | >= 95% | 96.3% (105/109) | PASS | 96.3% (105/109) | PASS |
| Globalping SECURE confirmed by Atlas | >= 90% | 94.1% (16/17) | PASS | 94.1% (16/17) | PASS |
| Globalping VULNERABLE confirmed by Atlas | >= 95% | 96.7% (89/92) | PASS | 96.7% (89/92) | PASS |
| Repeatability | >= 20 targets re-run 24 h later, >= 95% same | n/a (0/0) | NOT YET | n/a (0/0) | NOT YET |

"Origin ruled out": `_classify_probe` names the first AS of the valid path that the invalid trace did not reach as the drop point. When that AS is Cloudflare (AS13335, the origin of both beacons) and the invalid trace ended inside the target, the probe is read as SECURE (Upstream Filtered), which counts against the target. The second pair of columns reads those probes as SECURE (Target Filtered), on the Atlas side too. Which reading is right is an open decision (TODO.md).

## Globalping against Atlas, AS level

| Globalping \ Atlas | SECURE | VULNERABLE | INCONCLUSIVE |
|---|---|---|---|
| SECURE | 16 | 1 | 2 |
| VULNERABLE | 3 | 89 | 4 |
| INCONCLUSIVE | 6 | 33 | 0 |

## By probe type

Each Globalping probe against the Atlas verdict for the AS. A probe is conclusive when it reads VULNERABLE, SECURE (Target Filtered) or SECURE (Upstream Filtered).

| Network | Probe is | probes | no data | off-path | conclusive | agree with Atlas |
|---|---|---|---|---|---|---|
| datacenter | customer | 69 | 1 | 45 | 21 | 85.7% (18/21) |
| datacenter | in-target | 27 | 1 | 2 | 24 | 100.0% (24/24) |
| eyeball | customer | 121 | 4 | 70 | 39 | 97.4% (38/39) |
| eyeball | in-target | 140 | 1 | 9 | 115 | 95.7% (110/115) |

## Disagreements

4 as classified; 4 with the origin ruled out (6939, 9304, 12912, 17222). Each one needs reading at trace level: Globalping fault, Atlas fault, or a real difference. Globalping measurements: `https://api.globalping.io/v1/measurements/<id>`; Atlas: `https://atlas.ripe.net/measurements/<id>/`.

Atlas side: 0 of the 41 SECURE (Target Filtered) probe readings in the Atlas-SECURE results compared here were stored with an empty invalid path. An empty path can mean the invalid traceroute had not arrived when the result was fetched; the classifier then names the first AS of the valid path as the boundary. Check the trace on atlas.ripe.net before counting such a disagreement against Globalping.

- **AS6939 Hurricane Electric LLC** (5.0 days apart)
  - Atlas: SECURE (Verified Active) (2026-12-11; origin ruled out: SECURE (Verified Active)); trace_valid 251976327, trace_invalid 251976330; probe verdicts {'INCONCLUSIVE (Off-Path)': 3, 'SECURE (Target Filtered)': 2}; Target Filtered probes stored with an empty invalid path: 0 of 2
  - Globalping: VULNERABLE (2026-12-06; origin ruled out: VULNERABLE); mtr_valid 2uY1pU4MM32AvlTMi00021dXO, mtr_invalid 2YmQMo56pBxCz98py00021dXO
    - probe 0 (Fremont, US AS7247, eyeball, customer): VULNERABLE; valid path [7247, 6939, 6453, 13335], invalid path [7247, 6939, 3356, 13335]
    - probe 1 (Moses Lake, US AS396388, datacenter, customer): VULNERABLE; valid path [396388, 6939, 6453, 13335], invalid path [396388, 6939, 3356, 13335]
    - probe 2 (Fremont, US AS398493, datacenter, customer): VULNERABLE; valid path [398493, 6939, 6453, 13335], invalid path [398493, 6939, 3356, 13335]
- **AS9304 HGC Global Communications Limited** (0.0 days apart)
  - Atlas: SECURE (Verified Active) (2026-12-09; origin ruled out: SECURE (Verified Active)); trace_valid 250884893, trace_invalid 250884894; probe verdicts {'INCONCLUSIVE (Off-Path)': 4, 'SECURE (Target Filtered)': 1}; Target Filtered probes stored with an empty invalid path: 0 of 1
  - Globalping: VULNERABLE (2026-12-09; origin ruled out: VULNERABLE); mtr_valid 2sb40jpPIBqcAmTQr00021ef6, mtr_invalid 2A7SmmFqUR39qIOlw00021ef7
    - probe 0 (Hong Kong, HK AS141766, datacenter, customer): VULNERABLE; valid path [141766, 9304, 13335], invalid path [141766, 9304, 13335]
    - probe 1 (Tsuen Wan, HK AS9304, eyeball, in-target): VULNERABLE; valid path [9304, 13335], invalid path [9304, 13335]
    - probe 2 (Hong Kong, HK AS9304, eyeball, in-target): VULNERABLE; valid path [9304, 13335], invalid path [9304, 13335]
- **AS12912 T-Mobile Polska S.A.** (1.0 days apart)
  - Atlas: SECURE (Verified Active) (2026-12-05; origin ruled out: SECURE (Verified Active)); trace_valid 248941916, trace_invalid 248941917; probe verdicts {'INCONCLUSIVE (Off-Path)': 4, 'SECURE (Target Filtered)': 1}; Target Filtered probes stored with an empty invalid path: 0 of 1
  - Globalping: VULNERABLE (2026-12-06; origin ruled out: VULNERABLE); mtr_valid 2ITr8MlQmZMajmphR00021dXN, mtr_invalid 2YSjCn9SXWjZVu5BP00021dXN
    - probe 0 (Bytom, PL AS12912, eyeball, in-target): INCONCLUSIVE (Off-Path); valid path [13335], invalid path [13335]
    - probe 1 (Piotrkow Trybunalski, PL AS12912, eyeball, in-target): VULNERABLE; valid path [12912, 13335], invalid path [12912, 13335]
- **AS17222 MUNDIVOX DO BRASIL LTDA** (1.1 days apart)
  - Atlas: VULNERABLE (2026-12-06; origin ruled out: VULNERABLE); trace_valid 249168195, trace_invalid 249168196; probe verdicts {'VULNERABLE': 1}; Target Filtered probes stored with an empty invalid path: 0 of 0
  - Globalping: SECURE (Verified Active) (2026-12-07; origin ruled out: SECURE (Verified Active)); mtr_valid 2xW8NnlDyRnSgamwC00021dun, mtr_invalid 2kcqq2yKt3Ta7YB6t00021dun
    - probe 0 (Rio de Janeiro, BR AS17222, eyeball, in-target): SECURE (Target Filtered); valid path [17222, 13335], invalid path [17222]
    - probe 1 (Santana de Parnaiba, BR AS262967, eyeball, customer): INCONCLUSIVE (Off-Path); valid path [262967, 15830, 13335], invalid path [262967, 15830, 13335]

## Hop ASNs: Globalping's against the local mapping

2,508 public hops carried a Globalping ASN; 28 differed from the local mapping (PeeringDB IX LAN holder, else iptoasn).

| local | Globalping | on an IX LAN | hops |
|---|---|---|---|
| 8966 | 5384 | no | 6 |
| 13335 | 513 | yes | 3 |
| 13335 | 8240 | yes | 2 |
| 13335 | 197961 | yes | 2 |
| 13335 | 10217 | yes | 2 |
| 38731 | 7552 | no | 2 |
| 24445 | 9808 | no | 2 |
| 13335 | 26042 | yes | 2 |
| 13335 | 29076 | yes | 2 |
| 2027 | 20766 | no | 1 |
| None | 155006 | no | 1 |
| 262448 | 396509 | no | 1 |
| None | 29076 | yes | 1 |
| 41075 | 29278 | no | 1 |
