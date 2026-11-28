    [*] Loading Global Audit for NP...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: NP (Nepal)
    ====================================================================================================
    Total Networks:      209
    Total Cone Gravity:  181
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):     1 ( 0.5%) -> Protects 0.0% of Traffic
    VULNERABLE NETWORKS:       149 (71.3%) -> Exposes  77.3% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        74 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict     1 ( 1.4%)   IPv6 verdict     1 ( 1.4%)
      VULNERABLE main verdict    71 (95.9%)   IPv6 verdict    73 (98.6%)

    ====================================================================================================
     THE NP CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS17501  | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 35       | 0%     | WorldLink Communications Pvt Ltd
    AS45274  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 32       | -      | WorldLink International Transit Services
    AS4007   | VULNERABLE                     | VULNERABLE                     | 31       | 0%     | Subisu Cablenet (Pvt) Ltd, Baluwatar, Ka
    AS45650  | REGRESSED                      | REGRESSED                      | 26       | 0%     | VIA NET COMMUNICATION LTD.
    AS141047 | VULNERABLE                     | VULNERABLE                     | 10       | 1%     | Nepal Digital Service Pvt. Ltd.
    AS148979 | VULNERABLE                     | VULNERABLE                     | 9        | -      | Fiberworld Communication Pvt. Ltd.
    AS139922 | Unverified (Transit/Peer?)     | VULNERABLE                     | 9        | 0%     | DISH MEDIA NETWORK PUBLIC LIMITED
    AS141767 | VULNERABLE                     | VULNERABLE                     | 7        | 1%     | C G Communications Ltd
    AS38565  | VULNERABLE                     | VULNERABLE                     | 6        | 0%     | Ncell Pvt. Ltd.
    AS23752  | REGRESSED                      | REGRESSED                      | 5        | 0%     | Nepal Telecommunications Corporation, In
    AS58504  | REGRESSED                      | REGRESSED                      | 5        | 0%     | TECHMINDS NETWORKS PVT. LTD.
    AS151396 | VULNERABLE                     | VULNERABLE                     | 4        | 0%     | Sajilo Net Pvt Ltd
    AS55915  | REGRESSED                      | REGRESSED                      | 1        | 0%     | Classic Tech Pvt. Ltd.
    AS24550  | REGRESSED                      | REGRESSED                      | 1        | 0%     | Websurfer Nepal Internet Service Provide
    AS140324 | STUB: VULNERABLE               | -                              | 0        | -      | Airlink Communication Service Provider P
    AS140050 | STUB: VULNERABLE               | STUB: VULNERABLE               | 0        | -      | Next Geekers Pvt. Ltd.
    AS140072 | STUB: VULNERABLE               | STUB: VULNERABLE               | 0        | 0%     | Fiberworld Communication Pvt.ltd
    AS140840 | STUB: VULNERABLE               | STUB: VULNERABLE               | 0        | -      | L.D Infinity Pvt Ltd
    AS140948 | STUB: VULNERABLE               | -                              | 0        | 0%     | Neo Link Pvt. Ltd.
    AS140989 | STUB: VULNERABLE               | STUB: VULNERABLE               | 0        | 0%     | Broad Band Nepal Pvt. Ltd.

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to NP?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS17501  | 31         | VULNERABLE (Atlas Verified)    | WorldLink Communications Pvt Ltd
    #2   | AS4007   | 28         | VULNERABLE                     | Subisu Cablenet (Pvt) Ltd, Baluwatar, Ka
    #3   | AS45274  | 24         | PARTIAL: VULNERABLE (Mixed)    | WorldLink International Transit Services
    #4   | AS141047 | 18         | VULNERABLE                     | Nepal Digital Service Pvt. Ltd.
    #5   | AS45650  | 16         | REGRESSED                      | VIA NET COMMUNICATION LTD.
    #6   | AS148979 | 11         | VULNERABLE                     | Fiberworld Communication Pvt. Ltd.
    #7   | AS139922 | 9          | Unverified (Transit/Peer?)     | DISH MEDIA NETWORK PUBLIC LIMITED
    #8   | AS9498   | 7          | REGRESSED                      | Bharti Airtel Ltd.
    #9   | AS58504  | 5          | REGRESSED                      | TECHMINDS NETWORKS PVT. LTD.
    #10  | AS141767 | 4          | VULNERABLE                     | C G Communications Ltd
    #11  | AS151396 | 4          | VULNERABLE                     | Sajilo Net Pvt Ltd
    #12  | AS45157  | 4          | STUB: VULNERABLE               | Mercantile International Transit Service
    #13  | AS38565  | 4          | VULNERABLE                     | Ncell Pvt. Ltd.
    #14  | AS132799 | 3          | STUB: VULNERABLE               | DISH MEDIA NETWORK PUBLIC LIMITED
    #15  | AS24550  | 3          | REGRESSED                      | Websurfer Nepal Internet Service Provide
    #16  | AS6453   | 2          | CORE: ACTIVE PROTECTOR         | TATA Communications (America) Inc
    #17  | AS55427  | 2          | STUB: VULNERABLE               | Broadlink Nepal
    #18  | AS45353  | 2          | STUB: VULNERABLE               | NITC: IT Agency of Government of Nepal
    #19  | AS55915  | 2          | REGRESSED                      | Classic Tech Pvt. Ltd.
    #20  | AS23752  | 2          | REGRESSED                      | Nepal Telecommunications Corporation, In

    ====================================================================================================
     IPv6 DIFFERENCES (NP networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS45274  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | WorldLink International Transit Services
    AS139922 | Unverified (Transit/Peer?)     | VULNERABLE                     | 1/1            | DISH MEDIA NETWORK PUBLIC LIMITED
