    [*] Loading Global Audit for JP...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: JP (Japan)
    ====================================================================================================
    Total Networks:      986
    Total Cone Gravity:  1,733
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   207 (21.0%) -> Protects 61.9% of Traffic
    VULNERABLE NETWORKS:       516 (52.3%) -> Exposes  33.1% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        434 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict   109 (25.1%)   IPv6 verdict   129 (29.7%)
      VULNERABLE main verdict   309 (71.2%)   IPv6 verdict   294 (67.7%)

    ====================================================================================================
     THE JP CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS2497   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 447      | 89%    | Internet Initiative Japan Inc.
    AS17676  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 422      | 93%    | SoftBank Corp.
    AS2516   | REGRESSED                      | REGRESSED                      | 221      | 0%     | KDDI Corporation
    AS2907   | INCONSISTENT                   | INCONSISTENT                   | 116      | 23%    | Science Information Network
    AS4713   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 95       | 81%    | NTT Communications Corporation (OCN)
    AS2519   | REGRESSED                      | REGRESSED                      | 87       | 0%     | ARTERIA Networks Corporation
    AS10010  | REGRESSED                      | REGRESSED                      | 38       | 3%     | TOKAI Communications Corporation
    AS2518   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 38       | 79%    | BIGLOBE Inc.
    AS59105  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 26       | -      | Home NOC Operators Group
    AS150369 | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 18       | -      | TelHi Corporation
    AS9824   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 16       | 81%    | JCOM Co., Ltd.
    AS7529   | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 15       | -      | GMO NetIRD, Inc.
    AS2500   | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 14       | -      | WIDE Project
    AS59103  | REGRESSED                      | REGRESSED                      | 12       | -      | SoftEther Corporation
    AS38074  | VULNERABLE                     | VULNERABLE                     | 12       | -      | SDCC Japan-West Area
    AS7679   | REGRESSED                      | REGRESSED                      | 12       | 0%     | QTnet,Inc.
    AS7670   | REGRESSED                      | REGRESSED                      | 11       | 0%     | Enecom,Inc.
    AS9354   | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 11       | 83%    | Community Network Center Inc.
    AS214675 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 10       | -      | Hidenori Matsuo
    AS17511  | REGRESSED                      | REGRESSED                      | 8        | 1%     | OPTAGE Inc.

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to JP?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS2497   | 164        | ACTIVE LOCAL ROV               | Internet Initiative Japan Inc.
    #2   | AS17676  | 143        | ACTIVE LOCAL ROV               | SoftBank Corp.
    #3   | AS2516   | 112        | REGRESSED                      | KDDI Corporation
    #4   | AS2907   | 95         | INCONSISTENT                   | Science Information Network
    #5   | AS2914   | 82         | CORE: ACTIVE PROTECTOR         | NTT America, Inc.
    #6   | AS4713   | 81         | ACTIVE LOCAL ROV               | NTT Communications Corporation (OCN)
    #7   | AS2519   | 71         | REGRESSED                      | ARTERIA Networks Corporation
    #8   | AS6939   | 35         | ACTIVE (Atlas Verified)        | Hurricane Electric LLC
    #9   | AS4637   | 34         | VOLATILE                       | Telstra International Limited
    #10  | AS2518   | 34         | ACTIVE LOCAL ROV               | BIGLOBE Inc.
    #11  | AS10010  | 32         | REGRESSED                      | TOKAI Communications Corporation
    #12  | AS3356   | 20         | CORE: ACTIVE PROTECTOR         | Lumen (Level 3)
    #13  | AS9607   | 19         | PASSIVE (Clean Pipe)           | BroadBand Tower, Inc.
    #14  | AS9824   | 19         | ACTIVE LOCAL ROV               | JCOM Co., Ltd.
    #15  | AS7670   | 19         | REGRESSED                      | Enecom,Inc.
    #16  | AS2500   | 17         | PASSIVE (Clean Pipe)           | WIDE Project
    #17  | AS59105  | 17         | PARTIAL: VULNERABLE (Mixed)    | Home NOC Operators Group
    #18  | AS7529   | 17         | PARTIAL: VULNERABLE (Mixed)    | GMO NetIRD, Inc.
    #19  | AS174    | 16         | INCONSISTENT                   | Cogent Communications, LLC
    #20  | AS8220   | 16         | ACTIVE LOCAL ROV               | COLT

    ====================================================================================================
     IPv6 DIFFERENCES (JP networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS59105  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | Home NOC Operators Group
    AS138968 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | rainbow network limited
    AS2515   | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | Japan Network Information Center
    AS139076 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | EnjoyVC Japan Corporation
    AS152645 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Flextech Inc.
    AS151374 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | IX-layers, Inc.
    AS24284  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | CyberAgent, Inc.
    AS23748  | PROVIDER UNKNOWN (In BGP)      | STUB: VULNERABLE               | 1/1            | Cat Networks K.K.
    AS23780  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/3            | CTB Media Inc.
    AS4680   | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Mitsubishi Electric Information Network 
    AS7674   | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | NTT DOCOMO BUSINESS, Inc
    AS7665   | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Okayama Prefectural Government
    AS3258   | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | xTom Japan
    AS17937  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | NIKKEI ADVANCED SYSTEMS INC.
    AS18135  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/3            | BTV CO.,LTD.
    AS18097  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | D.C.N. Corporation
    AS63793  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Japan OPS Better Co., Ltd.
    AS59098  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Mamireimu Net Work's
    AS131958 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Tama Cable Network Co.,Ltd.
    AS37922  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Diversitymedia Co.,Ltd.
    AS37918  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | NTT, Inc.

Network names and tags: [bgp.tools](https://bgp.tools).
