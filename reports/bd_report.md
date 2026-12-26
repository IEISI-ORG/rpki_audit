    [*] Loading Global Audit for BD...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: BD (Bangladesh)
    ====================================================================================================
    Total Networks:      2,046
    Total Cone Gravity:  3,373
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):    30 ( 1.5%) -> Protects 1.0% of Traffic
    VULNERABLE NETWORKS:      1518 (74.2%) -> Exposes  87.6% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        555 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict     7 ( 1.3%)   IPv6 verdict    11 ( 2.0%)
      VULNERABLE main verdict   542 (97.7%)   IPv6 verdict   540 (97.3%)

    ====================================================================================================
     THE BD CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS58717  | REGRESSED                      | REGRESSED                      | 928      | 0%     | Summit Communications Ltd
    AS10075  | REGRESSED                      | REGRESSED                      | 444      | 0%     | Fiber@Home Global Limited
    AS139009 | REGRESSED                      | REGRESSED                      | 349      | 0%     | Windstream Communication Limited
    AS58682  | REGRESSED                      | REGRESSED                      | 259      | 0%     | Level3 Carrier Ltd.
    AS150178 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 191      | -      | EXABYTE LTD
    AS58715  | REGRESSED                      | REGRESSED                      | 180      | 0%     | EARTH TELECOMMUNICATION (Pvt) LTD.
    AS17494  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 82       | 0%     | Bangladesh Telegraph & Telephone Board
    AS139901 | REGRESSED                      | REGRESSED                      | 75       | 0%     | Apple Communication Ltd.
    AS150748 | REGRESSED                      | REGRESSED                      | 61       | 0%     | Gmax
    AS58656  | REGRESSED                      | REGRESSED                      | 59       | 0%     | bdHUB Limited
    AS149765 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 58       | 0%     | Coronet Corporation Limited
    AS137491 | REGRESSED                      | REGRESSED                      | 51       | 0%     | Peerex Networks Ltd
    AS23688  | REGRESSED                      | REGRESSED                      | 48       | 0%     | Link3 Technologies Ltd.
    AS149994 | VULNERABLE                     | VULNERABLE                     | 43       | 86%    | Rego Communications Ltd
    AS58945  | REGRESSED                      | REGRESSED                      | 40       | 0%     | Virgo Communication Ltd
    AS63961  | VOLATILE                       | VOLATILE                       | 33       | 96%    | Bangladesh Research and Education Networ
    AS24323  | REGRESSED                      | REGRESSED                      | 32       | 0%     | aamra networks limited
    AS141731 | REGRESSED                      | REGRESSED                      | 30       | 0%     | Max Hub Limited
    AS23956  | REGRESSED                      | REGRESSED                      | 28       | 0%     | AmberIT Limited
    AS38203  | REGRESSED                      | REGRESSED                      | 26       | 2%     | ADN Telecom Ltd.

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to BD?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS58717  | 449        | REGRESSED                      | Summit Communications Ltd
    #2   | AS139009 | 171        | REGRESSED                      | Windstream Communication Limited
    #3   | AS10075  | 159        | REGRESSED                      | Fiber@Home Global Limited
    #4   | AS58682  | 153        | REGRESSED                      | Level3 Carrier Ltd.
    #5   | AS150178 | 120        | PARTIAL: VULNERABLE (Mixed)    | EXABYTE LTD
    #6   | AS58715  | 81         | REGRESSED                      | EARTH TELECOMMUNICATION (Pvt) LTD.
    #7   | AS139901 | 71         | REGRESSED                      | Apple Communication Ltd.
    #8   | AS137491 | 65         | REGRESSED                      | Peerex Networks Ltd
    #9   | AS149994 | 59         | VULNERABLE                     | Rego Communications Ltd
    #10  | AS17494  | 52         | PARTIAL: VULNERABLE (Mixed)    | Bangladesh Telegraph & Telephone Board
    #11  | AS58656  | 49         | REGRESSED                      | bdHUB Limited
    #12  | AS150748 | 44         | REGRESSED                      | Gmax
    #13  | AS58945  | 40         | REGRESSED                      | Virgo Communication Ltd
    #14  | AS141731 | 40         | REGRESSED                      | Max Hub Limited
    #15  | AS140684 | 38         | NOT ROUTED                     | Bangladesh Internet Exchange Trust
    #16  | AS23688  | 38         | REGRESSED                      | Link3 Technologies Ltd.
    #17  | AS24323  | 35         | REGRESSED                      | aamra networks limited
    #18  | AS63961  | 33         | VOLATILE                       | Bangladesh Research and Education Networ
    #19  | AS132602 | 32         | PARTIAL: VULNERABLE (Mixed)    | Bangladesh Submarine Cable Company Limit
    #20  | AS149765 | 30         | PARTIAL: VULNERABLE (Mixed)    | Coronet Corporation Limited

    ====================================================================================================
     IPv6 DIFFERENCES (BD networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS17806  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 3/3            | Mango Teleservices
    AS139931 | PROVIDER UNKNOWN (In BGP)      | STUB: PASSIVE (Clean Pipe)     | 0/1            | Bangladesh Submarine Cable Company Limit
    AS154903 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Exim Synergy Pvt. Ltd
    AS135524 | STUB: UNRELIABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | university of dhaka
    AS136004 | STUB: UNRELIABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | University of Rajshahi

Network names and tags: [bgp.tools](https://bgp.tools).
