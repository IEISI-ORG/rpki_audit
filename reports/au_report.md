    [*] Loading Global Audit for AU...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: AU (Australia)
    ====================================================================================================
    Total Networks:      2,936
    Total Cone Gravity:  12,799
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   709 (24.1%) -> Protects 95.0% of Traffic
    VULNERABLE NETWORKS:       868 (29.6%) -> Exposes  2.6% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        464 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict   174 (37.5%)   IPv6 verdict   202 (43.5%)
      VULNERABLE main verdict   254 (54.7%)   IPv6 verdict   239 (51.5%)

    ====================================================================================================
     THE AU CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS7575   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 7894     | 92%    | Australian Academic and Research Network
    AS64073  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 1852     | 0%     | Vetta Group
    AS4826   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 875      | 95%    | Vocus Connect International Backbone
    AS1221   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 515      | 94%    | Telstra Limited
    AS2764   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 346      | 92%    | AAPT Limited
    AS7474   | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 276      | 0%     | SingTel Optus Pty Ltd
    AS38195  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 183      | 90%    | Superloop
    AS4764   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 178      | 91%    | Aussie Fibre Pty Ltd
    AS136557 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 85       | 0%     | Host Universal Pty Ltd
    AS9507   | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 63       | 0%     | NextHop Pty Ltd
    AS58511  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 62       | -      | Swoop (Anycast Global Backbone)
    AS24516  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 48       | 0%     | Virtutel Pty Ltd
    AS63956  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 27       | -      | 5G NETWORK OPERATIONS PTY LTD
    AS9723   | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 21       | -      | iseek Communications Pty Ltd
    AS9268   | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 18       | -      | Over The Wire Pty Ltd
    AS7594   | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 18       | 0%     | On Q
    AS8888   | VOLATILE                       | VOLATILE                       | 18       | 97%    | xTom Pty Ltd
    AS10143  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 16       | 94%    | Exetel Pty Ltd
    AS134090 | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 15       | 0%     | Leaptel
    AS134143 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 14       | 0%     | Kinetix Networks

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to AU?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS4826   | 341        | ACTIVE LOCAL ROV               | Vocus Connect International Backbone
    #2   | AS7545   | 255        | VULNERABLE (Atlas Verified)    | TPG Telecom Limited
    #3   | AS1221   | 211        | ACTIVE LOCAL ROV               | Telstra Limited
    #4   | AS7474   | 140        | VULNERABLE (Atlas Verified)    | SingTel Optus Pty Ltd
    #5   | AS4764   | 108        | ACTIVE LOCAL ROV               | Aussie Fibre Pty Ltd
    #6   | AS7575   | 90         | ACTIVE LOCAL ROV               | Australian Academic and Research Network
    #7   | AS38195  | 71         | ACTIVE LOCAL ROV               | Superloop
    #8   | AS15830  | 61         | REGRESSED                      | Equinix, Inc.
    #9   | AS137409 | 56         | VOLATILE                       | GSL Networks Pty LTD
    #10  | AS2764   | 55         | ACTIVE LOCAL ROV               | AAPT Limited
    #11  | AS49915  | 47         | PARTIAL: VULNERABLE (Mixed)    | Megaport Global Access
    #12  | AS174    | 42         | CORE: ACTIVE PROTECTOR         | Cogent Communications, LLC
    #13  | AS9507   | 42         | PARTIAL: VULNERABLE (Mixed)    | NextHop Pty Ltd
    #14  | AS24516  | 40         | PASSIVE (Clean Pipe)           | Virtutel Pty Ltd
    #15  | AS6939   | 39         | ACTIVE (Atlas Verified)        | Hurricane Electric LLC
    #16  | AS58511  | 37         | PASSIVE (Clean Pipe)           | Swoop (Anycast Global Backbone)
    #17  | AS136557 | 36         | PARTIAL: VULNERABLE (Mixed)    | Host Universal Pty Ltd
    #18  | AS9268   | 33         | PASSIVE (Clean Pipe)           | Over The Wire Pty Ltd
    #19  | AS32787  | 29         | PARTIAL: VULNERABLE (Mixed)    | Akamai (Prolexic)
    #20  | AS63956  | 26         | PASSIVE (Clean Pipe)           | 5G NETWORK OPERATIONS PTY LTD

    ====================================================================================================
     IPv6 DIFFERENCES (AU networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS7604   | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Zettagrid Pty Ltd
    AS38220  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Amaze Intelligence
    AS9336   | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | XYZ Telecom Pty Ltd
    AS56038  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | RackCorp
    AS7628   | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | CorpCloud Pty Ltd
    AS132808 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | IP Telco
    AS31732  | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/1            | Parsun Network Solutions PTY LTD
    AS132528 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | DIGICEL (AUS) PTY LTD
    AS45577  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | Intervolve Pty Ltd
    AS55766  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | Orro Pty Ltd
    AS132789 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Pivotel Group Pty Limited
    AS133434 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | Plesi Pty Ltd
    AS56123  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | VERNet Pty Ltd
    AS147016 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | WEBSCHOOL.AU PTY LTD
    AS140646 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | ResetData Pty Ltd
    AS152884 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | NEP AUSTRALIA PTY LTD
    AS151496 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Department of Customer Service
    AS152093 | PROVIDER UNKNOWN (In BGP)      | STUB: PASSIVE (Clean Pipe)     | 0/1            | VakaNet Limited
    AS148976 | STUB: PASSIVE (Clean Pipe)     | STUB: VULNERABLE               | 1/1            | Survivable Pty Ltd
    AS149446 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Firmus Grid
    AS401560 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | OneCable Network LLC
    AS24565  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Netcraft Australia Pty Ltd
    AS24303  | STUB: PASSIVE (Clean Pipe)     | STUB: VULNERABLE               | 1/2            | Gold Corporation
    AS2713   | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | BBIX Australia Pty Ltd
    AS17898  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Brennan IT
    AS18055  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Department of Human Services
    AS9297   | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Colocity Pty Ltd
    AS136582 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | LIFTUP HOSTING PTY LTD
    AS138525 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Miniport Pty Ltd
    AS139006 | STUB: PASSIVE (Clean Pipe)     | STUB: VULNERABLE               | 2/3            | Zoho Corporation PTY LTD
