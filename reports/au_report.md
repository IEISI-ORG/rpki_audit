    [*] Loading Global Audit for AU...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: AU (Australia)
    ====================================================================================================
    Total Networks:      2,998
    Total Cone Gravity:  12,755
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   738 (24.6%) -> Protects 93.8% of Traffic
    VULNERABLE NETWORKS:       912 (30.4%) -> Exposes  2.6% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        470 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict   175 (37.2%)   IPv6 verdict   205 (43.6%)
      VULNERABLE main verdict   254 (54.0%)   IPv6 verdict   241 (51.3%)

    ====================================================================================================
     THE AU CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS7575   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 8040     | 98%    | Australian Academic and Research Network
    AS137409 | VOLATILE                       | VOLATILE                       | 1554     | 100%   | GSL Networks Pty LTD
    AS4826   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 904      | 94%    | Vocus Connect International Backbone
    AS1221   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 553      | 95%    | Telstra Limited
    AS2764   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 402      | 96%    | AAPT Limited
    AS7474   | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 274      | 1%     | SingTel Optus Pty Ltd
    AS38195  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 185      | 92%    | Superloop
    AS4764   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 173      | 93%    | Aussie Fibre Pty Ltd
    AS136557 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 83       | 0%     | Host Universal Pty Ltd
    AS9507   | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 66       | 0%     | NextHop Pty Ltd
    AS58511  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 59       | -      | Swoop (Anycast Global Backbone)
    AS24516  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 49       | 0%     | Virtutel Pty Ltd
    AS63956  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 30       | -      | 5G NETWORK OPERATIONS PTY LTD
    AS9723   | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 21       | -      | iseek Communications Pty Ltd
    AS8888   | VOLATILE                       | VOLATILE                       | 18       | -      | xTom Pty Ltd
    AS134090 | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 16       | 0%     | Leaptel
    AS10143  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 16       | 95%    | Exetel Pty Ltd
    AS7594   | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 15       | -      | On Q
    AS134143 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 14       | 0%     | Kinetix Networks
    AS9268   | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 13       | -      | Over The Wire Pty Ltd

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to AU?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS4826   | 335        | ACTIVE LOCAL ROV               | Vocus Connect International Backbone
    #2   | AS7545   | 257        | VULNERABLE (Atlas Verified)    | TPG Telecom Limited
    #3   | AS1221   | 205        | ACTIVE LOCAL ROV               | Telstra Limited
    #4   | AS7474   | 139        | VULNERABLE (Atlas Verified)    | SingTel Optus Pty Ltd
    #5   | AS4764   | 109        | ACTIVE LOCAL ROV               | Aussie Fibre Pty Ltd
    #6   | AS7575   | 89         | ACTIVE LOCAL ROV               | Australian Academic and Research Network
    #7   | AS38195  | 74         | ACTIVE LOCAL ROV               | Superloop
    #8   | AS15830  | 72         | REGRESSED                      | Equinix, Inc.
    #9   | AS49915  | 58         | PARTIAL: VULNERABLE (Mixed)    | Megaport Global Access
    #10  | AS2764   | 55         | ACTIVE LOCAL ROV               | AAPT Limited
    #11  | AS137409 | 52         | VOLATILE                       | GSL Networks Pty LTD
    #12  | AS174    | 47         | CORE: ACTIVE PROTECTOR         | Cogent Communications, LLC
    #13  | AS6939   | 46         | ACTIVE (Atlas Verified)        | Hurricane Electric LLC
    #14  | AS9507   | 40         | PARTIAL: VULNERABLE (Mixed)    | NextHop Pty Ltd
    #15  | AS24516  | 40         | PARTIAL: VULNERABLE (Mixed)    | Virtutel Pty Ltd
    #16  | AS32787  | 38         | PARTIAL: VULNERABLE (Mixed)    | Akamai (Prolexic)
    #17  | AS58511  | 37         | PARTIAL: VULNERABLE (Mixed)    | Swoop (Anycast Global Backbone)
    #18  | AS136557 | 34         | PARTIAL: VULNERABLE (Mixed)    | Host Universal Pty Ltd
    #19  | AS9268   | 33         | PASSIVE (Clean Pipe)           | Over The Wire Pty Ltd
    #20  | AS20473  | 31         | ACTIVE LOCAL ROV               | The Constant Company, LLC

    ====================================================================================================
     IPv6 DIFFERENCES (AU networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS58511  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | Swoop (Anycast Global Backbone)
    AS7604   | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Zettagrid Pty Ltd
    AS38220  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Amaze Intelligence
    AS9336   | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | XYZ Telecom Pty Ltd
    AS56038  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | RackCorp
    AS142064 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | VergeTel
    AS55766  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | Orro Pty Ltd
    AS7628   | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | CorpCloud Pty Ltd
    AS132808 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | IP Telco
    AS31732  | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/1            | Parsun Network Solutions PTY LTD
    AS58580  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | Fastrack Technology
    AS140967 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Steele Networks Pty Ltd
    AS133434 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | Plesi Pty Ltd
    AS56123  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | VERNet Pty Ltd
    AS132789 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Pivotel Group Pty Limited
    AS45577  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | Intervolve Pty Ltd
    AS132528 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | DIGICEL (AUS) PTY LTD
    AS140646 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | ResetData Pty Ltd
    AS139006 | STUB: PASSIVE (Clean Pipe)     | STUB: VULNERABLE               | 2/3            | Zoho Corporation PTY LTD
    AS139002 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Andor Information Technology Pty Ltd
    AS152884 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | NEP AUSTRALIA PTY LTD
    AS151496 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Department of Customer Service
    AS154843 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | BIC Consolidated
    AS147016 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | WEBSCHOOL.AU PTY LTD
    AS148976 | STUB: PASSIVE (Clean Pipe)     | STUB: VULNERABLE               | 1/1            | Survivable Pty Ltd
    AS149446 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Firmus Grid
    AS24565  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Netcraft Australia Pty Ltd
    AS17898  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Brennan IT
    AS18055  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Department of Human Services
    AS17732  | PROVIDER UNKNOWN (In BGP)      | STUB: PASSIVE (Clean Pipe)     | 0/1            | ac3, Australian Centre for Advanced Comp
