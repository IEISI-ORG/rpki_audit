    [*] Loading Global Audit for ZA...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: ZA (South Africa)
    ====================================================================================================
    Total Networks:      724
    Total Cone Gravity:  911
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   126 (17.4%) -> Protects 31.9% of Traffic
    VULNERABLE NETWORKS:       495 (68.4%) -> Exposes  40.2% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        302 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict    57 (18.9%)   IPv6 verdict    91 (30.1%)
      VULNERABLE main verdict   236 (78.1%)   IPv6 verdict   202 (66.9%)

    ====================================================================================================
     THE ZA CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS60171  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 213      | 98%    | AFR-IX TELECOM S.A.
    AS37271  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 185      | 1%     | Workonline Communications(Pty) Ltd
    AS3741   | REGRESSED                      | REGRESSED                      | 91       | 2%     | Dimension Data
    AS16637  | REGRESSED                      | REGRESSED                      | 84       | 0%     | MTN SA (Bayobab)
    AS37497  | VOLATILE                       | VOLATILE                       | 41       | -      | Network Platforms (PTY) LTD
    AS327782 | REGRESSED                      | REGRESSED                      | 35       | 0%     | Metrofibre Networx
    AS327693 | VULNERABLE                     | VULNERABLE                     | 28       | 84%    | Echotel Pty Ltd
    AS36874  | REGRESSED                      | REGRESSED                      | 19       | 0%     | Cybersmart
    AS37731  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 14       | -      | Web Squad Connect (Pty) Ltd
    AS37179  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 14       | -      | Africa Independent Network Exchange (Pty
    AS37239  | REGRESSED                      | REGRESSED                      | 14       | 1%     | ICTGlobe Management (Pty) Ltd
    AS328333 | REGRESSED                      | REGRESSED                      | 13       | 10%    | Fixed Mobile Telecommunications (Pty) LT
    AS10798  | PARTIAL: VULNERABLE (Mixed)    | -                              | 11       | 0%     | The Standard Bank of South Africa (Propr
    AS37358  | REGRESSED                      | REGRESSED                      | 11       | 3%     | BitCo
    AS37153  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 10       | 0%     | Xneelo (Pty) Ltd
    AS37680  | VOLATILE                       | VOLATILE                       | 8        | 92%    | Cool Ideas Service Provider (Pty) Ltd
    AS11845  | ACTIVE (Atlas Verified)        | ACTIVE (Atlas Verified)        | 8        | 97%    | Vox Telecom Ltd
    AS32437  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 8        | 0%     | Webdev CC T/A Cybertek
    AS37236  | REGRESSED                      | REGRESSED                      | 7        | 0%     | Reflex Solutions
    AS25818  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 7        | -      | CMC NETWORK (PTY) LTD

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to ZA?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS37100  | 122        | ACTIVE LOCAL ROV               | SEACOM Limited
    #2   | AS3741   | 98         | REGRESSED                      | Dimension Data
    #3   | AS37271  | 73         | PARTIAL: VULNERABLE (Mixed)    | Workonline Communications(Pty) Ltd
    #4   | AS6939   | 67         | ACTIVE (Atlas Verified)        | Hurricane Electric LLC
    #5   | AS30844  | 48         | PARTIAL: VULNERABLE (Mixed)    | Liquid Intelligent Technologies 
    #6   | AS60171  | 44         | ACTIVE LOCAL ROV               | AFR-IX TELECOM S.A.
    #7   | AS5713   | 40         | REGRESSED                      | Telkom SA Ltd.
    #8   | AS174    | 34         | CORE: ACTIVE PROTECTOR         | Cogent Communications, LLC
    #9   | AS327782 | 29         | REGRESSED                      | Metrofibre Networx
    #10  | AS37662  | 27         | PARTIAL: VULNERABLE (Mixed)    | West Indian Ocean Cable Company (WIOCC)
    #11  | AS327693 | 27         | VULNERABLE                     | Echotel Pty Ltd
    #12  | AS37497  | 26         | VOLATILE                       | Network Platforms (PTY) LTD
    #13  | AS328748 | 26         | PARTIAL: VULNERABLE (Mixed)    | Agile Solutions Provider (PTY) LTD
    #14  | AS37468  | 22         | ACTIVE LOCAL ROV               | Angola Cables
    #15  | AS36874  | 20         | REGRESSED                      | Cybersmart
    #16  | AS36994  | 18         | REGRESSED                      | Vodacom
    #17  | AS37358  | 17         | REGRESSED                      | BitCo
    #18  | AS328333 | 17         | REGRESSED                      | Fixed Mobile Telecommunications (Pty) LT
    #19  | AS37179  | 16         | PARTIAL: VULNERABLE (Mixed)    | Africa Independent Network Exchange (Pty
    #20  | AS37731  | 14         | PARTIAL: VULNERABLE (Mixed)    | Web Squad Connect (Pty) Ltd

    ====================================================================================================
     IPv6 DIFFERENCES (ZA networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS37731  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | Web Squad Connect (Pty) Ltd
    AS37153  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | Xneelo (Pty) Ltd
    AS328434 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | Netovate (PTY) LTD
    AS328270 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | WTTX Communications (PTY) LTD
    AS329289 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Novasys IT (Pty) Ltd
    AS329350 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | MTD Networx
    AS328388 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Internet NS (Pty) Ltd
    AS328384 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | ComX Networks (PTY) LTD
    AS328397 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | LUCKY CONNECT TECHNOLOGIES (PTY) LTD
    AS328336 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Rosewill Trading 324
    AS328350 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Network & Computing Consultants (Pty) Lt
    AS328464 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | The Computer Shop Plett
    AS328483 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Comput8 IT (Pty) Ltd
    AS328125 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Forbtech
    AS328170 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | DataKeepers (Pty) Ltd
    AS328167 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | TWK Communications
    AS328041 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Hollywood Sportsbook Holdings (PTY) Ltd
    AS328306 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Avanti Communications South Africa (Pty)
    AS328209 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Velocity Trade Financial Services (Pty) 
    AS328948 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | NETELLIGENT CONSULTING cc
    AS328917 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Sonic Computers & Wi-Fi cc
    AS328916 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | MUBVUMELA CORPORATION PTY LTD
    AS329126 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | IIP1 Pty Ltd
    AS328677 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | KorCom (Pty) Ltd
    AS327808 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | TESUCO TELECOMMUNICATIONS (PTY) LTD
    AS327966 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | FJ Wiese CC
    AS327960 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | PC Maniacs (Pty) Ltd
    AS328024 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | JACQCO MANAGEMENT CC
    AS327889 | STUB: PASSIVE (Clean Pipe)     | STUB: VULNERABLE               | 1/3            | Watchtower Bible and Tract Society of So
    AS327923 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | South African Bankers Services Company L
