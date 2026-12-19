    [*] Loading Global Audit for CN...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: CN (China)
    ====================================================================================================
    Total Networks:      6,468
    Total Cone Gravity:  5,983
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):    60 ( 0.9%) -> Protects 69.2% of Traffic
    VULNERABLE NETWORKS:      4984 (77.1%) -> Exposes  20.0% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        4,842 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict    53 ( 1.1%)   IPv6 verdict    62 ( 1.3%)
      VULNERABLE main verdict  4771 (98.5%)   IPv6 verdict  4766 (98.4%)

    ====================================================================================================
     THE CN CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS38255  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 4072     | -      | China Education and Research Network (CE
    AS4134   | REGRESSED                      | REGRESSED                      | 446      | 0%     | China Telecom Backbone
    AS205794 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 348      | -      | JINZE YANG
    AS4837   | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 127      | 8%     | China Unicom Backbone
    AS10099  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 99       | 0%     | China Unicom Global
    AS4808   | VULNERABLE                     | VULNERABLE                     | 95       | 7%     | China Unicom Beijing Province Network
    AS139317 | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 67       | -      | Ningbo Dahuamao Information Technology C
    AS4847   | REGRESSED                      | REGRESSED                      | 65       | 0%     | China Telecom Beijing Province Network
    AS4809   | REGRESSED                      | REGRESSED                      | 43       | 2%     | China Telecom Next Generation Carrier Ne
    AS17621  | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 42       | 7%     | China Unicom Shanghai network
    AS4812   | REGRESSED                      | REGRESSED                      | 41       | 0%     | China Telecom Shanghai Province Network
    AS9425   | VULNERABLE                     | VULNERABLE                     | 40       | -      | Future Internet Technology Infrastructur
    AS38272  | VULNERABLE                     | VULNERABLE                     | 39       | -      | China Education and Research Network (CE
    AS23910  | REGRESSED                      | REGRESSED                      | 36       | -      | China Next Generation Internet CERNET2
    AS56048  | VULNERABLE                     | VULNERABLE                     | 34       | 2%     | China Mobile Group Beijing Company
    AS146788 | VULNERABLE                     | VULNERABLE                     | 34       | -      | China Broadcasting Network Co., Ltd
    AS9808   | VULNERABLE                     | VULNERABLE                     | 33       | 0%     | China Mobile Backbone
    AS7720   | VULNERABLE                     | VULNERABLE                     | 32       | -      | Skywolf Technology LLC
    AS4538   | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 22       | 0%     | China Education and Research Network Cen
    AS24400  | VULNERABLE                     | VULNERABLE                     | 22       | 0%     | Shanghai Mobile Communications Co.,Ltd.

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to CN?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS38255  | 3859       | PASSIVE (Clean Pipe)           | China Education and Research Network (CE
    #2   | AS4134   | 142        | REGRESSED                      | China Telecom Backbone
    #3   | AS20473  | 73         | ACTIVE (Atlas Verified)        | The Constant Company, LLC
    #4   | AS4847   | 64         | REGRESSED                      | China Telecom Beijing Province Network
    #5   | AS139317 | 63         | PASSIVE (Clean Pipe)           | Ningbo Dahuamao Information Technology C
    #6   | AS4808   | 62         | VULNERABLE                     | China Unicom Beijing Province Network
    #7   | AS4837   | 57         | PARTIAL: VULNERABLE (Mixed)    | China Unicom Backbone
    #8   | AS38272  | 40         | VULNERABLE                     | China Education and Research Network (CE
    #9   | AS9425   | 40         | VULNERABLE                     | Future Internet Technology Infrastructur
    #10  | AS9808   | 36         | VULNERABLE                     | China Mobile Backbone
    #11  | AS4812   | 34         | REGRESSED                      | China Telecom Shanghai Province Network
    #12  | AS56048  | 33         | VULNERABLE                     | China Mobile Group Beijing Company
    #13  | AS44324  | 31         | ACTIVE LOCAL ROV               | MoeDove LLC
    #14  | AS17621  | 30         | VULNERABLE (Atlas Verified)    | China Unicom Shanghai network
    #15  | AS53667  | 26         | ACTIVE LOCAL ROV               | FranTech Solutions
    #16  | AS24400  | 26         | VULNERABLE                     | Shanghai Mobile Communications Co.,Ltd.
    #17  | AS4809   | 21         | REGRESSED                      | China Telecom Next Generation Carrier Ne
    #18  | AS34927  | 20         | PARTIAL: VULNERABLE (Mixed)    | iFog GmbH
    #19  | AS6939   | 20         | ACTIVE (Atlas Verified)        | Hurricane Electric LLC
    #20  | AS23910  | 19         | REGRESSED                      | China Next Generation Internet CERNET2

    ====================================================================================================
     IPv6 DIFFERENCES (CN networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS10099  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | China Unicom Global
    AS23911  | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/1            | China Next Generation Internet Beijing I
    AS48589  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Tiger Network Limited
    AS146762 | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/1            | NATIONAL(SHANGHAI) NEW-TYPE INTERNET EXC
    AS214432 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | ZHILIAN TECHNOLOGY CO., LTD.
    AS201674 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Wen ZhangYu
    AS206843 | PROVIDER UNKNOWN (In BGP)      | STUB: PASSIVE (Clean Pipe)     | 0/1            | Jikai Ren
    AS142132 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | 263 Global Communications Limited
    AS211843 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Nanjing Tiankai Information Technology C
    AS138538 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | VPSOR-GLOBAL
