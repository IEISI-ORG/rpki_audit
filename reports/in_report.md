    [*] Loading Global Audit for IN...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: IN (India)
    ====================================================================================================
    Total Networks:      6,260
    Total Cone Gravity:  14,802
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):    79 ( 1.3%) -> Protects 0.1% of Traffic
    VULNERABLE NETWORKS:      2870 (45.8%) -> Exposes  92.8% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        1,131 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict    36 ( 3.2%)   IPv6 verdict    47 ( 4.2%)
      VULNERABLE main verdict  1091 (96.5%)   IPv6 verdict  1075 (95.0%)

    ====================================================================================================
     THE IN CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS9498   | REGRESSED                      | REGRESSED                      | 7608     | 2%     | Bharti Airtel Ltd.
    AS4755   | REGRESSED                      | REGRESSED                      | 2693     | 8%     | TATA Communications (formerly VSNL)
    AS18229  | REGRESSED                      | REGRESSED                      | 554      | 2%     | CtrlS
    AS9583   | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 538      | 27%    | Sify Limited
    AS55836  | Unverified (Transit/Peer?)     | VOLATILE                       | 428      | 86%    | Reliance Jio Infocomm Limited
    AS55410  | REGRESSED                      | REGRESSED                      | 367      | 4%     | Vodafone Idea Ltd
    AS45820  | REGRESSED                      | REGRESSED                      | 332      | 1%     | Tata Teleservices ISP
    AS9730   | VULNERABLE                     | VULNERABLE                     | 230      | -      | Bharti Telesonic Ltd
    AS17665  | REGRESSED                      | REGRESSED                      | 168      | 0%     | ONEOTT INTERTAINMENT LIMITED
    AS17762  | REGRESSED                      | REGRESSED                      | 141      | 0%     | Tata Teleservices Maharashtra Ltd
    AS45117  | REGRESSED                      | REGRESSED                      | 125      | 0%     | Ishan Netsol Pvt Ltd
    AS55824  | Unverified (Transit/Peer?)     | Unverified (Transit/Peer?)     | 84       | 55%    | NKN Core Network
    AS9829   | REGRESSED                      | REGRESSED                      | 79       | 8%     | BSNL (Bharat Sanchar Nigam Ltd)
    AS133296 | VULNERABLE                     | VULNERABLE                     | 71       | -      | Web Werks India Pvt. Ltd.
    AS132770 | REGRESSED                      | REGRESSED                      | 67       | 0%     | Gazon Communications India Limited
    AS135718 | REGRESSED                      | REGRESSED                      | 63       | 0%     | DISHAWAVES INFONET PVT. LTD
    AS151690 | REGRESSED                      | REGRESSED                      | 60       | 0%     | FAB FIVE NETWORK PRIVATE LIMITED
    AS17439  | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 59       | -      | NTT Communications India Pvt. Ltd.
    AS137085 | REGRESSED                      | REGRESSED                      | 55       | 0%     | ANONET COMMUNICATIONS PVT LTD
    AS136334 | REGRESSED                      | REGRESSED                      | 46       | 0%     | Vortex Netsol Private Limited

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to IN?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS9498   | 680        | REGRESSED                      | Bharti Airtel Ltd.
    #2   | AS4755   | 560        | REGRESSED                      | TATA Communications (formerly VSNL)
    #3   | AS45820  | 185        | REGRESSED                      | Tata Teleservices ISP
    #4   | AS9730   | 170        | VULNERABLE                     | Bharti Telesonic Ltd
    #5   | AS9583   | 166        | PARTIAL: VULNERABLE (Mixed)    | Sify Limited
    #6   | AS55410  | 155        | REGRESSED                      | Vodafone Idea Ltd
    #7   | AS55836  | 142        | Unverified (Transit/Peer?)     | Reliance Jio Infocomm Limited
    #8   | AS18229  | 139        | REGRESSED                      | CtrlS
    #9   | AS45117  | 79         | REGRESSED                      | Ishan Netsol Pvt Ltd
    #10  | AS55824  | 78         | Unverified (Transit/Peer?)     | NKN Core Network
    #11  | AS17762  | 76         | REGRESSED                      | Tata Teleservices Maharashtra Ltd
    #12  | AS9829   | 71         | REGRESSED                      | BSNL (Bharat Sanchar Nigam Ltd)
    #13  | AS133296 | 48         | VULNERABLE                     | Web Werks India Pvt. Ltd.
    #14  | AS132770 | 48         | REGRESSED                      | Gazon Communications India Limited
    #15  | AS17665  | 47         | REGRESSED                      | ONEOTT INTERTAINMENT LIMITED
    #16  | AS17439  | 47         | VULNERABLE (Atlas Verified)    | NTT Communications India Pvt. Ltd.
    #17  | AS136334 | 40         | REGRESSED                      | Vortex Netsol Private Limited
    #18  | AS140641 | 38         | REGRESSED                      | YOTTA NETWORK SERVICES PRIVATE LIMITED
    #19  | AS132215 | 38         | REGRESSED                      | Powergrid Teleservices Limited
    #20  | AS135718 | 37         | REGRESSED                      | DISHAWAVES INFONET PVT. LTD

    ====================================================================================================
     IPv6 DIFFERENCES (IN networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS55836  | Unverified (Transit/Peer?)     | VOLATILE                       | 1/1            | Reliance Jio Infocomm Limited
    AS132774 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 3/4            | Niss Internet services private limited
    AS55470  | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | Cyfuture India Pvt. Ltd.
    AS9885   | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | NKN INTERNET GATEWAY NETWORK
    AS59179  | UNRELIABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | MINS Technologies Private Limited
    AS7633   | UNRELIABLE                     | PARTIAL: VULNERABLE (Mixed)    | 4/5            | Software Technology Parks of India - Ban
    AS9430   | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 3/4            | Software Technology Parks of India,Block
    AS132717 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 3/4            | NXTGEN CLOUD TECHNOLOGIES PRIVATE LIMITE
    AS139565 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Kord Broadband Services Pvt Ltd
    AS140124 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Leeway Softtech Pvt Ltd
    AS152488 | STUB: UNRELIABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | BLUELINE BROADBAND PRIVATE LIMITED
    AS136352 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Autonetic Software Technologies Pvt Ltd
    AS137165 | PROVIDER UNKNOWN (In BGP)      | STUB: PASSIVE (Clean Pipe)     | 0/1            | Net9online Hathway Pvt. Ltd
    AS138788 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Acushnet Communication Private Limited
    AS137615 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Directorate General Of Systems And Data 
    AS133260 | STUB: UNRELIABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Gujarat Informatics Limited
    AS45148  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Digivive Services Pvt. Ltd.
    AS38529  | STUB: UNRELIABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Reliance Industries Limited WAN Backbone

Network names and tags: [bgp.tools](https://bgp.tools).
