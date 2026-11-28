    [*] Loading Global Audit for IN...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: IN (India)
    ====================================================================================================
    Total Networks:      6,245
    Total Cone Gravity:  14,949
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   137 ( 2.2%) -> Protects 17.5% of Traffic
    VULNERABLE NETWORKS:      2815 (45.1%) -> Exposes  78.8% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        1,132 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict    49 ( 4.3%)   IPv6 verdict    67 ( 5.9%)
      VULNERABLE main verdict  1074 (94.9%)   IPv6 verdict  1050 (92.8%)

    ====================================================================================================
     THE IN CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS9498   | REGRESSED                      | REGRESSED                      | 7750     | 2%     | Bharti Airtel Ltd.
    AS4755   | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 2595     | 6%     | TATA Communications (formerly VSNL)
    AS9583   | REGRESSED                      | REGRESSED                      | 604      | 2%     | Sify Limited
    AS18229  | REGRESSED                      | REGRESSED                      | 552      | 0%     | CtrlS
    AS55836  | Unverified (Transit/Peer?)     | VOLATILE                       | 419      | 96%    | Reliance Jio Infocomm Limited
    AS45820  | REGRESSED                      | REGRESSED                      | 378      | 1%     | Tata Teleservices ISP
    AS55410  | REGRESSED                      | REGRESSED                      | 366      | 5%     | Vodafone Idea Ltd
    AS9730   | VULNERABLE                     | VULNERABLE                     | 235      | -      | Bharti Telesonic Ltd
    AS17665  | REGRESSED                      | REGRESSED                      | 159      | 0%     | ONEOTT INTERTAINMENT LIMITED
    AS17762  | REGRESSED                      | REGRESSED                      | 152      | 1%     | Tata Teleservices Maharashtra Ltd
    AS45117  | REGRESSED                      | REGRESSED                      | 130      | 1%     | Ishan Netsol Pvt Ltd
    AS55824  | Unverified (Transit/Peer?)     | Unverified (Transit/Peer?)     | 85       | 43%    | NKN Core Network
    AS9829   | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 82       | 5%     | BSNL (Bharat Sanchar Nigam Ltd)
    AS133296 | VULNERABLE                     | VULNERABLE                     | 67       | -      | Web Werks India Pvt. Ltd.
    AS17439  | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 65       | -      | NTT Communications India Pvt. Ltd.
    AS132770 | VULNERABLE                     | VULNERABLE                     | 65       | 0%     | Gazon Communications India Limited
    AS135718 | VULNERABLE                     | VULNERABLE                     | 54       | 0%     | DISHAWAVES INFONET PVT. LTD
    AS136334 | VULNERABLE                     | VULNERABLE                     | 48       | 0%     | Vortex Netsol Private Limited
    AS151690 | REGRESSED                      | REGRESSED                      | 45       | 4%     | FAB FIVE NETWORK PRIVATE LIMITED
    AS137085 | VULNERABLE                     | VULNERABLE                     | 45       | 0%     | ANONET COMMUNICATIONS PVT LTD

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to IN?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS9498   | 682        | REGRESSED                      | Bharti Airtel Ltd.
    #2   | AS4755   | 561        | PASSIVE (Clean Pipe)           | TATA Communications (formerly VSNL)
    #3   | AS45820  | 186        | REGRESSED                      | Tata Teleservices ISP
    #4   | AS9730   | 170        | VULNERABLE                     | Bharti Telesonic Ltd
    #5   | AS9583   | 167        | REGRESSED                      | Sify Limited
    #6   | AS55410  | 156        | REGRESSED                      | Vodafone Idea Ltd
    #7   | AS55836  | 143        | Unverified (Transit/Peer?)     | Reliance Jio Infocomm Limited
    #8   | AS18229  | 139        | REGRESSED                      | CtrlS
    #9   | AS45117  | 79         | REGRESSED                      | Ishan Netsol Pvt Ltd
    #10  | AS55824  | 78         | Unverified (Transit/Peer?)     | NKN Core Network
    #11  | AS17762  | 76         | REGRESSED                      | Tata Teleservices Maharashtra Ltd
    #12  | AS9829   | 71         | VULNERABLE (Atlas Verified)    | BSNL (Bharat Sanchar Nigam Ltd)
    #13  | AS133296 | 48         | VULNERABLE                     | Web Werks India Pvt. Ltd.
    #14  | AS17439  | 48         | VULNERABLE (Atlas Verified)    | NTT Communications India Pvt. Ltd.
    #15  | AS132770 | 48         | VULNERABLE                     | Gazon Communications India Limited
    #16  | AS17665  | 47         | REGRESSED                      | ONEOTT INTERTAINMENT LIMITED
    #17  | AS136334 | 40         | VULNERABLE                     | Vortex Netsol Private Limited
    #18  | AS140641 | 38         | VULNERABLE                     | YOTTA NETWORK SERVICES PRIVATE LIMITED
    #19  | AS132215 | 38         | VULNERABLE                     | Powergrid Teleservices Limited
    #20  | AS135718 | 37         | VULNERABLE                     | DISHAWAVES INFONET PVT. LTD

    ====================================================================================================
     IPv6 DIFFERENCES (IN networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS55836  | Unverified (Transit/Peer?)     | VOLATILE                       | 1/1            | Reliance Jio Infocomm Limited
    AS140641 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 3/4            | YOTTA NETWORK SERVICES PRIVATE LIMITED
    AS24186  | UNRELIABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | RailTel Corporation of India Ltd
    AS132774 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 3/4            | Niss Internet services private limited
    AS45916  | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | Gujarat Telelink Pvt Ltd
    AS55470  | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | Cyfuture India Pvt. Ltd.
    AS9885   | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | NKN INTERNET GATEWAY NETWORK
    AS136695 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | Zeroshell Networks Private Limited
    AS59179  | UNRELIABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | MINS Technologies Private Limited
    AS7633   | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 4/5            | Software Technology Parks of India - Ban
    AS137645 | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/1            | Macro Signal Pvt Ltd
    AS9430   | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 3/4            | Software Technology Parks of India,Block
    AS132717 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 3/4            | NXTGEN CLOUD TECHNOLOGIES PRIVATE LIMITE
    AS134012 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | Laxmi Internet Services Pvt Ltd
    AS135772 | Unverified (Transit/Peer?)     | VULNERABLE                     | 1/1            | POWERNET
    AS199347 | STUB: PASSIVE (Clean Pipe)     | STUB: VULNERABLE               | 1/2            | Ishan Jain
    AS146890 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | SHARVA TELENET PRIVATE LIMITED
    AS140124 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Leeway Softtech Pvt Ltd
    AS139331 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | DEVELENTCORP PRIVATE LIMITED
    AS142501 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | BHARAT-PUBLIC-DNS
    AS141275 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Maxnet Digital Pvt Ltd
    AS141288 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | National Institute Of Science Education 
    AS141834 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Neolog Online Services Private Limited
    AS152488 | STUB: UNRELIABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | BLUELINE BROADBAND PRIVATE LIMITED
    AS147226 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | FUTURE CONNECT BROADBANDPRIVATE LIMITED
    AS149616 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Saileelas Internet Service Private Limit
    AS58758  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Tata Institute of Fundamental Research
    AS136667 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Space Applications Centre
    AS135257 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | DL GTPL Broadband Private Limited
    AS138788 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Acushnet Communication Private Limited
