    [*] Loading Global Audit for ES...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: ES (Spain)
    ====================================================================================================
    Total Networks:      1,132
    Total Cone Gravity:  1,139
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   222 (19.6%) -> Protects 27.0% of Traffic
    VULNERABLE NETWORKS:       686 (60.6%) -> Exposes  59.8% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        273 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict    56 (20.5%)   IPv6 verdict    74 (27.1%)
      VULNERABLE main verdict   200 (73.3%)   IPv6 verdict   188 (68.9%)

    ====================================================================================================
     THE ES CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS29119  | REGRESSED                      | REGRESSED                      | 343      | 0%     | AIRE NETWORKS DEL MEDITERRANEO SL UNIPER
    AS12357  | REGRESSED                      | REGRESSED                      | 96       | -      | VODAFONE ESPANA S.A.U.
    AS12479  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 84       | 99%    | Orange Espagne SA
    AS8903   | REGRESSED                      | REGRESSED                      | 77       | 0%     | LYNTIA NETWORKS S.A.
    AS3352   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 77       | 98%    | TELEFONICA DE ESPANA S.A.U.
    AS12541  | Unverified (Transit/Peer?)     | Unverified (Transit/Peer?)     | 62       | -      | LYNTIA NETWORKS S.A.
    AS35699  | REGRESSED                      | REGRESSED                      | 52       | 0%     | Adamo Telecom Iberia S.A.
    AS3262   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 30       | 99%    | SAREnet, S.A.
    AS15704  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 25       | 99%    | XFERA Moviles S.A.
    AS766    | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 22       | 14%    | Entidad Publica Empresarial Red.es
    AS13287  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 20       | -      | FALBOX S.L. trading as NIXVAL
    AS8637   | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 20       | -      | SpainWISP, S.L.
    AS34471  | REGRESSED                      | REGRESSED                      | 17       | 0%     | Free Technologies Excom S.L.
    AS201942 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 12       | -      | Soltia Consulting SL
    AS210321 | REGRESSED                      | REGRESSED                      | 12       | 3%     | Operadors Quilometre Zero S.L.
    AS201746 | REGRESSED                      | REGRESSED                      | 11       | 3%     | Olivenet Network S.L.
    AS12338  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 10       | 99%    | Euskaltel S.A.
    AS206276 | PASSIVE (Clean Pipe)           | -                              | 9        | 98%    | Citelia s.a.
    AS39640  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 8        | -      | Valor Information Technologies, S.L.
    AS43833  | REGRESSED                      | REGRESSED                      | 8        | -      | OPEN CABLE TELECOMUNICACIONES, S.L.

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to ES?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS29119  | 184        | REGRESSED                      | AIRE NETWORKS DEL MEDITERRANEO SL UNIPER
    #2   | AS174    | 129        | CORE: ACTIVE PROTECTOR         | Cogent Communications, LLC
    #3   | AS12357  | 90         | REGRESSED                      | VODAFONE ESPANA S.A.U.
    #4   | AS3352   | 86         | ACTIVE LOCAL ROV               | TELEFONICA DE ESPANA S.A.U.
    #5   | AS12479  | 81         | ACTIVE LOCAL ROV               | Orange Espagne SA
    #6   | AS8220   | 70         | ACTIVE LOCAL ROV               | COLT
    #7   | AS8903   | 64         | REGRESSED                      | LYNTIA NETWORKS S.A.
    #8   | AS12541  | 53         | Unverified (Transit/Peer?)     | LYNTIA NETWORKS S.A.
    #9   | AS35699  | 50         | REGRESSED                      | Adamo Telecom Iberia S.A.
    #10  | AS3356   | 39         | CORE: ACTIVE PROTECTOR         | Lumen (Level 3)
    #11  | AS3257   | 33         | CORE: ACTIVE PROTECTOR         | GTT Communications Inc.
    #12  | AS1299   | 30         | CORE: ACTIVE PROTECTOR         | Arelion (fka. Telia Carrier)
    #13  | AS3262   | 30         | ACTIVE LOCAL ROV               | SAREnet, S.A.
    #14  | AS49600  | 30         | PASSIVE (Clean Pipe)           | NEAR IP, S.L.
    #15  | AS15704  | 29         | ACTIVE LOCAL ROV               | XFERA Moviles S.A.
    #16  | AS6939   | 28         | ACTIVE (Atlas Verified)        | Hurricane Electric LLC
    #17  | AS8637   | 21         | PASSIVE (Clean Pipe)           | SpainWISP, S.L.
    #18  | AS766    | 20         | VULNERABLE (Atlas Verified)    | Entidad Publica Empresarial Red.es
    #19  | AS12956  | 18         | CORE: ACTIVE PROTECTOR         | Telxius (Telefonica Global)
    #20  | AS34471  | 17         | REGRESSED                      | Free Technologies Excom S.L.

    ====================================================================================================
     IPv6 DIFFERENCES (ES networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS13287  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | FALBOX S.L. trading as NIXVAL
    AS201942 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Soltia Consulting SL
    AS39020  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Comvive Servidores S.L.
    AS59432  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | GINERNET S.L.
    AS43160  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | TEMPLUS SPAIN SL
    AS48348  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | Cloud Builders SA
    AS197927 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | THEIPBOX, SL
    AS197518 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Rackmarkt SL
    AS199581 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Data Rush IT Services, S.L.
    AS200165 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Asac Comunicaciones S.L.
    AS206702 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | 7P SERVICIOS INTEGRADOS SLU
    AS209478 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Leyre Rivera Martin
    AS202207 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/3            | ASPA CLOUD SL
    AS212190 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | PISTA CERO, S.L.
    AS212059 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | TESTIGOS CRISTIANOS DE JEHOVA
    AS33932  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | everyWAN
    AS30937  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/3            | Walhalla Data Center Services SL
    AS61953  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | CLOUDEUS SL
    AS60551  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | D.P.S. Giro-consulting S.L.
    AS48846  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Inetum Espana, S.A.
