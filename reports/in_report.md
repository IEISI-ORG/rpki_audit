    [*] Loading Global Audit for IN...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: IN (India)
    ====================================================================================================
    Total Networks:      6,270
    Total Cone Gravity:  14,778
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   111 ( 1.8%) -> Protects 0.1% of Traffic
    VULNERABLE NETWORKS:      2854 (45.5%) -> Exposes  95.8% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        1,133 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict    40 ( 3.5%)   IPv6 verdict    53 ( 4.7%)
      VULNERABLE main verdict  1087 (95.9%)   IPv6 verdict  1068 (94.3%)

    ====================================================================================================
     THE IN CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS9498   | REGRESSED                      | REGRESSED                      | 7562     | 3%     | Bharti Airtel Ltd.
    AS4755   | REGRESSED                      | REGRESSED                      | 2683     | 5%     | TATA Communications (formerly VSNL)
    AS18229  | REGRESSED                      | REGRESSED                      | 567      | 0%     | CtrlS
    AS9583   | REGRESSED                      | REGRESSED                      | 537      | 3%     | Sify Limited
    AS55836  | Unverified (Transit/Peer?)     | VOLATILE                       | 425      | 96%    | Reliance Jio Infocomm Limited
    AS55410  | REGRESSED                      | REGRESSED                      | 367      | 4%     | Vodafone Idea Ltd
    AS45820  | REGRESSED                      | REGRESSED                      | 324      | 1%     | Tata Teleservices ISP
    AS9730   | VULNERABLE                     | VULNERABLE                     | 233      | -      | Bharti Telesonic Ltd
    AS17665  | REGRESSED                      | REGRESSED                      | 173      | 0%     | ONEOTT INTERTAINMENT LIMITED
    AS45117  | REGRESSED                      | REGRESSED                      | 146      | 0%     | Ishan Netsol Pvt Ltd
    AS17762  | REGRESSED                      | REGRESSED                      | 145      | 1%     | Tata Teleservices Maharashtra Ltd
    AS55824  | Unverified (Transit/Peer?)     | Unverified (Transit/Peer?)     | 85       | 39%    | NKN Core Network
    AS9829   | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 80       | 11%    | BSNL (Bharat Sanchar Nigam Ltd)
    AS133296 | VULNERABLE                     | VULNERABLE                     | 67       | -      | Web Werks India Pvt. Ltd.
    AS17439  | REGRESSED                      | REGRESSED                      | 66       | -      | NTT Communications India Pvt. Ltd.
    AS132770 | REGRESSED                      | REGRESSED                      | 66       | 0%     | Gazon Communications India Limited
    AS135718 | REGRESSED                      | REGRESSED                      | 64       | 0%     | DISHAWAVES INFONET PVT. LTD
    AS151690 | REGRESSED                      | REGRESSED                      | 60       | 0%     | FAB FIVE NETWORK PRIVATE LIMITED
    AS136334 | REGRESSED                      | REGRESSED                      | 48       | 0%     | Vortex Netsol Private Limited
    AS137085 | REGRESSED                      | REGRESSED                      | 45       | 0%     | ANONET COMMUNICATIONS PVT LTD

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to IN?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS9498   | 713        | REGRESSED                      | Bharti Airtel Ltd.
    #2   | AS4755   | 599        | REGRESSED                      | TATA Communications (formerly VSNL)
    #3   | AS45820  | 190        | REGRESSED                      | Tata Teleservices ISP
    #4   | AS9583   | 173        | REGRESSED                      | Sify Limited
    #5   | AS9730   | 171        | VULNERABLE                     | Bharti Telesonic Ltd
    #6   | AS55410  | 164        | REGRESSED                      | Vodafone Idea Ltd
    #7   | AS55836  | 152        | Unverified (Transit/Peer?)     | Reliance Jio Infocomm Limited
    #8   | AS18229  | 139        | REGRESSED                      | CtrlS
    #9   | AS45117  | 79         | REGRESSED                      | Ishan Netsol Pvt Ltd
    #10  | AS55824  | 78         | Unverified (Transit/Peer?)     | NKN Core Network
    #11  | AS17762  | 77         | REGRESSED                      | Tata Teleservices Maharashtra Ltd
    #12  | AS9829   | 71         | PARTIAL: VULNERABLE (Mixed)    | BSNL (Bharat Sanchar Nigam Ltd)
    #13  | AS133296 | 50         | VULNERABLE                     | Web Werks India Pvt. Ltd.
    #14  | AS17439  | 48         | REGRESSED                      | NTT Communications India Pvt. Ltd.
    #15  | AS132770 | 48         | REGRESSED                      | Gazon Communications India Limited
    #16  | AS17665  | 47         | REGRESSED                      | ONEOTT INTERTAINMENT LIMITED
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
    AS24186  | UNRELIABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | RailTel Corporation of India Ltd
    AS132774 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 3/4            | Niss Internet services private limited
    AS55470  | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | Cyfuture India Pvt. Ltd.
    AS9885   | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | NKN INTERNET GATEWAY NETWORK
    AS21788  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | HIPOINT TECHNOLOGY SERVICES, INC.
    AS59179  | UNRELIABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | MINS Technologies Private Limited
    AS7633   | UNRELIABLE                     | PARTIAL: VULNERABLE (Mixed)    | 4/5            | Software Technology Parks of India - Ban
    AS132717 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 3/4            | NXTGEN CLOUD TECHNOLOGIES PRIVATE LIMITE
    AS9430   | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 3/4            | Software Technology Parks of India,Block
    AS139565 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Kord Broadband Services Pvt Ltd
    AS140124 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Leeway Softtech Pvt Ltd
    AS142501 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | BHARAT-PUBLIC-DNS
    AS141288 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | National Institute Of Science Education 
    AS152488 | STUB: UNRELIABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | BLUELINE BROADBAND PRIVATE LIMITED
    AS58758  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Tata Institute of Fundamental Research
    AS136352 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Autonetic Software Technologies Pvt Ltd
    AS136667 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Space Applications Centre
    AS135769 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | U R Rao Satellite Centre
    AS138788 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Acushnet Communication Private Limited
    AS137615 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Directorate General Of Systems And Data 
    AS45148  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Digivision Entertainment Private Limited
