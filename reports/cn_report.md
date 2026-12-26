    [*] Loading Global Audit for CN...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: CN (China)
    ====================================================================================================
    Total Networks:      6,494
    Total Cone Gravity:  6,242
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):    66 ( 1.0%) -> Protects 66.8% of Traffic
    VULNERABLE NETWORKS:      5005 (77.1%) -> Exposes  21.4% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        4,853 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict    53 ( 1.1%)   IPv6 verdict    59 ( 1.2%)
      VULNERABLE main verdict  4784 (98.6%)   IPv6 verdict  4781 (98.5%)

    ====================================================================================================
     THE CN CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS38255  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 4086     | -      | China Education and Research Network (CE
    AS4134   | REGRESSED                      | REGRESSED                      | 416      | 0%     | China Telecom Backbone
    AS205794 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 340      | -      | JINZE YANG
    AS24429  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 326      | -      | Alibaba Cloud
    AS4837   | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 126      | 8%     | China Unicom Backbone
    AS4808   | VULNERABLE                     | VULNERABLE                     | 97       | 6%     | China Unicom Beijing Province Network
    AS139317 | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 66       | -      | Ningbo Dahuamao Information Technology C
    AS4847   | REGRESSED                      | REGRESSED                      | 65       | 0%     | China Telecom Beijing Province Network
    AS9808   | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 52       | 0%     | China Mobile Backbone
    AS56048  | VULNERABLE                     | VULNERABLE                     | 50       | 0%     | China Mobile Group Beijing Company
    AS4809   | REGRESSED                      | REGRESSED                      | 44       | 1%     | China Telecom Next Generation Carrier Ne
    AS17621  | VULNERABLE                     | VULNERABLE                     | 41       | 6%     | China Unicom Shanghai network
    AS4812   | REGRESSED                      | REGRESSED                      | 41       | 0%     | China Telecom Shanghai Province Network
    AS9425   | VULNERABLE                     | VULNERABLE                     | 40       | -      | Future Internet Technology Infrastructur
    AS38272  | VULNERABLE                     | VULNERABLE                     | 39       | -      | China Education and Research Network (CE
    AS23910  | REGRESSED                      | REGRESSED                      | 36       | -      | China Next Generation Internet CERNET2
    AS146788 | VULNERABLE                     | VULNERABLE                     | 34       | -      | China Broadcasting Network Co., Ltd
    AS24400  | VULNERABLE                     | VULNERABLE                     | 33       | 0%     | Shanghai Mobile Communications Co.,Ltd.
    AS4538   | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 21       | 0%     | China Education and Research Network Cen
    AS56040  | VULNERABLE                     | VULNERABLE                     | 20       | 0%     | China Mobile Group GuangDong Company

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to CN?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS38255  | 3859       | PASSIVE (Clean Pipe)           | China Education and Research Network (CE
    #2   | AS4134   | 142        | REGRESSED                      | China Telecom Backbone
    #3   | AS20473  | 88         | ACTIVE (Atlas Verified)        | The Constant Company, LLC
    #4   | AS4847   | 65         | REGRESSED                      | China Telecom Beijing Province Network
    #5   | AS139317 | 64         | PASSIVE (Clean Pipe)           | Ningbo Dahuamao Information Technology C
    #6   | AS4808   | 62         | VULNERABLE                     | China Unicom Beijing Province Network
    #7   | AS4837   | 55         | VULNERABLE (Atlas Verified)    | China Unicom Backbone
    #8   | AS38272  | 40         | VULNERABLE                     | China Education and Research Network (CE
    #9   | AS9425   | 40         | VULNERABLE                     | Future Internet Technology Infrastructur
    #10  | AS9808   | 36         | VULNERABLE (Atlas Verified)    | China Mobile Backbone
    #11  | AS4812   | 35         | REGRESSED                      | China Telecom Shanghai Province Network
    #12  | AS56048  | 33         | VULNERABLE                     | China Mobile Group Beijing Company
    #13  | AS6939   | 31         | ACTIVE (Atlas Verified)        | Hurricane Electric LLC
    #14  | AS44324  | 30         | ACTIVE LOCAL ROV               | MoeDove LLC
    #15  | AS53667  | 30         | ACTIVE LOCAL ROV               | FranTech Solutions
    #16  | AS17621  | 29         | VULNERABLE                     | China Unicom Shanghai network
    #17  | AS34927  | 26         | PARTIAL: VULNERABLE (Mixed)    | iFog GmbH
    #18  | AS24400  | 24         | VULNERABLE                     | Shanghai Mobile Communications Co.,Ltd.
    #19  | AS4809   | 21         | REGRESSED                      | China Telecom Next Generation Carrier Ne
    #20  | AS7720   | 21         | VULNERABLE                     | Skywolf Technology LLC

    ====================================================================================================
     IPv6 DIFFERENCES (CN networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS134578 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | UNION FU WAH DIGITAL TECHNOLOGY LIMITED
    AS23911  | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/1            | China Next Generation Internet Beijing I
    AS146762 | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/1            | NATIONAL(SHANGHAI) NEW-TYPE INTERNET EXC
    AS24151  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 6/6            | China Internet Network Infomation Center
    AS201674 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Wen ZhangYu
    AS206843 | PROVIDER UNKNOWN (In BGP)      | STUB: PASSIVE (Clean Pipe)     | 0/1            | Jikai Ren
    AS211843 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Nanjing Tiankai Information Technology C
    AS24413  | STUB: PASSIVE (Clean Pipe)     | STUB: VULNERABLE               | 1/2            | 263 Shanghai Communications Ltd.
    AS18257  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | ChangZhou Bitcomm Software Technology Co
    AS137995 | STUB: PASSIVE (Clean Pipe)     | STUB: VULNERABLE               | 1/3            | Shuangyu Communications Technology Co., 
    AS44421  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/3            | Yifu Yu

Network names and tags: [bgp.tools](https://bgp.tools).
