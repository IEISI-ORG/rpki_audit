    [*] Loading Global Audit for PF...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: PF (French Polynesia)
    ====================================================================================================
    Total Networks:      6
    Total Cone Gravity:  3
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):     0 ( 0.0%) -> Protects 0.0% of Traffic
    VULNERABLE NETWORKS:         4 (66.7%) -> Exposes  100.0% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        3 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict     0 ( 0.0%)   IPv6 verdict     0 ( 0.0%)
      VULNERABLE main verdict     3 (100.0%)   IPv6 verdict     3 (100.0%)

    ====================================================================================================
     THE PF CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS55943  | REGRESSED                      | REGRESSED                      | 3        | 9%     | ONATI
    AS139263 | PROVIDER UNKNOWN (In BGP)      | -                              | 0        | -      | Universite de la Polynesie Francaise
    AS9471   | STUB: VULNERABLE               | STUB: VULNERABLE               | 0        | 12%    | ONATI
    AS56017  | STUB: VULNERABLE               | -                              | 0        | 9%     | VITI
    AS138179 | STUB: VULNERABLE               | STUB: VULNERABLE               | 0        | 12%    | PACIFIC MOBILE TELECOM
    AS133896 | NOT ROUTED                     | -                              | 0        | -      | Tahiti Nui Telecom

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to PF?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS55943  | 3          | REGRESSED                      | ONATI
    #2   | AS36149  | 2          | REGRESSED                      | Hawaiian Telcom Services Company, Inc.
    #3   | AS3257   | 1          | CORE: ACTIVE PROTECTOR         | GTT Communications Inc.
    #4   | AS6939   | 1          | ACTIVE (Atlas Verified)        | Hurricane Electric LLC
    #5   | AS174    | 1          | INCONSISTENT                   | Cogent Communications, LLC

Network names and tags: [bgp.tools](https://bgp.tools).
