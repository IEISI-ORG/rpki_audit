    [*] Loading Global Audit for DE...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: DE (Germany)
    ====================================================================================================
    Total Networks:      3,527
    Total Cone Gravity:  274,917
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   991 (28.1%) -> Protects 84.4% of Traffic
    VULNERABLE NETWORKS:      1744 (49.4%) -> Exposes  0.8% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        2,027 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict   717 (35.4%)   IPv6 verdict   816 (40.3%)
      VULNERABLE main verdict  1191 (58.8%)   IPv6 verdict  1118 (55.2%)

    ====================================================================================================
     THE DE CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS3320   | CORE: ACTIVE PROTECTOR         | CORE: ACTIVE PROTECTOR         | 71448    | 93%    | Deutsche Telekom AG
    AS33891  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 45693    | -      | Core-Backbone GmbH
    AS34927  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 33938    | -      | iFog GmbH
    AS34549  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 33780    | -      | meerfarbig GmbH & Co. KG
    AS48362  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 33215    | -      | Stadtwerke Feldkirch
    AS29632  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 28628    | -      | Netassist International EOOD
    AS212024 | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 12055    | -      | Marc Schmitt
    AS58057  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 4774     | -      | Securebit AG
    AS5405   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 3152     | -      | Inter.link GmbH
    AS50629  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 1473     | 91%    | LWLcom GmbH
    AS37100  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 582      | 93%    | SEACOM Limited
    AS59796  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 389      | -      | StormWall s.r.o.
    AS206499 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 359      | -      | LOCIX LIMITED
    AS13237  | REGRESSED                      | REGRESSED                      | 312      | 0%     | euNetworks GmbH
    AS34872  | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 310      | -      | Servperso Systems
    AS49581  | REGRESSED                      | REGRESSED                      | 196      | 2%     | Ferdinand Zink trading as Tube-Hosting
    AS8881   | REGRESSED                      | REGRESSED                      | 183      | 0%     | 1&1 Versatel GmbH
    AS199854 | VULNERABLE                     | VULNERABLE                     | 178      | -      | Jens Thies
    AS24961  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 177      | 3%     | WIIT AG (fka. myLoc Managed IT AG)
    AS57463  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 153      | -      | NetIX Communications JSC

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to DE?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS3320   | 521        | CORE: ACTIVE PROTECTOR         | Deutsche Telekom AG
    #2   | AS6939   | 316        | ACTIVE (Atlas Verified)        | Hurricane Electric LLC
    #3   | AS1299   | 315        | CORE: ACTIVE PROTECTOR         | Arelion (fka. Telia Carrier)
    #4   | AS174    | 247        | CORE: ACTIVE PROTECTOR         | Cogent Communications, LLC
    #5   | AS3356   | 234        | CORE: ACTIVE PROTECTOR         | Lumen (Level 3)
    #6   | AS8220   | 197        | ACTIVE LOCAL ROV               | COLT
    #7   | AS33891  | 168        | ACTIVE LOCAL ROV               | Core-Backbone GmbH
    #8   | AS8881   | 161        | REGRESSED                      | 1&1 Versatel GmbH
    #9   | AS5405   | 115        | ACTIVE LOCAL ROV               | Inter.link GmbH
    #10  | AS34927  | 103        | PARTIAL: VULNERABLE (Mixed)    | iFog GmbH
    #11  | AS2914   | 102        | CORE: ACTIVE PROTECTOR         | NTT America, Inc.
    #12  | AS3257   | 102        | CORE: ACTIVE PROTECTOR         | GTT Communications Inc.
    #13  | AS13237  | 96         | REGRESSED                      | euNetworks GmbH
    #14  | AS3209   | 93         | REGRESSED                      | Vodafone GmbH
    #15  | AS9002   | 84         | ACTIVE (Atlas Verified)        | RETN Limited
    #16  | AS20473  | 73         | ACTIVE (Atlas Verified)        | The Constant Company, LLC
    #17  | AS34872  | 65         | VULNERABLE                     | Servperso Systems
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
    AS34872  | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | Servperso Systems
    AS57463  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | NetIX Communications JSC
    AS56987  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/4            | ABACLOUDA SAS
    AS214915 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | Jan Smyrek
    AS203329 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | NTT Global Data Centers EMEA GmbH
    AS61157  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | PlusServer GmbH
    AS12731  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | IPHH Internet Port Hamburg GmbH
    AS48200  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | Opteamax GmbH
    AS205112 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | PHILUNET GmbH
    AS16205  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | DSI GmbH Daten Service Informationssyste
    AS43852  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Fast Communication Company Ltd
    AS214716 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | WEYRO LTD
    AS31103  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | Keyweb AG
    AS8319   | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | NETHINKS GmbH
    AS25081  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Heidelberg IT Management GmbH & Co.KG
    AS15580  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Allianz Technology SE
    AS62313  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | Proact IT UK Limited
    AS60051  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/5            | Earthlink Telecommunications Equipment T
    AS8763   | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | DENIC eG
    AS8879   | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | DTS Systeme GmbH
    AS205103 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/5            | Telegraph42 Management GmbH
    AS204333 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | Witalij Koweschnikow
    AS48173  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | Orange Business Digital Norway AS
    AS43009  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 3/3            | Infobip Limited
    AS212341 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | Stephan Rakowski, trading as CSN-Solutio
    AS215703 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | FREAKHOSTING LTD
    AS207590 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | loclix
    AS24889  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | Monzoon Networks AG
    AS13058  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | serve-u - Buchholz und Sünderhauf GbR
    AS59678  | ACTIVE LOCAL ROV               | Unverified (Transit/Peer?)     | 0/0            | SYSTEM36 LLC
