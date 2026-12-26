    [*] Loading Global Audit for PK...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: PK (Pakistan)
    ====================================================================================================
    Total Networks:      482
    Total Cone Gravity:  606
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):    15 ( 3.1%) -> Protects 3.3% of Traffic
    VULNERABLE NETWORKS:       300 (62.2%) -> Exposes  72.8% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        110 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict     4 ( 3.6%)   IPv6 verdict     5 ( 4.5%)
      VULNERABLE main verdict   104 (94.5%)   IPv6 verdict   104 (94.5%)

    ====================================================================================================
     THE PK CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS17557  | REGRESSED                      | REGRESSED                      | 227      | 0%     | Pakistan Telecommunication Company Limit
    AS38193  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 138      | 1%     | Transworld Associates (Pvt.) Ltd.
    AS138423 | REGRESSED                      | REGRESSED                      | 47       | 1%     | CMPak Limited
    AS38264  | REGRESSED                      | REGRESSED                      | 37       | 1%     | Wateen Telecom
    AS58470  | REGRESSED                      | REGRESSED                      | 31       | 0%     | Jazz Pakistan
    AS9541   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 20       | 72%    | Cyber Internet Services (Pvt) Ltd.
    AS139820 | REGRESSED                      | REGRESSED                      | 15       | 0%     | HG TELECOMMUNICATION PRIVATE LIMITED
    AS135523 | REGRESSED                      | REGRESSED                      | 15       | 1%     | Multinet Broadband
    AS23674  | REGRESSED                      | REGRESSED                      | 15       | 0%     | Nayatel (Pvt) Ltd
    AS138655 | REGRESSED                      | REGRESSED                      | 10       | 0%     | Trans World Enterprise Services (Private
    AS24499  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 7        | 1%     | Telenor Pakistan
    AS132165 | REGRESSED                      | REGRESSED                      | 6        | 0%     | Connect Communications
    AS139088 | REGRESSED                      | REGRESSED                      | 6        | 1%     | TUFA Telecommunication (PVT) LTD.
    AS141031 | REGRESSED                      | REGRESSED                      | 5        | 0%     | Connect Communication
    AS23750  | REGRESSED                      | REGRESSED                      | 5        | 0%     | GERRYS INFORMATION TECHNOLOGY PVT LTD.
    AS9260   | REGRESSED                      | REGRESSED                      | 3        | 1%     | Multinet Pakistan Pvt. Ltd.
    AS131471 | UNRELIABLE                     | UNRELIABLE                     | 2        | 67%    | Login.Me (Pvt) Ltd
    AS133495 | REGRESSED                      | REGRESSED                      | 2        | 0%     | Vision telecom Private limited
    AS138926 | REGRESSED                      | REGRESSED                      | 2        | 0%     | Netpoint IT & Communications Pvt. Ltd
    AS140607 | VULNERABLE                     | VULNERABLE                     | 2        | 10%    | Sign In (PVT) LTD

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to PK?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS17557  | 80         | REGRESSED                      | Pakistan Telecommunication Company Limit
    #2   | AS38193  | 71         | PARTIAL: VULNERABLE (Mixed)    | Transworld Associates (Pvt.) Ltd.
    #3   | AS138423 | 36         | REGRESSED                      | CMPak Limited
    #4   | AS38264  | 35         | REGRESSED                      | Wateen Telecom
    #5   | AS58470  | 21         | REGRESSED                      | Jazz Pakistan
    #6   | AS9541   | 15         | ACTIVE LOCAL ROV               | Cyber Internet Services (Pvt) Ltd.
    #7   | AS135523 | 14         | REGRESSED                      | Multinet Broadband
    #8   | AS24499  | 13         | PARTIAL: VULNERABLE (Mixed)    | Telenor Pakistan
    #9   | AS138655 | 13         | REGRESSED                      | Trans World Enterprise Services (Private
    #10  | AS139820 | 9          | REGRESSED                      | HG TELECOMMUNICATION PRIVATE LIMITED
    #11  | AS132165 | 8          | REGRESSED                      | Connect Communications
    #12  | AS23966  | 7          | REGRESSED                      | LINKdotNET Telecom Limited
    #13  | AS9260   | 7          | REGRESSED                      | Multinet Pakistan Pvt. Ltd.
    #14  | AS23750  | 7          | REGRESSED                      | GERRYS INFORMATION TECHNOLOGY PVT LTD.
    #15  | AS23674  | 6          | REGRESSED                      | Nayatel (Pvt) Ltd
    #16  | AS141031 | 5          | REGRESSED                      | Connect Communication
    #17  | AS131471 | 5          | UNRELIABLE                     | Login.Me (Pvt) Ltd
    #18  | AS138926 | 5          | REGRESSED                      | Netpoint IT & Communications Pvt. Ltd
    #19  | AS136969 | 5          | REGRESSED                      | KK Networks (Pvt) Ltd.
    #20  | AS8529   | 4          | PARTIAL: VULNERABLE (Mixed)    | Zain Omantel International FZ-LLC

    ====================================================================================================
     IPv6 DIFFERENCES (PK networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS24499  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Telenor Pakistan
    AS140941 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Full Time Hosting

Network names and tags: [bgp.tools](https://bgp.tools).
