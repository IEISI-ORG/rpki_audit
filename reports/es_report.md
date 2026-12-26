    [*] Loading Global Audit for ES...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: ES (Spain)
    ====================================================================================================
    Total Networks:      1,177
    Total Cone Gravity:  73,182
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   189 (16.1%) -> Protects 98.7% of Traffic
    VULNERABLE NETWORKS:       758 (64.4%) -> Exposes  1.1% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        295 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict    51 (17.3%)   IPv6 verdict    68 (23.1%)
      VULNERABLE main verdict   229 (77.6%)   IPv6 verdict   215 (72.9%)

    ====================================================================================================
     THE ES CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS12956  | CORE: ACTIVE PROTECTOR         | CORE: ACTIVE PROTECTOR         | 71771    | -      | Telxius (Telefonica Global)
    AS29119  | REGRESSED                      | REGRESSED                      | 335      | 0%     | AIRE NETWORKS DEL MEDITERRANEO SL UNIPER
    AS60171  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 199      | 85%    | AFR-IX TELECOM S.A.
    AS12357  | REGRESSED                      | REGRESSED                      | 95       | 3%     | VODAFONE ESPANA S.A.U.
    AS12479  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 86       | 99%    | Orange Espagne SA
    AS3352   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 78       | 98%    | TELEFONICA DE ESPANA S.A.U.
    AS8903   | REGRESSED                      | REGRESSED                      | 76       | 0%     | LYNTIA NETWORKS S.A.
    AS12541  | VULNERABLE                     | Unverified (Transit/Peer?)     | 61       | -      | LYNTIA NETWORKS S.A.
    AS35699  | REGRESSED                      | REGRESSED                      | 55       | 0%     | Adamo Telecom Iberia S.A.
    AS49600  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 35       | -      | NEAR IP, S.L.
    AS3262   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 30       | 98%    | SAREnet, S.A.
    AS34696  | REGRESSED                      | REGRESSED                      | 28       | 0%     | MISMELINK NETWORKS, SL
    AS15704  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 25       | 99%    | XFERA Moviles S.A.
    AS766    | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 21       | 12%    | Entidad Publica Empresarial Red.es
    AS8637   | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 19       | -      | SpainWISP, S.L.
    AS34471  | REGRESSED                      | REGRESSED                      | 17       | 0%     | Free Technologies Excom S.L.
    AS13287  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 17       | -      | FALBOX S.L. trading as NIXVAL
    AS49353  | VULNERABLE                     | VULNERABLE                     | 15       | -      | Valor Information Technologies, S.L.
    AS201942 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 13       | -      | Soltia Consulting SL
    AS210321 | REGRESSED                      | REGRESSED                      | 12       | 6%     | Operadors Quilometre Zero S.L.

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to ES?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS29119  | 187        | REGRESSED                      | AIRE NETWORKS DEL MEDITERRANEO SL UNIPER
    #2   | AS174    | 154        | INCONSISTENT                   | Cogent Communications, LLC
    #3   | AS12357  | 90         | REGRESSED                      | VODAFONE ESPANA S.A.U.
    #4   | AS3352   | 87         | ACTIVE LOCAL ROV               | TELEFONICA DE ESPANA S.A.U.
    #5   | AS8220   | 80         | ACTIVE LOCAL ROV               | COLT
    #6   | AS12479  | 79         | ACTIVE LOCAL ROV               | Orange Espagne SA
    #7   | AS8903   | 64         | REGRESSED                      | LYNTIA NETWORKS S.A.
    #8   | AS12541  | 53         | VULNERABLE                     | LYNTIA NETWORKS S.A.
    #9   | AS35699  | 50         | REGRESSED                      | Adamo Telecom Iberia S.A.
    #10  | AS3356   | 45         | CORE: ACTIVE PROTECTOR         | Lumen (Level 3)
    #11  | AS3257   | 40         | CORE: ACTIVE PROTECTOR         | GTT Communications Inc.
    #12  | AS6939   | 34         | ACTIVE (Atlas Verified)        | Hurricane Electric LLC
    #13  | AS1299   | 32         | CORE: ACTIVE PROTECTOR         | Arelion (fka. Telia Carrier)
    #14  | AS49600  | 31         | PARTIAL: VULNERABLE (Mixed)    | NEAR IP, S.L.
    #15  | AS15704  | 30         | ACTIVE LOCAL ROV               | XFERA Moviles S.A.
    #16  | AS3262   | 30         | ACTIVE LOCAL ROV               | SAREnet, S.A.
    #17  | AS8637   | 21         | PARTIAL: VULNERABLE (Mixed)    | SpainWISP, S.L.
    #18  | AS766    | 19         | VULNERABLE (Atlas Verified)    | Entidad Publica Empresarial Red.es
    #19  | AS6453   | 18         | CORE: UNPROTECTED              | TATA Communications (America) Inc
    #20  | AS12956  | 18         | CORE: ACTIVE PROTECTOR         | Telxius (Telefonica Global)

    ====================================================================================================
     IPv6 DIFFERENCES (ES networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS12541  | VULNERABLE                     | Unverified (Transit/Peer?)     | 0/0            | LYNTIA NETWORKS S.A.
    AS201942 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Soltia Consulting SL
    AS202766 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | LYNTIA NETWORKS S.A.
    AS59432  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | GINERNET S.L.
    AS204861 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | Codisa Telco Solutions S.L.
    AS48348  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | Cloud Builders SA
    AS208591 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | Aitire S.L
    AS197927 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | THEIPBOX, SL
    AS197518 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Rackmarkt SL
    AS199581 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Data Rush IT Services, S.L.
    AS206818 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | ZILEAN SOLUTIONS, SOCIEDAD LIMITADA
    AS206702 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | 7P SERVICIOS INTEGRADOS SLU
    AS209311 | STUB: UNRELIABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | VERITA NETWORKS SOCIEDAD LIMITADA
    AS209478 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Leyre Rivera Martin
    AS203012 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | FIBRITEL TELECOMUNICACIONES SL
    AS212059 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | TESTIGOS CRISTIANOS DE JEHOVA
    AS212190 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | PISTA CERO, S.L.
    AS33932  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | everyWAN
    AS30937  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/3            | Walhalla Data Center Services SL
    AS60551  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | D.P.S. Giro-consulting S.L.
    AS48846  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Inetum Espana, S.A.

Network names and tags: [bgp.tools](https://bgp.tools).
