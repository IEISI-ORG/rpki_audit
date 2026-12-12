    [*] Loading Global Audit for DE...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: DE (Germany)
    ====================================================================================================
    Total Networks:      3,527
    Total Cone Gravity:  273,572
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   964 (27.3%) -> Protects 67.8% of Traffic
    VULNERABLE NETWORKS:      1779 (50.4%) -> Exposes  0.8% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        2,032 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict   692 (34.1%)   IPv6 verdict   780 (38.4%)
      VULNERABLE main verdict  1223 (60.2%)   IPv6 verdict  1152 (56.7%)

    ====================================================================================================
     THE DE CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS3320   | CORE: ACTIVE PROTECTOR         | CORE: ACTIVE PROTECTOR         | 71399    | 93%    | Deutsche Telekom AG
    AS33891  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 45215    | -      | Core-Backbone GmbH
    AS34927  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 33811    | -      | iFog GmbH
    AS34549  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 33499    | -      | meerfarbig GmbH & Co. KG
    AS48362  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 33450    | -      | Stadtwerke Feldkirch
    AS29632  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 28470    | -      | Netassist International EOOD
    AS212024 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 11838    | -      | Marc Schmitt
    AS58057  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 4609     | -      | Securebit AG
    AS5405   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 3222     | -      | Inter.link GmbH
    AS50629  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 1334     | 88%    | LWLcom GmbH
    AS37100  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 618      | 90%    | SEACOM Limited
    AS59796  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 422      | -      | StormWall s.r.o.
    AS206499 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 319      | -      | LOCIX LIMITED
    AS13237  | REGRESSED                      | REGRESSED                      | 306      | 0%     | euNetworks GmbH
    AS34872  | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 300      | -      | Servperso Systems
    AS49581  | REGRESSED                      | REGRESSED                      | 191      | 2%     | Ferdinand Zink trading as Tube-Hosting
    AS8881   | REGRESSED                      | REGRESSED                      | 185      | 0%     | 1&1 Versatel GmbH
    AS24961  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 185      | 1%     | WIIT AG (fka. myLoc Managed IT AG)
    AS199854 | VULNERABLE                     | VULNERABLE                     | 173      | -      | Jens Thies
    AS57463  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 134      | -      | NetIX Communications JSC

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to DE?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS3320   | 521        | CORE: ACTIVE PROTECTOR         | Deutsche Telekom AG
    #2   | AS6939   | 317        | ACTIVE (Atlas Verified)        | Hurricane Electric LLC
    #3   | AS1299   | 315        | CORE: ACTIVE PROTECTOR         | Arelion (fka. Telia Carrier)
    #4   | AS174    | 247        | CORE: ACTIVE PROTECTOR         | Cogent Communications, LLC
    #5   | AS3356   | 234        | CORE: ACTIVE PROTECTOR         | Lumen (Level 3)
    #6   | AS8220   | 197        | ACTIVE LOCAL ROV               | COLT
    #7   | AS33891  | 168        | ACTIVE LOCAL ROV               | Core-Backbone GmbH
    #8   | AS8881   | 161        | REGRESSED                      | 1&1 Versatel GmbH
    #9   | AS5405   | 115        | ACTIVE LOCAL ROV               | Inter.link GmbH
    #10  | AS34927  | 103        | PARTIAL: VULNERABLE (Mixed)    | iFog GmbH
    #11  | AS2914   | 102        | INCONSISTENT                   | NTT America, Inc.
    #12  | AS3257   | 102        | CORE: ACTIVE PROTECTOR         | GTT Communications Inc.
    #13  | AS13237  | 96         | REGRESSED                      | euNetworks GmbH
    #14  | AS3209   | 93         | REGRESSED                      | Vodafone GmbH
    #15  | AS9002   | 84         | ACTIVE (Atlas Verified)        | RETN Limited
    #16  | AS20473  | 73         | ACTIVE (Atlas Verified)        | The Constant Company, LLC
    #17  | AS34872  | 66         | VULNERABLE                     | Servperso Systems
    #18  | AS8767   | 64         | ACTIVE LOCAL ROV               | M-net Telekommunikations GmbH
    #19  | AS50629  | 60         | ACTIVE LOCAL ROV               | LWLcom GmbH
    #20  | AS24961  | 49         | PASSIVE (Clean Pipe)           | WIIT AG (fka. myLoc Managed IT AG)

    ====================================================================================================
     IPv6 DIFFERENCES (DE networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS212024 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | Marc Schmitt
    AS34872  | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | Servperso Systems
    AS57463  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | NetIX Communications JSC
    AS63927  | PASSIVE (Clean Pipe)           | PARTIAL: VULNERABLE (Mixed)    | 1/5            | RISE
    AS12387  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/4            | TON Total optical Networks AG
    AS56987  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/4            | ABACLOUDA SAS
    AS61157  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | PlusServer GmbH
    AS12731  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | IPHH Internet Port Hamburg GmbH
    AS205112 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | PHILUNET GmbH
    AS16205  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | DSI GmbH Daten Service Informationssyste
    AS43852  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Fast Communication Company Ltd
    AS60280  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | National Traffic Exchange Center (Belaru
    AS31103  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | Keyweb AG
    AS8319   | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | NETHINKS GmbH
    AS204333 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | Witalij Koweschnikow
    AS8879   | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | DTS Systeme GmbH
    AS62313  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | Proact IT UK Limited
    AS8763   | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | DENIC eG
    AS60051  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/5            | Earthlink Telecommunications Equipment T
    AS35574  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/5            | SED Multitel s.r.l.
    AS25081  | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 3/4            | Heidelberg IT Management GmbH & Co.KG
    AS43009  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 3/3            | Infobip Limited
    AS15580  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Allianz Technology SE
    AS12817  | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | GeFoekoM e.V.
    AS59678  | ACTIVE LOCAL ROV               | Unverified (Transit/Peer?)     | 0/0            | SYSTEM36 LLC
    AS215703 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | FREAKHOSTING LTD
    AS39083  | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 3/4            | David Froehlich
    AS212341 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | Stephan Rakowski, trading as CSN-Solutio
    AS207960 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | AS207960 Cyfyngedig
    AS204197 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | JD Invest GmbH
