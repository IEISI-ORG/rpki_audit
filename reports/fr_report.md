    [*] Loading Global Audit for FR...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: FR (France)
    ====================================================================================================
    Total Networks:      1,872
    Total Cone Gravity:  117,118
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   648 (34.6%) -> Protects 99.7% of Traffic
    VULNERABLE NETWORKS:       793 (42.4%) -> Exposes  0.2% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        793 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict   352 (44.4%)   IPv6 verdict   393 (49.6%)
      VULNERABLE main verdict   411 (51.8%)   IPv6 verdict   379 (47.8%)

    ====================================================================================================
     THE FR CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS5511   | CORE: ACTIVE PROTECTOR         | CORE: ACTIVE PROTECTOR         | 71384    | 95%    | Orange S.A.
    AS34019  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 32324    | -      | Hivane Association
    AS8218   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 9509     | -      | Zayo Europe
    AS50628  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 2239     | -      | Leonix Telecom SAS
    AS35661  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 268      | -      | VIRTUA SYSTEMS SAS
    AS29075  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 235      | 92%    | IELO-LIAZO SERVICES SAS
    AS30781  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 170      | 97%    | Free Pro SAS
    AS3215   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 154      | 99%    | Orange S.A.
    AS15557  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 92       | 98%    | SFR SA
    AS62000  | REGRESSED                      | REGRESSED                      | 84       | -      | SERVERD SAS
    AS35625  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 69       | 0%     | Eurofiber France SAS
    AS2200   | REGRESSED                      | REGRESSED                      | 39       | 3%     | RENATER
    AS20766  | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 31       | -      | Association "Gitoyen"
    AS8309   | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 28       | -      | SIPARTECH SAS
    AS29169  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 28       | -      | GANDI SAS
    AS39801  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 25       | -      | France-IX L3 Services
    AS16347  | REGRESSED                      | REGRESSED                      | 23       | 0%     | ADISTA SAS
    AS197959 | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 19       | -      | VIRTUA SYSTEMS SAS
    AS2027   | ACTIVE (Atlas Verified)        | ACTIVE (Atlas Verified)        | 19       | -      | MilkyWan
    AS34177  | REGRESSED                      | REGRESSED                      | 19       | 1%     | Celeste SAS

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
    #12  | AS16276  | 67         | VULNERABLE (Atlas Verified)    | OVH SAS
    #13  | AS6461   | 58         | CORE: UNPROTECTED              | Zayo Bandwidth
    #14  | AS35625  | 58         | PASSIVE (Clean Pipe)           | Eurofiber France SAS
    #15  | AS3257   | 57         | CORE: ACTIVE PROTECTOR         | GTT Communications Inc.
    #16  | AS39801  | 51         | PASSIVE (Clean Pipe)           | France-IX L3 Services
    #17  | AS2200   | 36         | REGRESSED                      | RENATER
    #18  | AS6762   | 34         | CORE: ACTIVE PROTECTOR         | Telecom Italia Sparkle (Seabone)
    #19  | AS35280  | 26         | ACTIVE LOCAL ROV               | F5 Networks SARL
    #20  | AS2914   | 25         | CORE: ACTIVE PROTECTOR         | NTT America, Inc.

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
    AS215035 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | CONNECT-IX SAS
    AS211448 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | WEBCONEX SAS
    AS43531  | Unverified (Transit/Peer?)     | PASSIVE (Clean Pipe)           | 0/1            | BSO Network Solutions SAS
    AS48213  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | ABICOM SAS
    AS47600  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | RUBIX DATACENTER SAS
    AS212424 | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/2            | Association des Reseaux de CentraleSupel
    AS218268 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 4/5            | UnioHost Association declaree
    AS199248 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | NUMLOG S.A.S.
    AS201188 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | BJT Partners SAS
    AS199997 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Ippon Hosting SARL
    AS198060 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Darva (Developpement D'applications Sur 
    AS207023 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Centrix Web Services LLC
    AS205992 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | HERMES INTERNATIONAL SCA
    AS205919 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | ON-X GROUPE SA
    AS206568 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | ALTSYSNET.COM SAS
    AS206310 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Waxx SAS
    AS202069 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Sakura Communications Limited
    AS205010 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | LaNetCie SAS
    AS203997 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | XTDef Limited
    AS203942 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | CLOUDWEB LAYER S.R.L.
    AS204599 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | OODRIVE SAS
    AS204273 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | SPIE ICS
    AS216273 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | M6 Distribution Digital SAS
    AS210232 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | PACTOO SAS
    AS213184 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Telyo SAS
    AS212720 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | NET2LAN SASU
