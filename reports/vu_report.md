    [*] Loading Global Audit for VU...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: VU (Vanuatu)
    ====================================================================================================
    Total Networks:      11
    Total Cone Gravity:  3
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):     1 ( 9.1%) -> Protects 0.0% of Traffic
    VULNERABLE NETWORKS:         5 (45.5%) -> Exposes  100.0% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        2 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict     1 (50.0%)   IPv6 verdict     2 (100.0%)
      VULNERABLE main verdict     0 ( 0.0%)   IPv6 verdict     0 ( 0.0%)

    ====================================================================================================
     THE VU CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS45495  | VULNERABLE                     | -                              | 3        | -      | Interchange Ltd.
    AS155052 | NOT ROUTED                     | -                              | 0        | -      | Telecom Vanuatu Limited
    AS9249   | STUB: VULNERABLE               | -                              | 0        | 0%     | Telecom Vanuatu Limited
    AS136949 | NOT ROUTED                     | -                              | 0        | -      | Engineering Business Services Limited
    AS132429 | STUB: FORTUITOUS ROV           | STUB: FORTUITOUS ROV           | 0        | 100%   | Digicel Vanuatu LTD
    AS132254 | STUB: VULNERABLE               | -                              | 0        | -      | PRIMA DC LIMITED
    AS132228 | STUB: VULNERABLE               | -                              | 0        | -      | Vanuatu Government
    AS132797 | PROVIDER UNKNOWN (In BGP)      | STUB: PASSIVE (Clean Pipe)     | 0        | -      | Vanuatu Internet Exchange (VIX)
    AS131166 | NOT ROUTED                     | -                              | 0        | -      | Wantok Network Limited
    AS133383 | PROVIDER UNKNOWN (In BGP)      | -                              | 0        | -      | Vanuatu Government
    AS45935  | STUB: VULNERABLE               | -                              | 0        | -      | Wantok Network Limited

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to VU?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS45495  | 4          | VULNERABLE                     | Interchange Ltd.
    #2   | AS17819  | 1          | VULNERABLE                     | Equinix Asia Pacific
    #3   | AS38442  | 1          | REGRESSED                      | Vodafone Fiji Limited
    #4   | AS7492   | 1          | STUB: PASSIVE (Clean Pipe)     | Nexon Global Backbone
    #5   | AS45355  | 1          | ACTIVE LOCAL ROV               | Digicel Fiji Limited
    #6   | AS6939   | 1          | ACTIVE (Atlas Verified)        | Hurricane Electric LLC
    #7   | AS133383 | 1          | PROVIDER UNKNOWN (In BGP)      | Vanuatu Government

    ====================================================================================================
     IPv6 DIFFERENCES (VU networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS132797 | PROVIDER UNKNOWN (In BGP)      | STUB: PASSIVE (Clean Pipe)     | 0/1            | Vanuatu Internet Exchange (VIX)
