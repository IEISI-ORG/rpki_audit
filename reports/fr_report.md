    [*] Loading Global Audit for FR...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: FR (France)
    ====================================================================================================
    Total Networks:      1,890
    Total Cone Gravity:  191,929
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   730 (38.6%) -> Protects 93.5% of Traffic
    VULNERABLE NETWORKS:       732 (38.7%) -> Exposes  0.4% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        790 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict   376 (47.6%)   IPv6 verdict   414 (52.4%)
      VULNERABLE main verdict   386 (48.9%)   IPv6 verdict   359 (45.4%)

    ====================================================================================================
     THE FR CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS5511   | CORE: ACTIVE PROTECTOR         | CORE: ACTIVE PROTECTOR         | 71448    | 94%    | Orange S.A.
    AS35280  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 52938    | -      | F5 Networks SARL
    AS34019  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 34125    | -      | Hivane Association
    AS212024 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 11515    | -      | Marc Schmitt
    AS8218   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 8913     | -      | Zayo Europe
    AS204092 | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 8695     | -      | Association GRIFON
    AS50628  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 2114     | -      | Leonix Telecom SAS
    AS16276  | REGRESSED                      | REGRESSED                      | 590      | 1%     | OVH SAS
    AS35661  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 267      | 0%     | VIRTUA SYSTEMS SAS
    AS29075  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 191      | 92%    | IELO-LIAZO SERVICES SAS
    AS30781  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 170      | 99%    | Free Pro SAS
    AS3215   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 154      | 98%    | Orange S.A.
    AS15557  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 95       | 98%    | SFR SA
    AS62000  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 77       | -      | SERVERD SAS
    AS35625  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 71       | 0%     | Eurofiber France SAS
    AS2200   | REGRESSED                      | REGRESSED                      | 39       | 3%     | Renater
    AS29169  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 32       | -      | GANDI SAS
    AS8309   | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 24       | -      | SIPARTECH SAS
    AS16347  | REGRESSED                      | REGRESSED                      | 23       | 1%     | ADISTA SAS
    AS20766  | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 22       | -      | Association "Gitoyen"

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to FR?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS174    | 317        | CORE: ACTIVE PROTECTOR         | Cogent Communications, LLC
    #2   | AS30781  | 137        | ACTIVE LOCAL ROV               | Free Pro SAS
    #3   | AS3215   | 124        | ACTIVE LOCAL ROV               | Orange S.A.
    #4   | AS3356   | 116        | CORE: ACTIVE PROTECTOR         | Lumen (Level 3)
    #5   | AS8218   | 114        | ACTIVE LOCAL ROV               | Zayo Europe
    #6   | AS8220   | 95         | ACTIVE LOCAL ROV               | COLT
    #7   | AS29075  | 92         | ACTIVE LOCAL ROV               | IELO-LIAZO SERVICES SAS
    #8   | AS1299   | 87         | CORE: ACTIVE PROTECTOR         | Arelion (fka. Telia Carrier)
    #9   | AS6939   | 76         | ACTIVE (Atlas Verified)        | Hurricane Electric LLC
    #10  | AS5511   | 74         | CORE: ACTIVE PROTECTOR         | Orange S.A.
    #11  | AS15557  | 74         | ACTIVE LOCAL ROV               | SFR SA
    #12  | AS6461   | 69         | CORE: UNPROTECTED              | Zayo Bandwidth
    #13  | AS3257   | 66         | CORE: ACTIVE PROTECTOR         | GTT Communications Inc.
    #14  | AS35625  | 57         | PASSIVE (Clean Pipe)           | Eurofiber France SAS
    #15  | AS39801  | 52         | PASSIVE (Clean Pipe)           | France-IX L3 Services
    #16  | AS6762   | 40         | CORE: ACTIVE PROTECTOR         | Telecom Italia Sparkle (Seabone)
    #17  | AS2914   | 29         | CORE: ACTIVE PROTECTOR         | NTT America, Inc.
    #18  | AS20473  | 25         | ACTIVE (Atlas Verified)        | The Constant Company, LLC
    #19  | AS39180  | 24         | PARTIAL: VULNERABLE (Mixed)    | LASOTEL SAS
    #20  | AS62000  | 23         | PARTIAL: VULNERABLE (Mixed)    | SERVERD SAS

    ====================================================================================================
     IPv6 DIFFERENCES (FR networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS212024 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | Marc Schmitt
    AS39180  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | LASOTEL SAS
    AS56987  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/4            | ABACLOUDA SAS
    AS202753 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | GLOBALGRID SASU
    AS43531  | Unverified (Transit/Peer?)     | PASSIVE (Clean Pipe)           | 0/1            | BSO Network Solutions SAS
    AS211448 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | WEBCONEX SAS
    AS8304   | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | Ecritel SASU
    AS48213  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | ABICOM SAS
    AS215035 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | CONNECT-IX SAS
    AS47600  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | RUBIX DATACENTER SAS
    AS212424 | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/2            | Association des Reseaux de CentraleSupel
    AS199248 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | NUMLOG S.A.S.
    AS201188 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | BJT Partners SAS
    AS200245 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Syndicat Mixte Manche Numerique
    AS199997 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Ippon Hosting SARL
    AS198060 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Darva (Developpement D'applications Sur 
    AS205919 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | ON-X GROUPE SA
    AS205992 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | HERMES INTERNATIONAL SCA
    AS205816 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Elkaim Elie
    AS206568 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | ALTSYSNET.COM SAS
    AS206310 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Waxx SAS
    AS205010 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | LaNetCie SAS
    AS204273 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | SPIE ICS
    AS396950 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | COLLECTIVITE DE SAINT BARTHELEMY
    AS209928 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | ANGELINKS SAS
    AS209823 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/3            | Enki Multimedia EURL
    AS210232 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | PACTOO SAS
    AS213184 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Telyo SAS
    AS34197  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Three Fourteen SASU
    AS30919  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Expertise France SAS
