    [*] Loading Global Audit for FR...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: FR (France)
    ====================================================================================================
    Total Networks:      2,193
    Total Cone Gravity:  183,399
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   533 (24.3%) -> Protects 77.8% of Traffic
    VULNERABLE NETWORKS:       943 (43.0%) -> Exposes  0.5% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        804 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict   288 (35.8%)   IPv6 verdict   334 (41.5%)
      VULNERABLE main verdict   472 (58.7%)   IPv6 verdict   439 (54.6%)

    ====================================================================================================
     THE FR CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS5511   | CORE: ACTIVE PROTECTOR         | CORE: ACTIVE PROTECTOR         | 71794    | 100%   | Orange S.A.
    AS35280  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 51595    | -      | F5 Networks SARL
    AS34019  | Unverified (Transit/Peer?)     | ACTIVE LOCAL ROV               | 37236    | -      | Hivane Association
    AS8218   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 9452     | -      | Zayo Europe
    AS204092 | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 8936     | -      | Association GRIFON
    AS50628  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 2080     | -      | Leonix Telecom SAS
    AS16276  | REGRESSED                      | REGRESSED                      | 620      | 6%     | OVH SAS
    AS29075  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 250      | 94%    | IELO-LIAZO SERVICES SAS
    AS35661  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 214      | -      | VIRTUA SYSTEMS SAS
    AS30781  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 170      | 96%    | Free Pro SAS
    AS3215   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 153      | 99%    | Orange S.A.
    AS15557  | ACTIVE (Atlas Verified)        | ACTIVE (Atlas Verified)        | 93       | 98%    | SFR SA
    AS62000  | REGRESSED                      | REGRESSED                      | 76       | 20%    | SERVERD SAS
    AS35625  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 68       | 0%     | Eurofiber France SAS
    AS31216  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 57       | -      | BSO Network Solutions SAS
    AS2200   | REGRESSED                      | REGRESSED                      | 39       | 2%     | RENATER
    AS20766  | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 32       | -      | Association "Gitoyen"
    AS29169  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 28       | -      | GANDI SAS
    AS39801  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 26       | -      | France-IX L3 Services
    AS8309   | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 25       | -      | SIPARTECH SAS

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to FR?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS174    | 320        | INCONSISTENT                   | Cogent Communications, LLC
    #2   | AS30781  | 137        | ACTIVE LOCAL ROV               | Free Pro SAS
    #3   | AS3215   | 125        | ACTIVE LOCAL ROV               | Orange S.A.
    #4   | AS3356   | 117        | CORE: ACTIVE PROTECTOR         | Lumen (Level 3)
    #5   | AS8218   | 115        | ACTIVE LOCAL ROV               | Zayo Europe
    #6   | AS8220   | 95         | ACTIVE LOCAL ROV               | COLT
    #7   | AS29075  | 92         | ACTIVE LOCAL ROV               | IELO-LIAZO SERVICES SAS
    #8   | AS1299   | 87         | CORE: ACTIVE PROTECTOR         | Arelion (fka. Telia Carrier)
    #9   | AS6939   | 76         | ACTIVE (Atlas Verified)        | Hurricane Electric LLC
    #10  | AS5511   | 75         | CORE: ACTIVE PROTECTOR         | Orange S.A.
    #11  | AS15557  | 74         | ACTIVE (Atlas Verified)        | SFR SA
    #12  | AS6461   | 69         | CORE: UNPROTECTED              | Zayo Bandwidth
    #13  | AS3257   | 66         | CORE: ACTIVE PROTECTOR         | GTT Communications Inc.
    #14  | AS35625  | 57         | PASSIVE (Clean Pipe)           | Eurofiber France SAS
    #15  | AS39801  | 52         | PASSIVE (Clean Pipe)           | France-IX L3 Services
    #16  | AS6762   | 40         | CORE: ACTIVE PROTECTOR         | Telecom Italia Sparkle (Seabone)
    #17  | AS2200   | 37         | REGRESSED                      | RENATER
    #18  | AS2914   | 30         | CORE: ACTIVE PROTECTOR         | NTT America, Inc.
    #19  | AS20473  | 26         | ACTIVE (Atlas Verified)        | The Constant Company, LLC
    #20  | AS39180  | 24         | PARTIAL: VULNERABLE (Mixed)    | IELO-LIAZO SERVICES SAS

    ====================================================================================================
     IPv6 DIFFERENCES (FR networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS34019  | Unverified (Transit/Peer?)     | ACTIVE LOCAL ROV               | 1/1            | Hivane Association
    AS39180  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | IELO-LIAZO SERVICES SAS
    AS43531  | Unverified (Transit/Peer?)     | PASSIVE (Clean Pipe)           | 0/1            | BSO Network Solutions SAS
    AS211448 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | WEBCONEX SAS
    AS21409  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | Ikoula Net SAS
    AS219331 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | Thomas BOUZIN
    AS47600  | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/2            | RUBIX DATACENTER SAS
    AS48213  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | ABICOM SAS
    AS60456  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | Revtelecom Group SAS
    AS35665  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | Netensia SARL
    AS43142  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | ADELI SAS
    AS31564  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | Hexaglobe SAS
    AS25358  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | Novso SARL
    AS57902  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | Metro Optic SAS
    AS199248 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | NUMLOG S.A.S.
    AS197883 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | Serinya Telecom SAS
    AS57119  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | NAITWAYS SAS
    AS212424 | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/2            | Association des Reseaux de CentraleSupel
    AS44097  | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | CLEMENT CAVADORE
    AS201188 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | BJT Partners SAS
    AS198060 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Darva (Developpement D'applications Sur 
    AS199997 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Ippon Hosting SARL
    AS200489 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Arkya Networks SAS
    AS206059 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Association Viviers Fibre
    AS205992 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | HERMES INTERNATIONAL SCA
    AS206660 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Sphere Telecom SARL
    AS203547 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | NEXT2i SARL
    AS205010 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | LaNetCie SAS
    AS205306 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | ADVANCED SCHEMA SAS
    AS204599 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | OODRIVE SAS

Network names and tags: [bgp.tools](https://bgp.tools).
