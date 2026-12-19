    [*] Loading Global Audit for JP...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: JP (Japan)
    ====================================================================================================
    Total Networks:      969
    Total Cone Gravity:  2,177
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   206 (21.3%) -> Protects 52.2% of Traffic
    VULNERABLE NETWORKS:       510 (52.6%) -> Exposes  29.4% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        432 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict   112 (25.9%)   IPv6 verdict   131 (30.3%)
      VULNERABLE main verdict   303 (70.1%)   IPv6 verdict   288 (66.7%)

    ====================================================================================================
     THE JP CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS2497   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 453      | 90%    | Internet Initiative Japan Inc.
    AS17676  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 441      | 93%    | SoftBank Corp.
    AS139341 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 342      | -      | WeChat/QQ CDN
    AS2516   | REGRESSED                      | REGRESSED                      | 253      | 0%     | KDDI Corporation
    AS2907   | INCONSISTENT                   | INCONSISTENT                   | 114      | 25%    | Science Information Network
    AS4713   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 87       | 81%    | NTT Communications Corporation (OCN)
    AS2519   | REGRESSED                      | REGRESSED                      | 87       | 0%     | ARTERIA Networks Corporation
    AS138997 | REGRESSED                      | REGRESSED                      | 41       | 0%     | Eons Data Communications Limited
    AS2518   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 40       | 79%    | BIGLOBE Inc.
    AS10010  | REGRESSED                      | REGRESSED                      | 38       | 4%     | TOKAI Communications Corporation
    AS59105  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 28       | -      | Home NOC Operators Group
    AS150369 | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 18       | -      | TelHi Corporation
    AS9824   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 16       | 81%    | JCOM Co., Ltd.
    AS7529   | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 15       | -      | GMO NetIRD, Inc.
    AS2500   | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 14       | -      | WIDE Project
    AS153371 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 13       | 4%     | BACK WAVES LIMITED
    AS7679   | REGRESSED                      | REGRESSED                      | 12       | 0%     | QTnet,Inc.
    AS38074  | VULNERABLE                     | VULNERABLE                     | 12       | -      | SDCC Japan-West Area
    AS59103  | REGRESSED                      | REGRESSED                      | 11       | -      | SoftEther Corporation
    AS9354   | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 11       | 84%    | Community Network Center Inc.

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to JP?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS2497   | 162        | ACTIVE LOCAL ROV               | Internet Initiative Japan Inc.
    #2   | AS17676  | 148        | ACTIVE LOCAL ROV               | SoftBank Corp.
    #3   | AS2516   | 111        | REGRESSED                      | KDDI Corporation
    #4   | AS2907   | 95         | INCONSISTENT                   | Science Information Network
    #5   | AS4713   | 84         | ACTIVE LOCAL ROV               | NTT Communications Corporation (OCN)
    #6   | AS2914   | 77         | CORE: ACTIVE PROTECTOR         | NTT America, Inc.
    #7   | AS2519   | 71         | REGRESSED                      | ARTERIA Networks Corporation
    #8   | AS6939   | 34         | ACTIVE (Atlas Verified)        | Hurricane Electric LLC
    #9   | AS2518   | 33         | ACTIVE LOCAL ROV               | BIGLOBE Inc.
    #10  | AS10010  | 32         | REGRESSED                      | TOKAI Communications Corporation
    #11  | AS4637   | 27         | ACTIVE LOCAL ROV               | Telstra International Limited
    #12  | AS9607   | 19         | PASSIVE (Clean Pipe)           | BroadBand Tower, Inc.
    #13  | AS9824   | 19         | ACTIVE LOCAL ROV               | JCOM Co., Ltd.
    #14  | AS7670   | 19         | REGRESSED                      | Enecom,Inc.
    #15  | AS174    | 17         | CORE: ACTIVE PROTECTOR         | Cogent Communications, LLC
    #16  | AS59105  | 17         | ACTIVE LOCAL ROV               | Home NOC Operators Group
    #17  | AS3356   | 16         | CORE: ACTIVE PROTECTOR         | Lumen (Level 3)
    #18  | AS59103  | 16         | REGRESSED                      | SoftEther Corporation
    #19  | AS7529   | 16         | PASSIVE (Clean Pipe)           | GMO NetIRD, Inc.
    #20  | AS2500   | 15         | PASSIVE (Clean Pipe)           | WIDE Project

    ====================================================================================================
     IPv6 DIFFERENCES (JP networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS138968 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | rainbow network limited
    AS2515   | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | Japan Network Information Center
    AS139076 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | EnjoyVC Japan Corporation
    AS152645 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Flextech Inc.
    AS151374 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | IX-layers, Inc.
    AS150445 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Getechbrothers
    AS24284  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | CyberAgent, Inc.
    AS23780  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/3            | CTB Media Inc.
    AS23748  | PROVIDER UNKNOWN (In BGP)      | STUB: VULNERABLE               | 1/1            | Cat Networks K.K.
    AS4680   | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Mitsubishi Electric Information Network 
    AS7665   | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Okayama Prefectural Government
    AS7674   | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | NTT DOCOMO BUSINESS, Inc
    AS3258   | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | xTom Japan
    AS17937  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | NIKKEI ADVANCED SYSTEMS INC.
    AS18135  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/3            | BTV CO.,LTD.
    AS18097  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | D.C.N. Corporation
    AS63793  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Japan OPS Better Co., Ltd.
    AS59098  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Mamireimu Net Work's
    AS37922  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Diversitymedia Co.,Ltd.
    AS37918  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | NTT, Inc.
