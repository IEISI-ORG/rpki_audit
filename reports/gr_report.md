    [*] Loading Global Audit for GR...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: GR (Greece)
    ====================================================================================================
    Total Networks:      262
    Total Cone Gravity:  600
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   116 (44.3%) -> Protects 90.3% of Traffic
    VULNERABLE NETWORKS:       109 (41.6%) -> Exposes  6.3% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        93 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict    43 (46.2%)   IPv6 verdict    49 (52.7%)
      VULNERABLE main verdict    44 (47.3%)   IPv6 verdict    40 (43.0%)

    ====================================================================================================
     THE GR CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS8280   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 363      | -      | SYNAPSECOM S.A. Provider of Telecommunic
    AS6799   | ACTIVE (Atlas Verified)        | ACTIVE (Atlas Verified)        | 38       | 99%    | Ote SA (Hellenic Telecommunications Orga
    AS3329   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 30       | 99%    | Vodafone Greece
    AS1241   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 30       | 97%    | Nova Telecommunications & Media Single M
    AS5408   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 29       | 99%    | National Infrastructures for Research an
    AS199081 | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 27       | 100%   | Lancom Ltd.
    AS25472  | REGRESSED                      | REGRESSED                      | 20       | 1%     | Nova Telecommunications & Media Single M
    AS198477 | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 20       | -      | TI SPARKLE GREECE SA
    AS56910  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 14       | -      | Digital Realty Hellas Single Member S.A
    AS206735 | REGRESSED                      | REGRESSED                      | 11       | 0%     | Novelcomm LP
    AS216285 | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 3        | -      | MYIP NETWORKS G.P.
    AS4601   | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 2        | -      | Antonios A. Chariton
    AS12713  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 2        | -      | Ote SA (Hellenic Telecommunications Orga
    AS213835 | VULNERABLE                     | -                              | 2        | -      | Solidity Technology Services SA
    AS212337 | VULNERABLE                     | VULNERABLE                     | 1        | 0%     | Andreas Andrianopoulos, trading as Patra
    AS56457  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 1        | -      | FASTPATH IKE
    AS215492 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 1        | -      | BUTLER CHAT I.K.E.
    AS51505  | REGRESSED                      | REGRESSED                      | 1        | 0%     | Dimosia Epicheirisi Ilektrismou Anonymi 
    AS200736 | REGRESSED                      | REGRESSED                      | 1        | 0%     | MEDIANET INVEST AE
    AS196945 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 1        | -      | Microbase PC

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to GR?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS1241   | 30         | ACTIVE LOCAL ROV               | Nova Telecommunications & Media Single M
    #2   | AS6799   | 30         | ACTIVE (Atlas Verified)        | Ote SA (Hellenic Telecommunications Orga
    #3   | AS174    | 29         | INCONSISTENT                   | Cogent Communications, LLC
    #4   | AS5408   | 28         | ACTIVE LOCAL ROV               | National Infrastructures for Research an
    #5   | AS3329   | 24         | ACTIVE LOCAL ROV               | Vodafone Greece
    #6   | AS198477 | 22         | PASSIVE (Clean Pipe)           | TI SPARKLE GREECE SA
    #7   | AS199081 | 21         | ACTIVE LOCAL ROV               | Lancom Ltd.
    #8   | AS25472  | 20         | REGRESSED                      | Nova Telecommunications & Media Single M
    #9   | AS6939   | 18         | ACTIVE (Atlas Verified)        | Hurricane Electric LLC
    #10  | AS6762   | 17         | CORE: ACTIVE PROTECTOR         | Telecom Italia Sparkle (Seabone)
    #11  | AS56910  | 17         | PARTIAL: VULNERABLE (Mixed)    | Digital Realty Hellas Single Member S.A
    #12  | AS206735 | 12         | REGRESSED                      | Novelcomm LP
    #13  | AS8280   | 10         | ACTIVE LOCAL ROV               | SYNAPSECOM S.A. Provider of Telecommunic
    #14  | AS3356   | 8          | CORE: ACTIVE PROTECTOR         | Lumen (Level 3)
    #15  | AS3491   | 6          | CORE: ACTIVE PROTECTOR         | PCCW Global (HK) Ltd.
    #16  | AS32787  | 6          | PARTIAL: VULNERABLE (Mixed)    | Akamai (Prolexic)
    #17  | AS1299   | 5          | CORE: ACTIVE PROTECTOR         | Arelion (fka. Telia Carrier)
    #18  | AS57463  | 5          | PARTIAL: VULNERABLE (Mixed)    | NetIX Communications JSC
    #19  | AS13335  | 4          | ACTIVE LOCAL ROV (Hardcoded)   | Cloudflare, Inc.
    #20  | AS9002   | 4          | ACTIVE LOCAL ROV               | RETN Limited

    ====================================================================================================
     IPv6 DIFFERENCES (GR networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS196945 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | Microbase PC
    AS204618 | PROVIDER UNKNOWN (In BGP)      | STUB: PASSIVE (Clean Pipe)     | 0/1            | DIMOS NIKAIAS - AGIOU IOANNI RENTI - MUN
    AS8522   | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Foundation of Research and Technology He
    AS60325  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Optiland Telecommunications I.K.E.
    AS48172  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Inter Telecom O.E.
    AS50520  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | HOSTMEIN IKE

Network names and tags: [bgp.tools](https://bgp.tools).
