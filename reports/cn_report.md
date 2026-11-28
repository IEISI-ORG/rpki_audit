    [*] Loading Global Audit for CN...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: CN (China)
    ====================================================================================================
    Total Networks:      6,493
    Total Cone Gravity:  6,224
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):    80 ( 1.2%) -> Protects 68.7% of Traffic
    VULNERABLE NETWORKS:      5082 (78.3%) -> Exposes  18.0% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        4,951 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict    65 ( 1.3%)   IPv6 verdict    75 ( 1.5%)
      VULNERABLE main verdict  4867 (98.3%)   IPv6 verdict  4858 (98.1%)

    ====================================================================================================
     THE CN CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS38255  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 4183     | -      | China Education and Research Network (CE
    AS4134   | REGRESSED                      | REGRESSED                      | 414      | 0%     | China Telecom Backbone
    AS205794 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 356      | -      | JINZE YANG
    AS24429  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 245      | -      | Alibaba Cloud
    AS4837   | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 119      | 9%     | China Unicom Backbone
    AS4808   | VULNERABLE                     | VULNERABLE                     | 70       | 6%     | China Unicom Beijing Province Network
    AS139317 | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 69       | -      | Ningbo Dahuamao Information Technology C
    AS4847   | VULNERABLE                     | VULNERABLE                     | 64       | 0%     | China Telecom Beijing Province Network
    AS9808   | VULNERABLE                     | VULNERABLE                     | 57       | 0%     | China Mobile Backbone
    AS56048  | VULNERABLE                     | VULNERABLE                     | 51       | 0%     | China Mobile Group Beijing Company
    AS4809   | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 44       | 0%     | China Telecom Next Generation Carrier Ne
    AS4812   | REGRESSED                      | REGRESSED                      | 41       | 0%     | China Telecom Shanghai Province Network
    AS9425   | VULNERABLE                     | VULNERABLE                     | 40       | -      | Future Internet Technology Infrastructur
    AS38272  | VULNERABLE                     | VULNERABLE                     | 39       | -      | China Education and Research Network (CE
    AS23910  | REGRESSED                      | REGRESSED                      | 36       | 1%     | China Next Generation Internet CERNET2
    AS24400  | VULNERABLE                     | VULNERABLE                     | 34       | 0%     | Shanghai Mobile Communications Co.,Ltd.
    AS146788 | VULNERABLE                     | VULNERABLE                     | 34       | -      | China Broadcasting Network Co., Ltd
    AS17621  | VULNERABLE                     | VULNERABLE                     | 33       | 6%     | China Unicom Shanghai network
    AS4538   | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 22       | 0%     | China Education and Research Network Cen
    AS56040  | VULNERABLE                     | VULNERABLE                     | 19       | 0%     | China Mobile Group GuangDong Company

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to CN?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS38255  | 3859       | PASSIVE (Clean Pipe)           | China Education and Research Network (CE
    #2   | AS4134   | 142        | REGRESSED                      | China Telecom Backbone
    #3   | AS20473  | 89         | ACTIVE LOCAL ROV               | The Constant Company, LLC
    #4   | AS139317 | 68         | PASSIVE (Clean Pipe)           | Ningbo Dahuamao Information Technology C
    #5   | AS4847   | 65         | VULNERABLE                     | China Telecom Beijing Province Network
    #6   | AS4808   | 62         | VULNERABLE                     | China Unicom Beijing Province Network
    #7   | AS4837   | 55         | PARTIAL: VULNERABLE (Mixed)    | China Unicom Backbone
    #8   | AS38272  | 40         | VULNERABLE                     | China Education and Research Network (CE
    #9   | AS9425   | 40         | VULNERABLE                     | Future Internet Technology Infrastructur
    #10  | AS9808   | 36         | VULNERABLE                     | China Mobile Backbone
    #11  | AS4812   | 35         | REGRESSED                      | China Telecom Shanghai Province Network
    #12  | AS56048  | 33         | VULNERABLE                     | China Mobile Group Beijing Company
    #13  | AS53667  | 32         | ACTIVE LOCAL ROV               | FranTech Solutions
    #14  | AS6939   | 31         | ACTIVE (Atlas Verified)        | Hurricane Electric LLC
    #15  | AS44324  | 31         | ACTIVE LOCAL ROV               | MoeDove LLC
    #16  | AS17621  | 29         | VULNERABLE                     | China Unicom Shanghai network
    #17  | AS34927  | 26         | PARTIAL: VULNERABLE (Mixed)    | iFog GmbH
    #18  | AS24400  | 24         | VULNERABLE                     | Shanghai Mobile Communications Co.,Ltd.
    #19  | AS4809   | 21         | PARTIAL: VULNERABLE (Mixed)    | China Telecom Next Generation Carrier Ne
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
    AS7497   | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | Computer Network Information Center of C
    AS137995 | PASSIVE (Clean Pipe)           | PARTIAL: VULNERABLE (Mixed)    | 1/3            | Shuangyu Communications Technology Co., 
    AS146762 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/4            | NATIONAL(SHANGHAI) NEW-TYPE INTERNET EXC
    AS206843 | PROVIDER UNKNOWN (In BGP)      | STUB: PASSIVE (Clean Pipe)     | 0/1            | Jikai Ren
    AS146834 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | SiChuan XunYou Network Technologe Limit,
    AS142111 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Zhejiang Aiyun Network Technology Co Ltd
    AS219210 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | ZiMo Wang
    AS18257  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | ChangZhou Bitcomm Software Technology Co
    AS55967  | STUB: UNRELIABLE               | STUB: PASSIVE (Clean Pipe)     | 0/3            | Beijing Baidu Netcom Science and Technol
    AS137753 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Beijing Jingdong Shangke Information Tec
    AS44421  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Yifu Yu
