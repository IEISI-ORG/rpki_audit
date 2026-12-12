    [*] Loading Global Audit for GR...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: GR (Greece)
    ====================================================================================================
    Total Networks:      253
    Total Cone Gravity:  563
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   126 (49.8%) -> Protects 94.0% of Traffic
    VULNERABLE NETWORKS:        93 (36.8%) -> Exposes  3.2% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        88 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict    47 (53.4%)   IPv6 verdict    53 (60.2%)
      VULNERABLE main verdict    39 (44.3%)   IPv6 verdict    34 (38.6%)

    ====================================================================================================
     THE GR CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS8280   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 350      | -      | SYNAPSECOM S.A. Provider of Telecommunic
    AS6799   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 38       | 99%    | Ote SA (Hellenic Telecommunications Orga
    AS1241   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 30       | 97%    | Nova Telecommunications & Media Single M
    AS3329   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 29       | 99%    | Vodafone Greece
    AS5408   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 29       | 98%    | National Infrastructures for Research an
    AS199081 | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 27       | 100%   | Lancom Ltd.
    AS198477 | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 20       | -      | TI SPARKLE GREECE SA
    AS25472  | REGRESSED                      | REGRESSED                      | 16       | 0%     | Nova Telecommunications & Media Single M
    AS56910  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 14       | -      | Digital Realty Hellas Single Member S.A
    AS216285 | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 3        | -      | MYIP NETWORKS G.P.
    AS213835 | PARTIAL: VULNERABLE (Mixed)    | -                              | 2        | -      | Solidity Technology Services SA
    AS200736 | REGRESSED                      | REGRESSED                      | 1        | 0%     | MEDIANET INVEST AE
    AS50919  | REGRESSED                      | REGRESSED                      | 1        | -      | INTERWORKS Single Member S.A.
    AS215492 | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 1        | -      | BUTLER CHAT I.K.E.
    AS56457  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 1        | -      | FASTPATH IKE
    AS35506  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 1        | 100%   | INFORMATION SOCIETY S.A.
    AS200368 | NOT ROUTED                     | -                              | 0        | -      | Abnormal Frequency Single Member P.C.
    AS201293 | STUB: VULNERABLE               | STUB: VULNERABLE               | 0        | -      | OPAP Single-Member S.A.
    AS201321 | STUB: PASSIVE (Clean Pipe)     | STUB: PASSIVE (Clean Pipe)     | 0        | -      | ITQS IKE
    AS201374 | STUB: PASSIVE (Clean Pipe)     | -                              | 0        | -      | Hellenic Parliament

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to GR?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS6799   | 33         | ACTIVE LOCAL ROV               | Ote SA (Hellenic Telecommunications Orga
    #2   | AS1241   | 31         | ACTIVE LOCAL ROV               | Nova Telecommunications & Media Single M
    #3   | AS174    | 28         | CORE: ACTIVE PROTECTOR         | Cogent Communications, LLC
    #4   | AS5408   | 28         | ACTIVE LOCAL ROV               | National Infrastructures for Research an
    #5   | AS3329   | 25         | ACTIVE LOCAL ROV               | Vodafone Greece
    #6   | AS25472  | 22         | REGRESSED                      | Nova Telecommunications & Media Single M
    #7   | AS198477 | 22         | PASSIVE (Clean Pipe)           | TI SPARKLE GREECE SA
    #8   | AS6939   | 19         | ACTIVE (Atlas Verified)        | Hurricane Electric LLC
    #9   | AS56910  | 19         | PARTIAL: VULNERABLE (Mixed)    | Digital Realty Hellas Single Member S.A
    #10  | AS199081 | 16         | ACTIVE LOCAL ROV               | Lancom Ltd.
    #11  | AS6762   | 13         | CORE: ACTIVE PROTECTOR         | Telecom Italia Sparkle (Seabone)
    #12  | AS206735 | 12         | REGRESSED                      | Novelcomm LP
    #13  | AS8280   | 11         | ACTIVE LOCAL ROV               | SYNAPSECOM S.A. Provider of Telecommunic
    #14  | AS3491   | 5          | CORE: ACTIVE PROTECTOR         | PCCW Global (HK) Ltd.
    #15  | AS13335  | 5          | ACTIVE LOCAL ROV (Hardcoded)   | Cloudflare, Inc.
    #16  | AS32787  | 5          | PARTIAL: VULNERABLE (Mixed)    | Akamai (Prolexic)
    #17  | AS3356   | 4          | CORE: ACTIVE PROTECTOR         | Lumen (Level 3)
    #18  | AS29632  | 4          | PASSIVE (Clean Pipe)           | Netassist International EOOD
    #19  | AS8772   | 4          | PARTIAL: VULNERABLE (Mixed)    | Netassist International EOOD
    #20  | AS206652 | 3          | STUB: PASSIVE (Clean Pipe)     | Ioannis Roditis trading as Greekstream N

    ====================================================================================================
     IPv6 DIFFERENCES (GR networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS196945 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Microbase PC
    AS204618 | PROVIDER UNKNOWN (In BGP)      | STUB: PASSIVE (Clean Pipe)     | 0/1            | DIMOS NIKAIAS - AGIOU IOANNI RENTI - MUN
    AS214618 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/3            | Hack The Box Single Member Private Compa
    AS8522   | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Foundation of Research and Technology He
    AS60325  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Optiland Telecommunications I.K.E.
    AS50520  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | HOSTMEIN IKE
