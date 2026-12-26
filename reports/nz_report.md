    [*] Loading Global Audit for NZ...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: NZ (New Zealand)
    ====================================================================================================
    Total Networks:      700
    Total Cone Gravity:  2,273
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):    46 ( 6.6%) -> Protects 4.8% of Traffic
    VULNERABLE NETWORKS:       366 (52.3%) -> Exposes  12.1% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        163 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict    21 (12.9%)   IPv6 verdict    25 (15.3%)
      VULNERABLE main verdict   131 (80.4%)   IPv6 verdict   128 (78.5%)

    ====================================================================================================
     THE NZ CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS64073  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 1755     | 0%     | Vetta Group
    AS9790   | INCONSISTENT                   | INCONSISTENT                   | 107      | 94%    | Two Degrees Networks Limited
    AS135069 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 66       | 0%     | Feenix Communications Limited
    AS55850  | VOLATILE                       | VOLATILE                       | 52       | 91%    | Mercury NZ Limited
    AS45177  | REGRESSED                      | REGRESSED                      | 47       | 0%     | Devoli
    AS4648   | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 40       | 5%     | Spark New Zealand
    AS38022  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 32       | -      | REANNZ National Research and Education N
    AS4768   | VULNERABLE                     | VULNERABLE                     | 31       | 1%     | One New Zealand Group Limited
    AS23838  | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 21       | -      | Solarix Networks Limited
    AS18400  | VULNERABLE                     | VULNERABLE                     | 17       | -      | Xtreme Networks Limited
    AS24324  | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 13       | 1%     | Kordia Limited
    AS4049   | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 12       | 0%     | CELLO GROUP LIMITED
    AS56030  | VULNERABLE                     | VULNERABLE                     | 11       | 0%     | Voyager Internet Ltd.
    AS23655  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 8        | 93%    | 2degrees Networks Limited
    AS4771   | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 8        | 0%     | Spark New Zealand Trading Ltd.
    AS138398 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 6        | -      | Prodigi Technology Services Limited
    AS151336 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 5        | -      | Verge
    AS17705  | REGRESSED                      | REGRESSED                      | 5        | 65%    | InSPire Net Ltd
    AS45637  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 4        | 0%     | UniFone New Zealand Ltd
    AS24183  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 4        | -      | DTS LTD

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to NZ?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS9790   | 68         | INCONSISTENT                   | Two Degrees Networks Limited
    #2   | AS135069 | 54         | PARTIAL: VULNERABLE (Mixed)    | Feenix Communications Limited
    #3   | AS45177  | 42         | REGRESSED                      | Devoli
    #4   | AS4768   | 32         | VULNERABLE                     | One New Zealand Group Limited
    #5   | AS4648   | 31         | PASSIVE (Clean Pipe)           | Spark New Zealand
    #6   | AS38022  | 29         | PARTIAL: VULNERABLE (Mixed)    | REANNZ National Research and Education N
    #7   | AS55850  | 27         | VOLATILE                       | Mercury NZ Limited
    #8   | AS23838  | 24         | VULNERABLE (Atlas Verified)    | Solarix Networks Limited
    #9   | AS4826   | 18         | ACTIVE LOCAL ROV               | Vocus Connect International Backbone
    #10  | AS64073  | 14         | PARTIAL: VULNERABLE (Mixed)    | Vetta Group
    #11  | AS18400  | 14         | VULNERABLE                     | Xtreme Networks Limited
    #12  | AS24324  | 13         | VULNERABLE (Atlas Verified)    | Kordia Limited
    #13  | AS56030  | 12         | VULNERABLE                     | Voyager Internet Ltd.
    #14  | AS23655  | 12         | ACTIVE LOCAL ROV               | 2degrees Networks Limited
    #15  | AS13335  | 12         | ACTIVE LOCAL ROV (Hardcoded)   | Cloudflare, Inc.
    #16  | AS174    | 11         | INCONSISTENT                   | Cogent Communications, LLC
    #17  | AS6939   | 11         | ACTIVE (Atlas Verified)        | Hurricane Electric LLC
    #18  | AS32787  | 10         | PARTIAL: VULNERABLE (Mixed)    | Akamai (Prolexic)
    #19  | AS4049   | 9          | PARTIAL: VULNERABLE (Mixed)    | CELLO GROUP LIMITED
    #20  | AS9500   | 7          | PARTIAL: VULNERABLE (Mixed)    | One New Zealand Group Limited

    ====================================================================================================
     IPv6 DIFFERENCES (NZ networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS9303   | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | The Digital Lab 2007 Limited
    AS136797 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Turbo I.T Limited
    AS132857 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | FULL FLAVOUR LIMITED
    AS134433 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | REDSHIELD SECURITY LIMITED

Network names and tags: [bgp.tools](https://bgp.tools).
