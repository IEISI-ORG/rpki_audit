    [*] Loading Global Audit for NA...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: NA (Namibia)
    ====================================================================================================
    Total Networks:      17
    Total Cone Gravity:  112
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):     1 ( 5.9%) -> Protects 0.0% of Traffic
    VULNERABLE NETWORKS:        12 (70.6%) -> Exposes  92.9% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        4 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict     0 ( 0.0%)   IPv6 verdict     1 (25.0%)
      VULNERABLE main verdict     2 (50.0%)   IPv6 verdict     2 (50.0%)

    ====================================================================================================
     THE NA CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS33763  | REGRESSED                      | REGRESSED                      | 104      | 0%     | Paratus Telecommunications Limited
    AS37009  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 4        | 0%     | MTC - Mobile Telecommunications, Ltd.
    AS20459  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 4        | -      | Telecom Namibia
    AS329626 | REGRESSED                      | REGRESSED                      | 0        | -      | Oryx Fibre Infrastructure (Pty) Ltd
    AS329665 | STUB: PASSIVE (Clean Pipe)     | -                              | 0        | -      | NamPower
    AS329395 | STUB: VULNERABLE               | -                              | 0        | -      | Rocketnet Internet Namibia
    AS329067 | STUB: VULNERABLE               | -                              | 0        | -      | Click Cloud Hosting Services CC
    AS329115 | NOT ROUTED                     | -                              | 0        | -      | Africa Online (Africa) (Pty) Ltd
    AS327842 | NOT ROUTED                     | -                              | 0        | -      | Trustco Group Holdings
    AS327694 | STUB: VULNERABLE               | -                              | 0        | -      | NamPower
    AS22735  | STUB: VULNERABLE               | -                              | 0        | -      | Government of the Republic of Namibia
    AS30896  | STUB: VULNERABLE               | -                              | 0        | -      | Afsat Communications Ltd
    AS37513  | STUB: VULNERABLE               | -                              | 0        | -      | Namibia University of Science and Techno
    AS36999  | STUB: VULNERABLE               | -                              | 0        | -      | Telecom Namibia
    AS36996  | STUB: VULNERABLE               | -                              | 0        | 2%     | Telecom Namibia
    AS37026  | STUB: VULNERABLE               | -                              | 0        | -      | Salt Essential Information Technology
    AS37201  | STUB: VULNERABLE               | -                              | 0        | -      | Bank Windhoek

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to NA?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS20459  | 5          | PARTIAL: VULNERABLE (Mixed)    | Telecom Namibia
    #2   | AS37009  | 4          | PARTIAL: VULNERABLE (Mixed)    | MTC - Mobile Telecommunications, Ltd.
    #3   | AS174    | 3          | CORE: ACTIVE PROTECTOR         | Cogent Communications, LLC
    #4   | AS33763  | 3          | REGRESSED                      | Paratus Telecommunications Limited
    #5   | AS30844  | 2          | VULNERABLE (Atlas Verified)    | Liquid Intelligent Technologies 
    #6   | AS3741   | 2          | REGRESSED                      | Dimension Data
    #7   | AS37662  | 2          | PARTIAL: VULNERABLE (Mixed)    | West Indian Ocean Cable Company (WIOCC)
    #8   | AS37184  | 1          | STUB: VULNERABLE               | Powertel Communications
    #9   | AS2914   | 1          | CORE: ACTIVE PROTECTOR         | NTT America, Inc.
    #10  | AS37447  | 1          | PARTIAL: VULNERABLE (Mixed)    | ORANGE RDC
    #11  | AS205996 | 1          | PASSIVE (Clean Pipe)           | Interfiber Ltd
    #12  | AS37195  | 1          | NOT ROUTED                     | NAPAfrica
    #13  | AS37613  | 1          | PASSIVE (Clean Pipe)           | DOLPHIN TELECOMMUNICATION LIMITED
    #14  | AS6453   | 1          | CORE: ACTIVE PROTECTOR         | TATA Communications (America) Inc
    #15  | AS6939   | 1          | ACTIVE (Atlas Verified)        | Hurricane Electric LLC
    #16  | AS19711  | 1          | REGRESSED                      | SWAZILAND PTC
    #17  | AS37100  | 1          | ACTIVE LOCAL ROV               | SEACOM Limited
    #18  | AS329395 | 1          | STUB: VULNERABLE               | Rocketnet Internet Namibia
    #19  | AS37468  | 1          | ACTIVE LOCAL ROV               | Angola Cables
    #20  | AS327693 | 1          | VULNERABLE                     | Echotel Pty Ltd

    ====================================================================================================
     IPv6 DIFFERENCES (NA networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS20459  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | Telecom Namibia
