        - Loading Cones from final_as_rank.csv... OK (88261 ASNs)
        - Loading Graph from data/downstream_graph.json... OK

    ====================================================================================================
     NEW ZEALAND ROUTING SECURITY — PROJECT REPORT (2026-12-13)
    ====================================================================================================
    Audit file:        rov_audit_v22_final.csv (written 2026-12-13)
    NZ networks:       678
    APNIC excluded:    2026-08-05 to 2026-08-18 (APNIC Labs test window lifted non-filtering NZ/AU networks); a daily reading is dropped
                       when its rolling window overlaps these dates.

    ====================================================================================================
     1. VERDICTS
    ====================================================================================================
    PARTIAL        12 networks ( 1.8%) | 35.9% of NZ cone gravity
    SECURE         46 networks ( 6.8%) | 10.4% of NZ cone gravity
    UNKNOWN       274 networks (40.4%) |  0.0% of NZ cone gravity
    VULNERABLE    346 networks (51.0%) | 53.7% of NZ cone gravity

    By verdict label:
      STUB: VULNERABLE                      329
      NOT ROUTED                            274
      STUB: PASSIVE (Clean Pipe)             34
      PARTIAL: VULNERABLE (Mixed)            12
      VULNERABLE                              7
      STUB: VOLATILE                          7
      STUB: UNRELIABLE                        4
      ACTIVE LOCAL ROV                        3
      VULNERABLE (Atlas Verified)             3
      PASSIVE (Clean Pipe)                    2
      INCONSISTENT                            1
      REGRESSED                               1
      UNRELIABLE                              1

    ====================================================================================================
     2. NZ TOP 20 NETWORKS BY CUSTOMER CONE
    ====================================================================================================
    ASN       | Name                       | Verdict                     |  Cone | APNIC% |      n | Atlas v4                 | Atlas v6
    --------------------------------------------------------------------------------------------------------------------------------------------
    AS9790    | Two Degrees Networks Limit | INCONSISTENT                |   108 |     95 | 23,434 | VULNERABLE (Partial De   | INCONCLUSIVE (stale)
    AS135069  | Feenix Communications Limi | PARTIAL: VULNERABLE (Mixed) |    67 |      0 |    214 | VULNERABLE (stale)       | VULNERABLE (stale)
    AS45177   | Devoli                     | REGRESSED                   |    48 |      0 |  7,534 | VULNERABLE (stale)       | INCONCLUSIVE (stale)
    AS4648    | Spark New Zealand          | PARTIAL: VULNERABLE (Mixed) |    41 |      0 |    111 | INCONCLUSIVE             | -
    AS61138   | Zappie Host LLC            | ACTIVE LOCAL ROV            |    35 |      - |      - | VULNERABLE (ATLAS Veri (stale) | -
    AS38022   | REANNZ National Research a | PARTIAL: VULNERABLE (Mixed) |    32 |     80 |    132 | INCONCLUSIVE (stale)     | INCONCLUSIVE (stale)
    AS4768    | One New Zealand Group Limi | VULNERABLE                  |    31 |      2 |    226 | INCONCLUSIVE             | -
    AS23838   | Solarix Networks Limited   | VULNERABLE (Atlas Verified) |    21 |      0 |    100 | VULNERABLE               | -
    AS18400   | Xtreme Networks Limited    | VULNERABLE                  |    16 |      0 |    102 | -                        | -
    AS24324   | Kordia Limited             | VULNERABLE (Atlas Verified) |    13 |      0 |    106 | VULNERABLE               | VULNERABLE (stale)
    AS4049    | CELLO GROUP LIMITED        | PARTIAL: VULNERABLE (Mixed) |    12 |      1 |    181 | INCONCLUSIVE (Divergen   | VULNERABLE (stale)
    AS56030   | Voyager Internet Ltd.      | VULNERABLE                  |    11 |      0 |    639 | VULNERABLE (stale)       | VULNERABLE (stale)
    AS4771    | Spark New Zealand Trading  | VULNERABLE (Atlas Verified) |     9 |      0 | 30,216 | VULNERABLE               | -
    AS23655   | 2degrees Networks Limited  | ACTIVE LOCAL ROV            |     8 |     91 |    592 | INCONCLUSIVE             | SECURE (Verified Activ (stale)
    AS151336  | Verge                      | PARTIAL: VULNERABLE (Mixed) |     5 |      0 |    140 | INCONCLUSIVE (stale)     | -
    AS17705   | InSPire Net Ltd            | PARTIAL: VULNERABLE (Mixed) |     5 |     86 |    543 | INCONCLUSIVE (stale)     | INCONCLUSIVE (stale)
    AS17492   | Vector Communications LTD. | VULNERABLE                  |     4 |      0 |    122 | -                        | -
    AS45267   | Lightwire LTD              | PARTIAL: VULNERABLE (Mixed) |     4 |      0 |    573 | VULNERABLE (stale)       | INCONCLUSIVE (stale)
    AS24183   | DTS LTD                    | PASSIVE (Clean Pipe)        |     4 |     98 |    122 | -                        | -
    AS45637   | UniFone New Zealand Ltd    | PARTIAL: VULNERABLE (Mixed) |     4 |      0 |    261 | -                        | -

    APNIC% and n: most recent daily reading with n >= 100 samples, test window excluded.

    ====================================================================================================
     2b. RIPE ATLAS DETAIL (per-probe outcomes for NZ networks with an Atlas result)
    ====================================================================================================
    AS9790    IPv4 Two Degrees Networks Limited VULNERABLE (Partial Deployment) (2026-12-12) msm: 252289048 252289049 252289050 252289051
                  3 x INCONCLUSIVE (Off-Path); 1 x SECURE (Target Filtered); 1 x SECURE (Upstream Filtered)
                  probe 1017031: no resolvable hop before the destination AS (probe's own AS not on the path)
    AS9790    IPv6 Two Degrees Networks Limited INCONCLUSIVE (2026-10-11) msm: 221361422 221361423 221361424 221361425
                  3 x INCONCLUSIVE (Off-Path); 2 x SECURE (Pre-Target Filtered)
                  probe 28226: invalid dropped at sibling AS23655 (SECURE (Pre-Target Filtered))
                  probe 1014480: invalid dropped at sibling AS23655 (SECURE (Pre-Target Filtered))
    AS135069  IPv4 Feenix Communications Limite VULNERABLE (2026-10-11) msm: 221358195 221358196 221358197 221358198
                  2 x INCONCLUSIVE (Off-Path); 1 x VULNERABLE
    AS135069  IPv6 Feenix Communications Limite VULNERABLE (2026-10-11) msm: 221364341 221364342 221364343 221364344
                  1 x INCONCLUSIVE (Off-Path); 1 x VULNERABLE
    AS45177   IPv4 Devoli                       VULNERABLE (2026-10-11) msm: 221355101 221355102 221355103 221355104
                  4 x INCONCLUSIVE (Off-Path); 1 x VULNERABLE
    AS45177   IPv6 Devoli                       INCONCLUSIVE (2026-10-11) msm: 221362002 221362003 221362004 221362005
                  2 x INCONCLUSIVE (Off-Path); 1 x SECURE (Pre-Target Filtered)
    AS4648    IPv4 Spark New Zealand            INCONCLUSIVE (2026-12-12) msm: 252283550 252283551 252283552 252283553
                  4 x INCONCLUSIVE (Off-Path)
                  probe 11172: routed via sibling AS4771, counted off-path
                  probe 25103: routed via sibling AS4771, counted off-path
    AS38022   IPv4 REANNZ National Research and INCONCLUSIVE (2026-10-11) msm: 221357489 221357490 221357491 221357492
                  1 x INCONCLUSIVE (Off-Path); 1 x SECURE (Pre-Target Filtered)
                  probe 61253: invalid dropped at sibling AS38299 (SECURE (Pre-Target Filtered))
    AS38022   IPv6 REANNZ National Research and INCONCLUSIVE (2026-10-11) msm: 221363379 221363381 221363383 221363385
                  1 x SECURE (Pre-Target Filtered)
                  probe 61253: invalid dropped at sibling AS38299 (SECURE (Pre-Target Filtered))
    AS4768    IPv4 One New Zealand Group Limite INCONCLUSIVE (2026-12-12) msm: 252283830 252283831 252283832 252283833
                  1 x INCONCLUSIVE (Off-Path)
    AS23838   IPv4 Solarix Networks Limited     VULNERABLE (2026-12-07) msm: 249707944 249707945 249707946 249707947
                  1 x VULNERABLE
    AS24324   IPv4 Kordia Limited               VULNERABLE (2026-12-06) msm: 249170722 249170723 249170724 249170725
                  1 x VULNERABLE
    AS24324   IPv6 Kordia Limited               VULNERABLE (2026-10-11) msm: 221364652 221364653 221364654 221364655
                  1 x VULNERABLE
    AS4049    IPv4 CELLO GROUP LIMITED          INCONCLUSIVE (Divergent) (2026-12-12) msm: 252282382 252282383 252282384 252282386
                  1 x INCONCLUSIVE (Off-Path); 1 x VULNERABLE (Bypass Route)
                  probe 21714: no resolvable hop before the destination AS (probe's own AS not on the path)
    AS4049    IPv6 CELLO GROUP LIMITED          VULNERABLE (2026-10-11) msm: 221364902 221364903 221364904 221364905
                  2 x VULNERABLE
    AS56030   IPv4 Voyager Internet Ltd.        VULNERABLE (2026-10-11) msm: 221360263 221360264 221360265 221360266
                  5 x VULNERABLE
    AS56030   IPv6 Voyager Internet Ltd.        VULNERABLE (2026-10-11) msm: 221365775 221365779 221365782 221365785
                  5 x VULNERABLE
    AS4771    IPv4 Spark New Zealand Trading Lt VULNERABLE (2026-12-12) msm: 252284087 252284088 252284089 252284091
                  2 x INCONCLUSIVE (Off-Path); 2 x VULNERABLE
                  probe 53909: no resolvable hop before the destination AS (probe's own AS not on the path)
                  probe 62811: no resolvable hop before the destination AS (probe's own AS not on the path)
    AS23655   IPv4 2degrees Networks Limited    INCONCLUSIVE (2026-12-07) msm: 249706327 249706328 249706329 249706330
                  4 x INCONCLUSIVE (Off-Path); 1 x INCONCLUSIVE (Target Boundary)
                  probe 1008416: routed via sibling AS9790, counted off-path
                  probe 28226: routed via sibling AS9790, counted off-path
                  probe 1015116: routed via sibling AS9790, counted off-path
                  probe 50866: routed via sibling AS9790, counted off-path
    AS23655   IPv6 2degrees Networks Limited    SECURE (Verified Active) (2026-10-11) msm: 221365326 221365327 221365328 221365329
                  2 x SECURE (Target Filtered)
    AS151336  IPv4 Verge                        INCONCLUSIVE (2026-10-11) msm: 221360707 221360708 221360710 221360711
                  1 x INCONCLUSIVE (Off-Path)
    AS17705   IPv4 InSPire Net Ltd              INCONCLUSIVE (2026-10-20) msm: 225373909 225373911 225373913 225373914
                  no probe returned results (measurements ran, see msm IDs)
    AS17705   IPv6 InSPire Net Ltd              INCONCLUSIVE (2026-10-11) msm: 221366187 221366188 221366189 221366190
                  no probe returned results (measurements ran, see msm IDs)
    AS45267   IPv4 Lightwire LTD                VULNERABLE (2026-10-11) msm: 221360932 221360933 221360934 221360935
                  1 x VULNERABLE
    AS45267   IPv6 Lightwire LTD                INCONCLUSIVE (2026-10-11) msm: 221366377 221366378 221366379 221366380
                  no probe returned results (measurements ran, see msm IDs)
    AS9500    IPv4 One New Zealand Group Limite INCONCLUSIVE (2026-12-12) msm: 252288445 252288447 252288448 252288449
                  4 x INCONCLUSIVE (Off-Path)
                  probe 27273: no resolvable hop before the destination AS (probe's own AS not on the path)
                  probe 2547: no resolvable hop before the destination AS (probe's own AS not on the path)
                  probe 25812: no resolvable hop before the destination AS (probe's own AS not on the path)
                  probe 52955: no resolvable hop before the destination AS (probe's own AS not on the path)
    AS9500    IPv6 One New Zealand Group Limite VULNERABLE (2026-10-11) msm: 221362879 221362880 221362881 221362882
                  1 x INCONCLUSIVE (Probe Down); 1 x VULNERABLE

    ====================================================================================================
     3. ROV TIMELINE, LAST 365 DAYS (APNIC, test window masked)
    ====================================================================================================
    States: FILTERING >= 95%, NOT FILTERING < 60%, else MIXED; a change needs 3 consecutive readings.

    AS9790    Two Degrees Networks Limited   started NOT FILTERING; now MIXED (95%, n=23,434, 2026-12-08)
                                            2026-08-25: NOT FILTERING -> FILTERING
                                            2026-12-04: FILTERING -> MIXED
                                            Atlas v4: VULNERABLE (Partial Deployment) (2026-12-12)
    AS45177   Devoli                         started FILTERING; now NOT FILTERING (0%, n=7,534, 2026-12-08)
                                            2026-07-06: FILTERING -> MIXED
                                            2026-07-15: MIXED -> FILTERING
                                            2026-07-22: FILTERING -> MIXED
                                            2026-07-28: MIXED -> NOT FILTERING
                                            Atlas v4: VULNERABLE (2026-10-11)
    AS55850   Mercury NZ Limited             started FILTERING; now MIXED (92%, n=9,003, 2026-12-08)
                                            2026-09-02: FILTERING -> MIXED
                                            2026-09-05: MIXED -> NOT FILTERING
                                            2026-10-22: NOT FILTERING -> FILTERING
                                            2026-10-30: FILTERING -> MIXED
                                            Atlas v4: VULNERABLE (2026-10-11)
    AS4771    Spark New Zealand Trading Ltd. started NOT FILTERING; now NOT FILTERING (0%, n=30,216, 2026-12-08)
                                            Atlas v4: VULNERABLE (2026-12-12)
    AS4648    Spark New Zealand              started NOT FILTERING; now NOT FILTERING (0%, n=111, 2026-11-17)
                                            Atlas v4: INCONCLUSIVE (2026-12-12)
    AS9500    One New Zealand Group Limited  started NOT FILTERING; now NOT FILTERING (0%, n=17,186, 2026-12-08)
                                            Atlas v4: INCONCLUSIVE (2026-12-12)
    AS4768    One New Zealand Group Limited  started NOT FILTERING; now NOT FILTERING (2%, n=226, 2026-12-08)
                                            Atlas v4: INCONCLUSIVE (2026-12-12)
    AS38022   REANNZ National Research and E started MIXED; now MIXED (80%, n=132, 2026-07-29 — OLD READING)
                                            Atlas v4: INCONCLUSIVE (2026-10-11)

    Change dates are the first day the new state held. Readings whose window overlaps the
    test window are masked, so a change during 5-24 Aug (7-day window) shows as the first
    unmasked day; confirm such dates with Atlas.

    APNIC measures what users of the network see: filtering inherited from an upstream
    counts the same as local ROV. The Atlas verdicts above test the network itself.

    ====================================================================================================
     4. MEASUREMENT COVERAGE
    ====================================================================================================
    RIPE Atlas (from reports/nz_probe_gap.csv):
      probe inside network (IPv4 / IPv6): 30 / 19 of 678
      testable via a direct customer:     10
      not testable over IPv4:             638

    APNIC Labs:
      any APNIC score:                    36 of 678
      reading with n>=100 in last 30 days: 31 of 678
      APNIC samples come from ad impressions, so networks with few end users
      (research, enterprise, wholesale transit) get few or no readings.
      Largest networks with no APNIC score: AS61138 Zappie Host LLC, AS38022 REANNZ National Rese, AS23838 Solarix Networks Lim, AS18400 Xtreme Networks Limi, AS151336 Verge, AS17492 Vector Communication, AS24183 DTS LTD, AS58666 Vorco, AS55785 ISP Limited, AS132040 Vital Data Ltd

    ====================================================================================================
     5. METHOD LIMITS
    ====================================================================================================
    Siblings: the topology treats each AS separately. CAIDA AS-to-organisation data puts
    302 NZ ASes in 70 multi-AS organisations, including:
      Two Degrees Mobile Limited               AS4610, AS9503, AS9790, AS9889, AS17474, AS17656 (+27 more)
      Feenix Communications Limited            AS132809, AS135069
      Spark Ventures                           AS2569, AS2570, AS4648, AS4771, AS4834, AS9325 (+12 more)
      Devoli LTD                               AS9727, AS45177, AS56171, AS58443, AS132048, AS132391 (+3 more)
      One New Zealand Group Limited            AS4763, AS4768, AS7657, AS7714, AS9345, AS9445 (+13 more)
      Research and Education Advanced Network  AS38018, AS38022, AS38299, AS38300, AS38492, AS38711 (+11 more)
      Solarix Networks Limited                 AS23838, AS24192, AS38477, AS45459, AS46075, AS58583 (+2 more)
      Xtreme Networks Limited                  AS18400, AS132870

    Inferred topology: of 83 AS adjacencies on NZ Atlas valid-path traceroutes,
    17 (20%) match an inferred provider-customer link. The rest are peering, IXP
    or links the valley-free inference missed; customer cones are built only from inferred links.

    IPv6: forensic tests can now run over IPv6 (batch_verify_smart_v4.py --af 6);
    networks without an IPv6 Atlas result above are IPv4-tested only.

    Customer routes: the isbgpsafeyet beacon is reached via peers and transit. No test here
    shows whether a network applies ROV to routes learned from its own customers.

    [*] Per-network verdicts: reports/nz_verdicts.csv (678 rows)
