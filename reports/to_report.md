    [*] Loading Global Audit for TO...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: TO (Tonga)
    ====================================================================================================
    Total Networks:      5
    Total Cone Gravity:  0
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):     2 (40.0%) -> Protects 0.0% of Traffic
    VULNERABLE NETWORKS:         2 (40.0%) -> Exposes  0.0% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        4 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict     2 (50.0%)   IPv6 verdict     3 (75.0%)
      VULNERABLE main verdict     2 (50.0%)   IPv6 verdict     1 (25.0%)

    ====================================================================================================
     THE TO CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS140987 | NOT ROUTED                     | -                              | 0        | -      | Government of Tonga, Ministry of MEIDECC
    AS132831 | STUB: UNRELIABLE               | STUB: UNRELIABLE               | 0        | -      | TokoWireless Limited
    AS132579 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0        | -      | Tonga Cable Limited
    AS38201  | STUB: VOLATILE                 | STUB: VOLATILE                 | 0        | 99%    | Tonga Communications Internet Network
    AS38198  | STUB: ACTIVE LOCAL ROV         | STUB: ACTIVE LOCAL ROV         | 0        | 100%   | Digicel Tonga Ltd

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to TO?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS20473  | 1          | ACTIVE (Atlas Verified)        | The Constant Company, LLC
    #2   | AS135069 | 1          | PASSIVE (Clean Pipe)           | Feenix Communications Limited
    #3   | AS38198  | 1          | STUB: ACTIVE LOCAL ROV         | Digicel Tonga Ltd
    #4   | AS174    | 1          | CORE: ACTIVE PROTECTOR         | Cogent Communications, LLC
    #5   | AS135409 | 1          | PARTIAL: VULNERABLE (Mixed)    | Kacific Broadband Satellites Pte Ltd
    #6   | AS132579 | 1          | STUB: VULNERABLE               | Tonga Cable Limited
    #7   | AS45355  | 1          | ACTIVE LOCAL ROV               | Digicel Fiji Limited

    ====================================================================================================
     IPv6 DIFFERENCES (TO networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS132579 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Tonga Cable Limited
