    [*] Loading Global Audit for FR...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: FR (France)
    ====================================================================================================
    Total Networks:      1,870
    Total Cone Gravity:  116,365
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   647 (34.6%) -> Protects 99.7% of Traffic
    VULNERABLE NETWORKS:       789 (42.2%) -> Exposes  0.2% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        791 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict   357 (45.1%)   IPv6 verdict   396 (50.1%)
      VULNERABLE main verdict   403 (50.9%)   IPv6 verdict   375 (47.4%)

    ====================================================================================================
     THE FR CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS5511   | CORE: ACTIVE PROTECTOR         | CORE: ACTIVE PROTECTOR         | 71333    | 98%    | Orange S.A.
    AS34019  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 31918    | -      | Hivane Association
    AS8218   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 9237     | 93%    | Zayo Europe
    AS50628  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 2246     | -      | Leonix Telecom SAS
    AS35661  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 264      | 0%     | VIRTUA SYSTEMS SAS
    AS29075  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 222      | 90%    | IELO-LIAZO SERVICES SAS
    AS30781  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 170      | 95%    | Free Pro SAS
    AS3215   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 156      | 99%    | Orange S.A.
    AS15557  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 92       | 98%    | SFR SA
    AS62000  | REGRESSED                      | REGRESSED                      | 77       | 5%     | SERVERD SAS
    AS35625  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 70       | 0%     | Eurofiber France SAS
    AS2200   | REGRESSED                      | REGRESSED                      | 39       | 3%     | RENATER-LR
    AS20766  | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 32       | -      | Association "Gitoyen"
    AS29169  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 28       | -      | GANDI SAS
    AS8309   | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 27       | -      | SIPARTECH SAS
    AS39801  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 25       | -      | France-IX L3 Services
    AS16347  | REGRESSED                      | REGRESSED                      | 23       | 0%     | ADISTA SAS
    AS34177  | REGRESSED                      | REGRESSED                      | 21       | 2%     | Celeste SAS
    AS2027   | ACTIVE (Atlas Verified)        | ACTIVE (Atlas Verified)        | 18       | -      | MilkyWan
    AS212815 | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 17       | 97%    | Dyjix SAS

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to FR?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS174    | 267        | CORE: ACTIVE PROTECTOR         | Cogent Communications, LLC
    #2   | AS30781  | 136        | ACTIVE LOCAL ROV               | Free Pro SAS
    #3   | AS3215   | 126        | ACTIVE LOCAL ROV               | Orange S.A.
    #4   | AS8218   | 117        | ACTIVE LOCAL ROV               | Zayo Europe
    #5   | AS3356   | 101        | CORE: ACTIVE PROTECTOR         | Lumen (Level 3)
    #6   | AS29075  | 90         | ACTIVE LOCAL ROV               | IELO-LIAZO SERVICES SAS
    #7   | AS1299   | 80         | CORE: ACTIVE PROTECTOR         | Arelion (fka. Telia Carrier)
    #8   | AS15557  | 77         | ACTIVE LOCAL ROV               | SFR SA
    #9   | AS8220   | 75         | ACTIVE LOCAL ROV               | COLT
    #10  | AS6939   | 72         | ACTIVE (Atlas Verified)        | Hurricane Electric LLC
    #11  | AS5511   | 72         | CORE: ACTIVE PROTECTOR         | Orange S.A.
    #12  | AS16276  | 67         | REGRESSED                      | OVH SAS
    #13  | AS6461   | 58         | CORE: UNPROTECTED              | Zayo Bandwidth
    #14  | AS35625  | 58         | PASSIVE (Clean Pipe)           | Eurofiber France SAS
    #15  | AS3257   | 57         | CORE: ACTIVE PROTECTOR         | GTT Communications Inc.
    #16  | AS39801  | 51         | PASSIVE (Clean Pipe)           | France-IX L3 Services
    #17  | AS2200   | 36         | REGRESSED                      | RENATER-LR
    #18  | AS6762   | 34         | CORE: ACTIVE PROTECTOR         | Telecom Italia Sparkle (Seabone)
    #19  | AS35280  | 26         | ACTIVE LOCAL ROV               | F5 Networks SARL
    #20  | AS2914   | 25         | INCONSISTENT                   | NTT America, Inc.

    ====================================================================================================
     IPv6 DIFFERENCES (FR networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS39180  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | LASOTEL SAS
    AS202753 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | GLOBALGRID SASU
    AS39636  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | IREN ENERGIA S.P.A
    AS8304   | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | Ecritel SASU
    AS43531  | Unverified (Transit/Peer?)     | PASSIVE (Clean Pipe)           | 0/1            | BSO Network Solutions SAS
    AS211448 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | WEBCONEX SAS
    AS48213  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | ABICOM SAS
    AS215035 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | CONNECT-IX SAS
    AS47600  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | RUBIX DATACENTER SAS
    AS43142  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | ADELI SAS
    AS212424 | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/2            | Association des Reseaux de CentraleSupel
    AS199248 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | NUMLOG S.A.S.
    AS201188 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | BJT Partners SAS
    AS198060 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Darva (Developpement D'applications Sur 
    AS199997 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Ippon Hosting SARL
    AS207023 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Centrix Web Services LLC
    AS205992 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | HERMES INTERNATIONAL SCA
    AS205919 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | ON-X GROUPE SA
    AS206568 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | ALTSYSNET.COM SAS
    AS206310 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Waxx SAS
    AS202069 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Sakura Communications Limited
    AS205010 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | LaNetCie SAS
    AS203997 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | XTDef Limited
    AS203942 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | CLOUDWEB LAYER S.R.L.
    AS204273 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | SPIE ICS
    AS396950 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | COLLECTIVITE DE SAINT BARTHELEMY
    AS210232 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | PACTOO SAS
    AS209928 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | ANGELINKS SAS
    AS213184 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Telyo SAS
    AS212720 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | NET2LAN SASU
