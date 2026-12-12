    [*] Loading Global Audit for JP...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: JP (Japan)
    ====================================================================================================
    Total Networks:      969
    Total Cone Gravity:  2,180
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   191 (19.7%) -> Protects 50.0% of Traffic
    VULNERABLE NETWORKS:       524 (54.1%) -> Exposes  44.9% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        430 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict   107 (24.9%)   IPv6 verdict   123 (28.6%)
      VULNERABLE main verdict   305 (70.9%)   IPv6 verdict   295 (68.6%)

    ====================================================================================================
     THE JP CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS2497   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 444      | 88%    | Internet Initiative Japan Inc.
    AS17676  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 426      | 93%    | SoftBank Corp.
    AS139341 | REGRESSED                      | REGRESSED                      | 351      | -      | WeChat/QQ CDN
    AS2516   | REGRESSED                      | REGRESSED                      | 265      | 0%     | KDDI Corporation
    AS2907   | INCONSISTENT                   | INCONSISTENT                   | 114      | 24%    | Science Information Network
    AS4713   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 93       | 79%    | NTT Communications Corporation (OCN)
    AS2519   | REGRESSED                      | REGRESSED                      | 87       | 0%     | ARTERIA Networks Corporation
    AS138997 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 41       | 0%     | Eons Data Communications Limited
    AS2518   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 40       | 78%    | BIGLOBE Inc.
    AS10010  | REGRESSED                      | REGRESSED                      | 38       | 3%     | TOKAI Communications Corporation
    AS59105  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 29       | -      | Home NOC Operators Group
    AS150369 | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 17       | -      | TelHi Corporation
    AS9824   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 16       | 80%    | JCOM Co., Ltd.
    AS7529   | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 15       | -      | GMO NetIRD, Inc.
    AS2500   | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 14       | -      | WIDE Project
    AS153371 | REGRESSED                      | REGRESSED                      | 13       | 4%     | BACK WAVES LIMITED
    AS7679   | REGRESSED                      | REGRESSED                      | 12       | 0%     | QTnet,Inc.
    AS7670   | REGRESSED                      | REGRESSED                      | 12       | 0%     | Enecom,Inc.
    AS59103  | REGRESSED                      | REGRESSED                      | 11       | -      | SoftEther Corporation
    AS38074  | VULNERABLE                     | VULNERABLE                     | 11       | -      | SDCC Japan-West Area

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
    #6   | AS2914   | 77         | INCONSISTENT                   | NTT America, Inc.
    #7   | AS2519   | 71         | REGRESSED                      | ARTERIA Networks Corporation
    #8   | AS6939   | 34         | ACTIVE (Atlas Verified)        | Hurricane Electric LLC
    #9   | AS2518   | 33         | ACTIVE LOCAL ROV               | BIGLOBE Inc.
    #10  | AS10010  | 32         | REGRESSED                      | TOKAI Communications Corporation
    #11  | AS4637   | 27         | VOLATILE                       | Telstra International Limited
    #12  | AS9607   | 19         | ACTIVE LOCAL ROV               | BroadBand Tower, Inc.
    #13  | AS9824   | 19         | ACTIVE LOCAL ROV               | JCOM Co., Ltd.
    #14  | AS7670   | 19         | REGRESSED                      | Enecom,Inc.
    #15  | AS174    | 17         | CORE: ACTIVE PROTECTOR         | Cogent Communications, LLC
    #16  | AS59105  | 17         | ACTIVE LOCAL ROV               | Home NOC Operators Group
    #17  | AS3356   | 16         | CORE: ACTIVE PROTECTOR         | Lumen (Level 3)
    #18  | AS59103  | 16         | REGRESSED                      | SoftEther Corporation
    #19  | AS7529   | 16         | PARTIAL: VULNERABLE (Mixed)    | GMO NetIRD, Inc.
    #20  | AS2500   | 15         | PARTIAL: VULNERABLE (Mixed)    | WIDE Project

    ====================================================================================================
     IPv6 DIFFERENCES (JP networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS138997 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | Eons Data Communications Limited
    AS138968 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | rainbow network limited
    AS58791  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 3/3            | GMO Internet, Inc.
    AS139076 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | EnjoyVC Japan Corporation
    AS2515   | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | Japan Network Information Center
    AS152645 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Flextech Inc.
    AS151374 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | IX-layers, Inc.
    AS150445 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Getechbrothers
    AS23748  | PROVIDER UNKNOWN (In BGP)      | STUB: VULNERABLE               | 1/1            | Cat Networks K.K.
    AS24284  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | CyberAgent, Inc.
    AS4680   | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Mitsubishi Electric Information Network 
    AS7665   | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Okayama Prefectural Government
    AS7674   | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | NTT DOCOMO BUSINESS, Inc
    AS17937  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | NIKKEI ADVANCED SYSTEMS INC.
    AS18135  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/3            | BTV CO.,LTD.
    AS63793  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Japan OPS Better Co., Ltd.
    AS59098  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Mamireimu Net Work's
    AS37922  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Diversitymedia Co.,Ltd.
    AS37918  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | NTT, Inc.
