    [*] Loading Global Audit for ZA...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: ZA (South Africa)
    ====================================================================================================
    Total Networks:      724
    Total Cone Gravity:  924
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   119 (16.4%) -> Protects 32.1% of Traffic
    VULNERABLE NETWORKS:       502 (69.3%) -> Exposes  39.8% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        303 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict    55 (18.2%)   IPv6 verdict    91 (30.0%)
      VULNERABLE main verdict   239 (78.9%)   IPv6 verdict   203 (67.0%)

    ====================================================================================================
     THE ZA CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS60171  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 217      | 98%    | AFR-IX TELECOM S.A.
    AS37271  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 188      | 3%     | Workonline Communications(Pty) Ltd
    AS3741   | REGRESSED                      | REGRESSED                      | 92       | 2%     | Dimension Data
    AS16637  | INCONSISTENT                   | INCONSISTENT                   | 87       | 0%     | MTN SA (Bayobab)
    AS37497  | VOLATILE                       | VOLATILE                       | 41       | -      | Network Platforms (PTY) LTD
    AS327782 | REGRESSED                      | REGRESSED                      | 35       | 0%     | Metrofibre Networx
    AS327693 | VULNERABLE                     | VULNERABLE                     | 29       | 81%    | Echotel Pty Ltd
    AS36874  | REGRESSED                      | REGRESSED                      | 19       | 0%     | Cybersmart
    AS37179  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 14       | 0%     | Africa Independent Network Exchange (Pty
    AS37239  | REGRESSED                      | REGRESSED                      | 14       | 0%     | ICTGlobe Management (Pty) Ltd
    AS37731  | VULNERABLE                     | VULNERABLE                     | 14       | -      | Web Squad Connect (Pty) Ltd
    AS328333 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 13       | 15%    | Fixed Mobile Telecommunications (Pty) LT
    AS37358  | REGRESSED                      | REGRESSED                      | 11       | 4%     | BitCo
    AS10798  | PARTIAL: VULNERABLE (Mixed)    | -                              | 11       | 0%     | The Standard Bank of South Africa (Propr
    AS37153  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 10       | 3%     | Xneelo (Pty) Ltd
    AS37680  | VOLATILE                       | VOLATILE                       | 9        | 91%    | Cool Ideas Service Provider (Pty) Ltd
    AS11845  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 8        | 96%    | Vox Telecom Ltd
    AS32437  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 8        | 0%     | Webdev CC T/A Cybertek
    AS37236  | REGRESSED                      | REGRESSED                      | 8        | 0%     | Reflex Solutions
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
    #5   | AS30844  | 48         | VULNERABLE (Atlas Verified)    | Liquid Intelligent Technologies 
    #6   | AS60171  | 44         | ACTIVE LOCAL ROV               | AFR-IX TELECOM S.A.
    #7   | AS5713   | 40         | VULNERABLE (Atlas Verified)    | Telkom SA Ltd.
    #8   | AS174    | 34         | CORE: ACTIVE PROTECTOR         | Cogent Communications, LLC
    #9   | AS327782 | 29         | REGRESSED                      | Metrofibre Networx
    #10  | AS37662  | 27         | PARTIAL: VULNERABLE (Mixed)    | West Indian Ocean Cable Company (WIOCC)
    #11  | AS327693 | 27         | VULNERABLE                     | Echotel Pty Ltd
    #12  | AS37497  | 26         | VOLATILE                       | Network Platforms (PTY) LTD
    #13  | AS328748 | 26         | PARTIAL: VULNERABLE (Mixed)    | Agile Solutions Provider (PTY) LTD
    #14  | AS37468  | 22         | ACTIVE LOCAL ROV               | Angola Cables
    #15  | AS36874  | 20         | REGRESSED                      | Cybersmart
    #16  | AS36994  | 18         | PARTIAL: VULNERABLE (Mixed)    | Vodacom
    #17  | AS37358  | 17         | REGRESSED                      | BitCo
    #18  | AS328333 | 17         | PARTIAL: VULNERABLE (Mixed)    | Fixed Mobile Telecommunications (Pty) LT
    #19  | AS37179  | 16         | PARTIAL: VULNERABLE (Mixed)    | Africa Independent Network Exchange (Pty
    #20  | AS37731  | 14         | VULNERABLE                     | Web Squad Connect (Pty) Ltd

    ====================================================================================================
     IPv6 DIFFERENCES (ZA networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS37271  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/4            | Workonline Communications(Pty) Ltd
    AS37153  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | Xneelo (Pty) Ltd
    AS328434 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | Netovate (PTY) LTD
    AS328270 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | WTTX Communications (PTY) LTD
    AS329759 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | FROSTBYTE NETWORKS
    AS329289 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Novasys IT (Pty) Ltd
    AS329350 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | MTD Networx
    AS328483 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Comput8 IT (Pty) Ltd
    AS328464 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | The Computer Shop Plett
    AS328350 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Network & Computing Consultants (Pty) Lt
    AS328397 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | LUCKY CONNECT TECHNOLOGIES (PTY) LTD
    AS328388 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Internet NS (Pty) Ltd
    AS328384 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | ComX Networks (PTY) LTD
    AS328170 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | DataKeepers (Pty) Ltd
    AS328209 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Velocity Trade Financial Services (Pty) 
    AS328125 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Forbtech
    AS328306 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Avanti Communications South Africa (Pty)
    AS328336 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Rosewill Trading 324
    AS328917 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Sonic Computers & Wi-Fi cc
    AS328948 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | NETELLIGENT CONSULTING cc
    AS329126 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | IIP1 Pty Ltd
    AS328916 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | MUBVUMELA CORPORATION PTY LTD
    AS328677 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | KorCom (Pty) Ltd
    AS327808 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | TESUCO TELECOMMUNICATIONS (PTY) LTD
    AS328024 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | JACQCO MANAGEMENT CC
    AS328041 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Hollywood Sportsbook Holdings (PTY) Ltd
    AS327923 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | South African Bankers Services Company L
    AS327966 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | FJ Wiese CC
    AS327960 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | PC Maniacs (Pty) Ltd
    AS21739  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | MAJUBA TECHNOLOGIES(PTY) Limited t/a T-S
