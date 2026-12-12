    [*] Loading Global Audit for IN...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: IN (India)
    ====================================================================================================
    Total Networks:      6,263
    Total Cone Gravity:  14,620
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   118 ( 1.9%) -> Protects 0.2% of Traffic
    VULNERABLE NETWORKS:      2853 (45.6%) -> Exposes  96.3% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        1,132 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict    44 ( 3.9%)   IPv6 verdict    56 ( 4.9%)
      VULNERABLE main verdict  1084 (95.8%)   IPv6 verdict  1064 (94.0%)

    ====================================================================================================
     THE IN CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS9498   | REGRESSED                      | REGRESSED                      | 7426     | 2%     | Bharti Airtel Ltd.
    AS4755   | REGRESSED                      | REGRESSED                      | 2642     | 6%     | TATA Communications (formerly VSNL)
    AS18229  | REGRESSED                      | REGRESSED                      | 556      | 0%     | CtrlS
    AS9583   | REGRESSED                      | REGRESSED                      | 548      | 2%     | Sify Limited
    AS55836  | Unverified (Transit/Peer?)     | VOLATILE                       | 432      | 96%    | Reliance Jio Infocomm Limited
    AS55410  | REGRESSED                      | REGRESSED                      | 366      | 5%     | Vodafone Idea Ltd
    AS45820  | REGRESSED                      | REGRESSED                      | 332      | 1%     | Tata Teleservices ISP
    AS9730   | VULNERABLE                     | VULNERABLE                     | 236      | -      | Bharti Telesonic Ltd
    AS17665  | REGRESSED                      | REGRESSED                      | 174      | 0%     | ONEOTT INTERTAINMENT LIMITED
    AS45117  | REGRESSED                      | REGRESSED                      | 132      | 0%     | Ishan Netsol Pvt Ltd
    AS17762  | REGRESSED                      | REGRESSED                      | 125      | 0%     | Tata Teleservices Maharashtra Ltd
    AS55824  | Unverified (Transit/Peer?)     | Unverified (Transit/Peer?)     | 84       | 52%    | NKN Core Network
    AS9829   | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 82       | 10%    | BSNL (Bharat Sanchar Nigam Ltd)
    AS17439  | REGRESSED                      | REGRESSED                      | 68       | -      | NTT Communications India Pvt. Ltd.
    AS135718 | REGRESSED                      | REGRESSED                      | 67       | 0%     | DISHAWAVES INFONET PVT. LTD
    AS133296 | VULNERABLE                     | VULNERABLE                     | 67       | -      | Web Werks India Pvt. Ltd.
    AS132770 | REGRESSED                      | REGRESSED                      | 65       | 0%     | Gazon Communications India Limited
    AS151690 | REGRESSED                      | REGRESSED                      | 59       | 1%     | FAB FIVE NETWORK PRIVATE LIMITED
    AS136334 | REGRESSED                      | REGRESSED                      | 49       | 0%     | Vortex Netsol Private Limited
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
    #12  | AS9829   | 71         | VULNERABLE (Atlas Verified)    | BSNL (Bharat Sanchar Nigam Ltd)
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
    AS45916  | UNRELIABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | Gujarat Telelink Pvt Ltd
    AS55470  | UNRELIABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | Cyfuture India Pvt. Ltd.
    AS9885   | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | NKN INTERNET GATEWAY NETWORK
    AS21788  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | HIPOINT TECHNOLOGY SERVICES, INC.
    AS59179  | UNRELIABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | MINS Technologies Private Limited
    AS7633   | UNRELIABLE                     | PARTIAL: VULNERABLE (Mixed)    | 4/5            | Software Technology Parks of India - Ban
    AS132717 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 3/4            | NXTGEN CLOUD TECHNOLOGIES PRIVATE LIMITE
    AS9430   | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 3/4            | Software Technology Parks of India,Block
    AS141549 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | KERALA FIBRE OPTIC NETWORK LIMITED
    AS140124 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Leeway Softtech Pvt Ltd
    AS142501 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | BHARAT-PUBLIC-DNS
    AS141288 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | National Institute Of Science Education 
    AS152488 | STUB: UNRELIABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | BLUELINE BROADBAND PRIVATE LIMITED
    AS10146  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Ford Motor Company
    AS58758  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Tata Institute of Fundamental Research
    AS136352 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Autonetic Software Technologies Pvt Ltd
    AS136667 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Space Applications Centre
    AS138788 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Acushnet Communication Private Limited
    AS137615 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Directorate General Of Systems And Data 
    AS45148  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Digivision Entertainment Private Limited
