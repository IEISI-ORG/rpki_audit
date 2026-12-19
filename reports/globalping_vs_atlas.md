# Globalping vs RIPE Atlas

Generated 2026-12-19 by `globalping_verify.py --compare`. Globalping is in shadow mode: its results are **not used in verdicts**. This report decides whether they may be (`plan/globalping_plan.md` section 7).

**Result: NOT YET** (verdicts as `_classify_probe` gives them). With the beacon origin ruled out as a drop point on both sides: NOT YET.

175 Globalping results; 157 have an Atlas result no more than 7 days apart; 112 are conclusive on both sides; 110 agree.

## Pass criteria

| Criterion | Threshold | As classified | | Origin ruled out | |
|---|---|---|---|---|---|
| Sample | >= 60 ASes, >= 25 Atlas-SECURE and >= 25 Atlas-VULNERABLE | 112 ASes: 17 Atlas-SECURE, 95 Atlas-VULNERABLE | NOT YET | 112 ASes: 17 Atlas-SECURE, 95 Atlas-VULNERABLE | NOT YET |
| Overall agreement | >= 95% | 98.2% (110/112) | PASS | 98.2% (110/112) | PASS |
| Globalping SECURE confirmed by Atlas | >= 90% | 94.1% (16/17) | PASS | 94.1% (16/17) | PASS |
| Globalping VULNERABLE confirmed by Atlas | >= 95% | 98.9% (94/95) | PASS | 98.9% (94/95) | PASS |
| Repeatability | >= 20 targets re-run 24 h later, >= 95% same | n/a (0/0) | NOT YET | n/a (0/0) | NOT YET |

"Origin ruled out": `_classify_probe` names the first AS of the valid path that the invalid trace did not reach as the drop point. When that AS is Cloudflare (AS13335, the origin of both beacons) and the invalid trace ended inside the target, the probe is read as SECURE (Upstream Filtered), which counts against the target. The second pair of columns reads those probes as SECURE (Target Filtered), on the Atlas side too. Which reading is right is an open decision (TODO.md).

## Globalping against Atlas, AS level

| Globalping \ Atlas | SECURE | VULNERABLE | INCONCLUSIVE |
|---|---|---|---|
| SECURE | 16 | 1 | 1 |
| VULNERABLE | 1 | 94 | 1 |
| INCONCLUSIVE | 6 | 37 | 0 |

## By probe type

Each Globalping probe against the Atlas verdict for the AS. A probe is conclusive when it reads VULNERABLE, SECURE (Target Filtered) or SECURE (Upstream Filtered).

| Network | Probe is | probes | no data | off-path | conclusive | agree with Atlas |
|---|---|---|---|---|---|---|
| datacenter | customer | 74 | 1 | 51 | 19 | 94.7% (18/19) |
| datacenter | in-target | 28 | 2 | 1 | 24 | 100.0% (24/24) |
| eyeball | customer | 123 | 3 | 72 | 42 | 100.0% (42/42) |
| eyeball | in-target | 133 | 0 | 11 | 113 | 97.3% (110/113) |

## Disagreements

2 as classified; 2 with the origin ruled out (17222, 18403). Each one needs reading at trace level: Globalping fault, Atlas fault, or a real difference. Globalping measurements: `https://api.globalping.io/v1/measurements/<id>`; Atlas: `https://atlas.ripe.net/measurements/<id>/`.

Atlas side: 0 of the 42 SECURE (Target Filtered) probe readings in the Atlas-SECURE results compared here were stored with an empty invalid path. An empty path can mean the invalid traceroute had not arrived when the result was fetched; the classifier then names the first AS of the valid path as the boundary. Check the trace on atlas.ripe.net before counting such a disagreement against Globalping.

- **AS17222 MUNDIVOX DO BRASIL LTDA** (1.1 days apart)
  - Atlas: VULNERABLE (2026-12-06; origin ruled out: VULNERABLE); trace_valid 249168195, trace_invalid 249168196; probe verdicts {'VULNERABLE': 1}; Target Filtered probes stored with an empty invalid path: 0 of 0
  - Globalping: SECURE (Verified Active) (2026-12-07; origin ruled out: SECURE (Verified Active)); mtr_valid 2xW8NnlDyRnSgamwC00021dun, mtr_invalid 2kcqq2yKt3Ta7YB6t00021dun
    - probe 0 (Rio de Janeiro, BR AS17222, eyeball, in-target): SECURE (Target Filtered); valid path [17222, 13335], invalid path [17222]
    - probe 1 (Santana de Parnaiba, BR AS262967, eyeball, customer): INCONCLUSIVE (Off-Path); valid path [262967, 15830, 13335], invalid path [262967, 15830, 13335]
- **AS18403 FPT Telecom Company** (2.0 days apart)
  - Atlas: SECURE (Verified Active) (2026-12-13; origin ruled out: SECURE (Verified Active)); trace_valid 252520506, trace_invalid 252520507; probe verdicts {'INCONCLUSIVE (Off-Path)': 1, 'SECURE (Target Filtered)': 3}; Target Filtered probes stored with an empty invalid path: 0 of 3
  - Globalping: VULNERABLE (Partial Deployment) (2026-12-15; origin ruled out: VULNERABLE (Partial Deployment)); mtr_valid 2I0MQsvwmBj5F089R00021guY, mtr_invalid 2SynDsdXfTHEpaDgj00021guY
    - probe 0 (Hanoi, VN AS149107, datacenter, customer): SECURE (Target Filtered); valid path [150850, 18403, 13335], invalid path [150850, 18403]
    - probe 1 (Hanoi, VN AS63734, datacenter, customer): SECURE (Upstream Filtered); valid path [63734, 18403, 13335], invalid path [63734, 18403, 1299]
    - probe 2 (Ho Chi Minh City, VN AS18403, eyeball, in-target): SECURE (Upstream Filtered); valid path [18403, 13335], invalid path [18403, 1299]

## Hop ASNs: Globalping's against the local mapping

2,501 public hops carried a Globalping ASN; 24 differed from the local mapping (PeeringDB IX LAN holder, else iptoasn).

| local | Globalping | on an IX LAN | hops |
|---|---|---|---|
| 13335 | 513 | yes | 3 |
| 8966 | 5384 | no | 3 |
| 2027 | 20766 | no | 2 |
| 13335 | 8240 | yes | 2 |
| 13335 | 197961 | yes | 2 |
| 13335 | 10217 | yes | 2 |
| 13335 | 26042 | yes | 2 |
| 979 | 174 | no | 1 |
| 135478 | 4787 | no | 1 |
| 9557 | 17557 | no | 1 |
| 24445 | 9808 | no | 1 |
| None | 155006 | no | 1 |
| None | 218931 | no | 1 |
| 262448 | 396509 | no | 1 |
| 41075 | 29278 | no | 1 |
