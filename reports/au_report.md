    [*] Loading Global Audit for AU...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: AU (Australia)
    ====================================================================================================
    Total Networks:      3,000
    Total Cone Gravity:  75,984
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   748 (24.9%) -> Protects 99.3% of Traffic
    VULNERABLE NETWORKS:       901 (30.0%) -> Exposes  0.4% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        463 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict   180 (38.9%)   IPv6 verdict   209 (45.1%)
      VULNERABLE main verdict   248 (53.6%)   IPv6 verdict   234 (50.5%)

    ====================================================================================================
     THE AU CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS137409 | VOLATILE                       | VOLATILE                       | 65161    | 100%   | GSL Networks Pty LTD
    AS7575   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 7778     | 99%    | Australian Academic and Research Network
    AS4826   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 882      | 95%    | Vocus Connect International Backbone
    AS1221   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 530      | 95%    | Telstra Limited
    AS2764   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 343      | 93%    | AAPT Limited
    AS7474   | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 270      | 4%     | SingTel Optus Pty Ltd
    AS38195  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 183      | 92%    | Superloop
    AS4764   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 174      | 92%    | Aussie Fibre Pty Ltd
    AS136557 | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 82       | 0%     | Host Universal Pty Ltd
    AS9507   | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 66       | 0%     | NextHop Pty Ltd
    AS58511  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 59       | -      | Swoop (Anycast Global Backbone)
    AS24516  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 49       | 0%     | Virtutel Pty Ltd
    AS63956  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 27       | -      | 5G NETWORK OPERATIONS PTY LTD
    AS9723   | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 21       | -      | iseek Communications Pty Ltd
    AS7594   | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 18       | -      | On Q
    AS8888   | VOLATILE                       | VOLATILE                       | 18       | -      | xTom Pty Ltd
    AS134090 | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 16       | 0%     | Leaptel
    AS10143  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 16       | 96%    | Exetel Pty Ltd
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
    #15  | AS24516  | 40         | PASSIVE (Clean Pipe)           | Virtutel Pty Ltd
    #16  | AS32787  | 38         | PARTIAL: VULNERABLE (Mixed)    | Akamai (Prolexic)
    #17  | AS58511  | 37         | PASSIVE (Clean Pipe)           | Swoop (Anycast Global Backbone)
    #18  | AS136557 | 34         | PASSIVE (Clean Pipe)           | Host Universal Pty Ltd
    #19  | AS9268   | 33         | PASSIVE (Clean Pipe)           | Over The Wire Pty Ltd
    #20  | AS20473  | 31         | ACTIVE (Atlas Verified)        | The Constant Company, LLC

    ====================================================================================================
     IPv6 DIFFERENCES (AU networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS38220  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Amaze Intelligence
    AS7604   | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Zettagrid Pty Ltd
    AS9336   | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | XYZ Telecom Pty Ltd
    AS56038  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | RackCorp
    AS142064 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | VergeTel
    AS132808 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | IP Telco
    AS7628   | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | CorpCloud Pty Ltd
    AS58580  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | Fastrack Technology
    AS133434 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | Plesi Pty Ltd
    AS45577  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | Intervolve Pty Ltd
    AS31732  | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/1            | Parsun Network Solutions PTY LTD
    AS132789 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Pivotel Group Pty Limited
    AS56123  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | VERNet Pty Ltd
    AS132528 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | DIGICEL (AUS) PTY LTD
    AS55766  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | Orro Pty Ltd
    AS147016 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | WEBSCHOOL.AU PTY LTD
    AS140646 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | ResetData Pty Ltd
    AS152884 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | NEP AUSTRALIA PTY LTD
    AS151496 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Department of Customer Service
    AS148976 | STUB: PASSIVE (Clean Pipe)     | STUB: VULNERABLE               | 1/1            | Survivable Pty Ltd
    AS149446 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Firmus Grid
    AS24565  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Netcraft Australia Pty Ltd
    AS24303  | STUB: PASSIVE (Clean Pipe)     | STUB: VULNERABLE               | 1/2            | Gold Corporation
    AS17898  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Brennan IT
    AS18055  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Department of Human Services
    AS17732  | PROVIDER UNKNOWN (In BGP)      | STUB: PASSIVE (Clean Pipe)     | 0/1            | ac3, Australian Centre for Advanced Comp
    AS9297   | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Colocity Pty Ltd
    AS55803  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/3            | Hostopia Australia Web Pty Ltd
    AS136582 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | LIFTUP HOSTING PTY LTD
    AS139006 | STUB: PASSIVE (Clean Pipe)     | STUB: VULNERABLE               | 2/3            | Zoho Corporation PTY LTD
