    [*] Loading Global Audit for DE...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: DE (Germany)
    ====================================================================================================
    Total Networks:      3,282
    Total Cone Gravity:  161,149
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   896 (27.3%) -> Protects 77.6% of Traffic
    VULNERABLE NETWORKS:      1633 (49.8%) -> Exposes  1.0% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        1,792 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict   621 (34.7%)   IPv6 verdict   698 (39.0%)
      VULNERABLE main verdict  1086 (60.6%)   IPv6 verdict  1020 (56.9%)

    ====================================================================================================
     THE DE CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS3320   | CORE: ACTIVE PROTECTOR         | CORE: ACTIVE PROTECTOR         | 71733    | 93%    | Deutsche Telekom AG
    AS33891  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 45116    | -      | Core-Backbone GmbH
    AS34549  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 33158    | -      | meerfarbig GmbH & Co. KG
    AS5405   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 5640     | -      | Inter.link GmbH
    AS50629  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 1623     | 91%    | LWLcom GmbH
    AS212895 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 624      | -      | Johannes Ernst
    AS13237  | REGRESSED                      | REGRESSED                      | 308      | 0%     | euNetworks GmbH
    AS49581  | REGRESSED                      | REGRESSED                      | 186      | 11%    | Ferdinand Zink trading as Tube-Hosting
    AS8881   | REGRESSED                      | REGRESSED                      | 183      | 0%     | 1&1 Versatel GmbH
    AS199854 | VULNERABLE                     | VULNERABLE                     | 178      | -      | Jens Thies
    AS24961  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 157      | 1%     | WIIT AG (fka. myLoc Managed IT AG)
    AS35708  | Unverified (Transit/Peer?)     | -                              | 104      | -      | 4b42 UG
    AS44066  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 95       | -      | firstcolo GmbH
    AS3209   | REGRESSED                      | REGRESSED                      | 95       | 0%     | Vodafone GmbH
    AS57821  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 81       | -      | Nonattached Network e.V.
    AS58212  | REGRESSED                      | REGRESSED                      | 80       | 1%     | dataforest GmbH
    AS30823  | REGRESSED                      | REGRESSED                      | 77       | 8%     | aurologic GmbH
    AS8767   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 68       | 92%    | M-net Telekommunikations GmbH
    AS9145   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 54       | 91%    | EWE TEL GmbH
    AS34309  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 47       | -      | Link11 GmbH

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to DE?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS3320   | 504        | CORE: ACTIVE PROTECTOR         | Deutsche Telekom AG
    #2   | AS1299   | 228        | CORE: ACTIVE PROTECTOR         | Arelion (fka. Telia Carrier)
    #3   | AS6939   | 223        | ACTIVE (Atlas Verified)        | Hurricane Electric LLC
    #4   | AS8220   | 216        | ACTIVE LOCAL ROV               | COLT
    #5   | AS3356   | 194        | CORE: ACTIVE PROTECTOR         | Lumen (Level 3)
    #6   | AS174    | 183        | INCONSISTENT                   | Cogent Communications, LLC
    #7   | AS8881   | 160        | REGRESSED                      | 1&1 Versatel GmbH
    #8   | AS33891  | 157        | ACTIVE LOCAL ROV               | Core-Backbone GmbH
    #9   | AS5405   | 111        | ACTIVE LOCAL ROV               | Inter.link GmbH
    #10  | AS13237  | 95         | REGRESSED                      | euNetworks GmbH
    #11  | AS3209   | 93         | REGRESSED                      | Vodafone GmbH
    #12  | AS34927  | 77         | PARTIAL: VULNERABLE (Mixed)    | iFog GmbH
    #13  | AS2914   | 74         | CORE: ACTIVE PROTECTOR         | NTT America, Inc.
    #14  | AS3257   | 72         | CORE: ACTIVE PROTECTOR         | GTT Communications Inc.
    #15  | AS8767   | 60         | ACTIVE LOCAL ROV               | M-net Telekommunikations GmbH
    #16  | AS20473  | 59         | ACTIVE (Atlas Verified)        | The Constant Company, LLC
    #17  | AS50629  | 55         | ACTIVE LOCAL ROV               | LWLcom GmbH
    #18  | AS9002   | 48         | ACTIVE LOCAL ROV               | RETN Limited
    #19  | AS24961  | 46         | PARTIAL: VULNERABLE (Mixed)    | WIIT AG (fka. myLoc Managed IT AG)
    #20  | AS34309  | 43         | PARTIAL: VULNERABLE (Mixed)    | Link11 GmbH

    ====================================================================================================
     IPv6 DIFFERENCES (DE networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS51396  | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 5/6            | Pfcloud UG (haftungsbeschrankt)
    AS216078 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | Liam Kremer
    AS203329 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | NTT Global Data Centers EMEA GmbH
    AS43623  | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | Hessischer Rundfunk
    AS12731  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | IPHH Internet Port Hamburg GmbH
    AS61157  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | PlusServer GmbH
    AS48200  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | Opteamax GmbH
    AS205112 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | PHILUNET GmbH
    AS16205  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | DSI GmbH Daten Service Informationssyste
    AS215685 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 3/4            | Maik Sussdorf
    AS209824 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | Georg Kroeber
    AS8319   | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | NETHINKS GmbH
    AS61218  | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | 4b42 UG
    AS15580  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Allianz Technology SE
    AS8763   | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | DENIC eG
    AS203724 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | Musarubra Germany GmbH
    AS8879   | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | DTS Systeme GmbH
    AS213527 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 4/5            | Lorenz Knak trading as IT-adjutor GmbH
    AS13058  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | serve-u - Buchholz und Sünderhauf GbR
    AS12817  | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | GeFoekoM e.V.
    AS48646  | Unverified (Transit/Peer?)     | PASSIVE (Clean Pipe)           | 0/1            | SDRmedia Verwaltungs GmbH
    AS39083  | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 3/4            | David Froehlich
    AS212341 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | Stephan Rakowski, trading as CSN-Solutio
    AS201222 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Frieder Mueller
    AS201545 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | AGRAVIS Ost GmbH & Co. KG
    AS199118 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Heinlein Support GmbH
    AS199163 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | DATAGROUP Operations GmbH
    AS200081 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/3            | Netversor GmbH
    AS199753 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | UD Media GmbH
    AS207160 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Factory Campus Verwaltungs-GmbH

Network names and tags: [bgp.tools](https://bgp.tools).
