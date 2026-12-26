    [*] Loading Global Audit for NR...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: NR (Nauru)
    ====================================================================================================
    Total Networks:      5
    Total Cone Gravity:  0
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):     1 (20.0%) -> Protects 0.0% of Traffic
    VULNERABLE NETWORKS:         3 (60.0%) -> Exposes  0.0% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        2 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict     0 ( 0.0%)   IPv6 verdict     0 ( 0.0%)
      VULNERABLE main verdict     2 (100.0%)   IPv6 verdict     2 (100.0%)

    ====================================================================================================
     THE NR CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS140504 | REGRESSED                      | REGRESSED                      | 0        | 0%     | Digicel Nauru Corporation
    AS141368 | STUB: VULNERABLE               | -                              | 0        | -      | ICT
    AS152706 | STUB: VOLATILE                 | -                              | 0        | 99%    | Neotel
    AS55723  | NOT ROUTED                     | -                              | 0        | -      | Digicel Nauru
    AS55722  | STUB: VULNERABLE               | STUB: VULNERABLE               | 0        | -      | Cenpac Net Inc

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to NR?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS132528 | 1          | PARTIAL: VULNERABLE (Mixed)    | DIGICEL (AUS) PTY LTD
    #2   | AS12684  | 1          | REGRESSED                      | SES ASTRA S.A.
    #3   | AS55722  | 1          | STUB: VULNERABLE               | Cenpac Net Inc
    #4   | AS14593  | 1          | VULNERABLE (Atlas Verified)    | SpaceX Starlink

Network names and tags: [bgp.tools](https://bgp.tools).
