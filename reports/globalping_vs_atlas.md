# Globalping vs RIPE Atlas

Generated 2026-12-05 by `globalping_verify.py --compare`. Globalping is in shadow mode: its results are **not used in verdicts**. This report decides whether they may be (`plan/globalping_plan.md` section 7).

**Result: NOT YET** (verdicts as `_classify_probe` gives them). With the beacon origin ruled out as a drop point on both sides: NOT YET.

162 Globalping results; 162 have an Atlas result no more than 7 days apart; 114 are conclusive on both sides; 106 agree.

## Pass criteria

| Criterion | Threshold | As classified | | Origin ruled out | |
|---|---|---|---|---|---|
| Sample | >= 60 ASes, >= 25 Atlas-SECURE and >= 25 Atlas-VULNERABLE | 114 ASes: 19 Atlas-SECURE, 95 Atlas-VULNERABLE | NOT YET | 114 ASes: 20 Atlas-SECURE, 94 Atlas-VULNERABLE | NOT YET |
| Overall agreement | >= 95% | 93.0% (106/114) | NOT YET | 97.4% (111/114) | PASS |
| Globalping SECURE confirmed by Atlas | >= 90% | 92.3% (12/13) | PASS | 100.0% (17/17) | PASS |
| Globalping VULNERABLE confirmed by Atlas | >= 95% | 93.1% (94/101) | NOT YET | 96.9% (94/97) | PASS |
| Repeatability | >= 20 targets re-run 24 h later, >= 95% same | n/a (0/0) | NOT YET | n/a (0/0) | NOT YET |

"Origin ruled out": `_classify_probe` names the first AS of the valid path that the invalid trace did not reach as the drop point. When that AS is Cloudflare (AS13335, the origin of both beacons) and the invalid trace ended inside the target, the probe is read as SECURE (Upstream Filtered), which counts against the target. The second pair of columns reads those probes as SECURE (Target Filtered), on the Atlas side too. Which reading is right is an open decision (TODO.md).

## Globalping against Atlas, AS level

| Globalping \ Atlas | SECURE | VULNERABLE | INCONCLUSIVE |
|---|---|---|---|
| SECURE | 12 | 1 | 1 |
| VULNERABLE | 7 | 94 | 3 |
| INCONCLUSIVE | 6 | 38 | 0 |

## By probe type

Each Globalping probe against the Atlas verdict for the AS. A probe is conclusive when it reads VULNERABLE, SECURE (Target Filtered) or SECURE (Upstream Filtered).

| Network | Probe is | probes | no data | off-path | conclusive | agree with Atlas |
|---|---|---|---|---|---|---|
| datacenter | customer | 75 | 2 | 48 | 24 | 91.7% (22/24) |
| datacenter | in-target | 26 | 2 | 2 | 22 | 100.0% (22/22) |
| eyeball | customer | 127 | 4 | 69 | 43 | 97.7% (42/43) |
| eyeball | in-target | 145 | 1 | 9 | 123 | 92.7% (114/123) |
| unknown | customer | 1 | 0 | 1 | 0 | n/a (0/0) |

## Disagreements

8 as classified; 3 with the origin ruled out (9304, 9790, 12912). Each one needs reading at trace level: Globalping fault, Atlas fault, or a real difference. Globalping measurements: `https://api.globalping.io/v1/measurements/<id>`; Atlas: `https://atlas.ripe.net/measurements/<id>/`.

Atlas side: 2 of the 41 SECURE (Target Filtered) probe readings in the Atlas-SECURE results compared here were stored with an empty invalid path. An empty path can mean the invalid traceroute had not arrived when the result was fetched; the classifier then names the first AS of the valid path as the boundary. Check the trace on atlas.ripe.net before counting such a disagreement against Globalping.

- **AS2027 MilkyWan** (3.6 days apart)
  - Atlas: SECURE (Verified Active) (2026-12-01; origin ruled out: SECURE (Verified Active)); trace_valid 246984045, trace_invalid 246984046; probe verdicts {'SECURE (Target Filtered)': 1, 'INCONCLUSIVE (No Invalid Path)': 1, 'INCONCLUSIVE (Off-Path)': 2, 'INCONCLUSIVE (Target Boundary)': 1}; Target Filtered probes stored with an empty invalid path: 0 of 1
  - Globalping: VULNERABLE (2026-11-28; origin ruled out: SECURE (Verified Active)); mtr_valid 2XdKqZ88WkYFeutjN00021aHa, mtr_invalid 2UM9tutiJbCFXtlXE00021aHb
    - probe 0 (Lyon, FR AS2027, eyeball, in-target): SECURE (Upstream Filtered) (drop point named as AS13335); valid path [2027, 13335], invalid path [2027]
- **AS6799 Ote SA (Hellenic Telecommunications Orga** (4.7 days apart)
  - Atlas: SECURE (Verified Active) (2026-12-02; origin ruled out: SECURE (Verified Active)); trace_valid 247591012, trace_invalid 247591015; probe verdicts {'SECURE (Target Filtered)': 3, 'INCONCLUSIVE (Off-Path)': 2}; Target Filtered probes stored with an empty invalid path: 0 of 3
  - Globalping: VULNERABLE (2026-11-28; origin ruled out: SECURE (Verified Active)); mtr_valid 20Vjl34j8Ojs3Sw5y00021aHa, mtr_invalid 2G8rX12FsD5HchufF00021aHa
    - probe 0 (Gerakini, GR AS29247, eyeball, customer): INCONCLUSIVE (Off-Path); valid path [13335], invalid path []
    - probe 1 (Rhodes, GR AS6799, eyeball, in-target): SECURE (Upstream Filtered) (drop point named as AS13335); valid path [6799, 13335], invalid path [6799]
- **AS6866 Cyprus Telecommunications Authority** (5.6 days apart)
  - Atlas: SECURE (Verified Active) (2026-12-03; origin ruled out: SECURE (Verified Active)); trace_valid 248101959, trace_invalid 248101961; probe verdicts {'INCONCLUSIVE (Off-Path)': 3, 'SECURE (Target Filtered)': 2}; Target Filtered probes stored with an empty invalid path: 0 of 2
  - Globalping: VULNERABLE (2026-11-28; origin ruled out: SECURE (Verified Active)); mtr_valid 2G1r99c9s6FeWkNEd00021aHa, mtr_invalid 25RLZrfJ43FSUjs5F00021aHa
    - probe 0 (Brussels, BE AS57169, datacenter, customer): INCONCLUSIVE (Off-Path); valid path [57169, 9009, 13335], invalid path [57169, 9009, 13335]
    - probe 1 (Dronten, NL AS202448, datacenter, customer): INCONCLUSIVE (Off-Path); valid path [202448, 50673, 13335], invalid path [202448, 50673, 13335]
    - probe 2 (Larnaca, CY AS216151, datacenter, customer): SECURE (Upstream Filtered) (drop point named as AS13335); valid path [216151, 6866, 13335], invalid path [216151, 6866]
- **AS8473 Bahnhof AB** (4.1 days apart)
  - Atlas: VULNERABLE (Partial Deployment) (2026-11-27; origin ruled out: SECURE (Verified Active)); trace_valid 245314424, trace_invalid 245314425; probe verdicts {'INCONCLUSIVE (Off-Path)': 3, 'SECURE (Target Filtered)': 1, 'SECURE (Upstream Filtered)': 1}; Target Filtered probes stored with an empty invalid path: 1 of 1
  - Globalping: SECURE (Verified Active) (2026-12-01; origin ruled out: SECURE (Verified Active)); mtr_valid 2FXvJS9WmqsnixVYO00021bfq, mtr_invalid 2JLVHxY8uIIHCGr4C00021bfr
    - probe 0 (Stockholm, SE AS8473, eyeball, in-target): SECURE (Target Filtered); valid path [8473, 13335], invalid path [8473]
    - probe 1 (Alingsas, SE AS8473, eyeball, in-target): SECURE (Target Filtered); valid path [8473, 13335], invalid path [8473]
    - probe 2 (Vendelso, SE AS8473, eyeball, in-target): SECURE (Target Filtered); valid path [8473, 13335], invalid path [8473]
- **AS9304 HGC Global Communications Limited** (0.0 days apart)
  - Atlas: SECURE (Verified Active) (2026-12-01; origin ruled out: SECURE (Verified Active)); trace_valid 247008623, trace_invalid 247008624; probe verdicts {'INCONCLUSIVE (Off-Path)': 4, 'SECURE (Target Filtered)': 1}; Target Filtered probes stored with an empty invalid path: 0 of 1
  - Globalping: VULNERABLE (2026-12-01; origin ruled out: VULNERABLE); mtr_valid 2fu0OlaTme0tlF4RU00021bfg, mtr_invalid 2FiPwnOI6tmG3TzzA00021bfh
    - probe 0 (Hong Kong, HK AS141766, datacenter, customer): VULNERABLE; valid path [141766, 9304, 13335], invalid path [141766, 9304, 13335]
    - probe 1 (Hong Kong, HK AS9304, eyeball, in-target): VULNERABLE; valid path [9304, 13335], invalid path [9304, 13335]
    - probe 2 (Hong Kong, HK AS4658, eyeball, customer): INCONCLUSIVE (Probe Down); valid path [], invalid path []; no data: invalid result has no answering hop
- **AS9790 Two Degrees Networks Limited** (0.4 days apart)
  - Atlas: SECURE (Verified Active) (2026-11-27; origin ruled out: SECURE (Verified Active)); trace_valid 245316015, trace_invalid 245316017; probe verdicts {'SECURE (Target Filtered)': 2, 'INCONCLUSIVE (Off-Path)': 2, 'INCONCLUSIVE (Probe Down)': 1}; Target Filtered probes stored with an empty invalid path: 2 of 2
  - Globalping: VULNERABLE (2026-11-28; origin ruled out: VULNERABLE (Partial Deployment)); mtr_valid 2XhJYJh48VnAfBPGI00021aHX, mtr_invalid 27B5fk8pIkVLOun0K00021aHY
    - probe 0 (Paraparaumu, NZ AS58666, eyeball, customer): INCONCLUSIVE (Off-Path); valid path [13335], invalid path [13335]
    - probe 1 (Christchurch, NZ AS140220, eyeball, customer): SECURE (Upstream Filtered); valid path [9790, 2906, 13335], invalid path [9790, 4826]
    - probe 2 (Clive, NZ AS9790, eyeball, in-target): SECURE (Upstream Filtered) (drop point named as AS13335); valid path [9790, 13335], invalid path [9790]
- **AS11845 Vox Telecom Ltd** (6.7 days apart)
  - Atlas: SECURE (Verified Active) (2026-12-04; origin ruled out: SECURE (Verified Active)); trace_valid 248658605, trace_invalid 248658606; probe verdicts {'SECURE (Target Filtered)': 2}; Target Filtered probes stored with an empty invalid path: 0 of 2
  - Globalping: VULNERABLE (2026-11-28; origin ruled out: SECURE (Verified Active)); mtr_valid 20wvBvSMBZMTOhM2f00021aHY, mtr_invalid 2QLiTUVyRyy1tYQWc00021aHY
    - probe 0 (Cape Town, ZA AS11845, eyeball, in-target): SECURE (Upstream Filtered) (drop point named as AS13335); valid path [11845, 13335], invalid path [11845]
- **AS12912 T-Mobile Polska S.A.** (0.3 days apart)
  - Atlas: SECURE (Verified Active) (2026-11-27; origin ruled out: SECURE (Verified Active)); trace_valid 245333349, trace_invalid 245333350; probe verdicts {'INCONCLUSIVE (Off-Path)': 4, 'SECURE (Target Filtered)': 1}; Target Filtered probes stored with an empty invalid path: 0 of 1
  - Globalping: VULNERABLE (2026-11-28; origin ruled out: VULNERABLE); mtr_valid 2Np1UzYAiTeqmjL2y00021aHX, mtr_invalid 2T0cLAiC49kvGbJZQ00021aHX
    - probe 0 (Bytom, PL AS12912, eyeball, in-target): INCONCLUSIVE (Off-Path); valid path [13335], invalid path [13335]
    - probe 1 (Piotrkow Trybunalski, PL AS12912, eyeball, in-target): VULNERABLE; valid path [12912, 13335], invalid path [12912, 13335]

## Hop ASNs: Globalping's against the local mapping

2,603 public hops carried a Globalping ASN; 18 differed from the local mapping (PeeringDB IX LAN holder, else iptoasn).

| local | Globalping | on an IX LAN | hops |
|---|---|---|---|
| 13335 | 8240 | yes | 2 |
| 135478 | 4787 | no | 2 |
| 38731 | 7552 | no | 2 |
| 24445 | 9808 | no | 2 |
| 41075 | 29278 | no | 2 |
| 13335 | 10217 | yes | 1 |
| 29580 | 8717 | no | 1 |
| 13335 | 513 | yes | 1 |
| 9121 | 47331 | no | 1 |
| 13335 | 12129 | yes | 1 |
| 262448 | 396509 | no | 1 |
| 30081 | 23352 | no | 1 |
| 13335 | 29076 | yes | 1 |
