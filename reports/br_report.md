    [*] Loading Global Audit for BR...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: BR (Brazil)
    ====================================================================================================
    Total Networks:      9,240
    Total Cone Gravity:  207,064
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   264 ( 2.9%) -> Protects 87.2% of Traffic
    VULNERABLE NETWORKS:      8484 (91.8%) -> Exposes  10.8% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        7,706 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict   214 ( 2.8%)   IPv6 verdict   338 ( 4.4%)
      VULNERABLE main verdict  7388 (95.9%)   IPv6 verdict  7274 (94.4%)

    ====================================================================================================
     THE BR CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS24482  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 67944    | -      | SG.GS
    AS37721  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 52219    | 92%    | Virtual Technologies & Solutions
    AS35280  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 51797    | -      | F5 Networks SARL
    AS52468  | REGRESSED                      | REGRESSED                      | 5682     | 0%     | UFINET PANAMA S.A.
    AS16735  | VOLATILE                       | VOLATILE                       | 2382     | 83%    | Algar Telecom
    AS7195   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 1949     | 100%   | EdgeUno
    AS53062  | REGRESSED                      | REGRESSED                      | 1776     | 0%     | EVO DIGITAL
    AS14840  | REGRESSED                      | REGRESSED                      | 1667     | 1%     | BR.DIGITAL 
    AS14907  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 1499     | -      | Wikimedia Foundation Inc.
    AS1031   | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 1021     | -      | PEER 1031 LLC
    AS4230   | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 990      | 19%    | Claro (Embratel)
    AS13786  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 889      | -      | Seaborn (Seabras USA, LLC)
    AS37468  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 840      | 99%    | Angola Cables
    AS61832  | REGRESSED                      | REGRESSED                      | 683      | 0%     | Giga+ Empresas
    AS271253 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 545      | 78%    | LINK BRASIL TELECOMUNICACOES LTDA
    AS61568  | REGRESSED                      | REGRESSED                      | 532      | 0%     | ALOO TELECOM - FSF TECNOLOGIA SA
    AS267613 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 487      | 0%     | ELETRONET S.A.
    AS28283  | REGRESSED                      | REGRESSED                      | 477      | 10%    | Adyl Telecom
    AS10429  | REGRESSED                      | REGRESSED                      | 466      | 0%     | Vivo (Telefônica Brasil)
    AS52965  | REGRESSED                      | REGRESSED                      | 264      | 0%     | 1Telecom

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to BR?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS3356   | 555        | CORE: ACTIVE PROTECTOR         | Lumen (Level 3)
    #2   | AS16735  | 534        | VOLATILE                       | Algar Telecom
    #3   | AS14840  | 482        | REGRESSED                      | BR.DIGITAL 
    #4   | AS52468  | 454        | REGRESSED                      | UFINET PANAMA S.A.
    #5   | AS53062  | 396        | REGRESSED                      | EVO DIGITAL
    #6   | AS4230   | 346        | VULNERABLE (Atlas Verified)    | Claro (Embratel)
    #7   | AS10429  | 272        | REGRESSED                      | Vivo (Telefônica Brasil)
    #8   | AS61832  | 258        | REGRESSED                      | Giga+ Empresas
    #9   | AS28283  | 216        | REGRESSED                      | Adyl Telecom
    #10  | AS271253 | 200        | PARTIAL: VULNERABLE (Mixed)    | LINK BRASIL TELECOMUNICACOES LTDA
    #11  | AS11432  | 194        | REGRESSED                      | Telium Telecomunicações Ltda
    #12  | AS61568  | 187        | REGRESSED                      | ALOO TELECOM - FSF TECNOLOGIA SA
    #13  | AS53013  | 174        | REGRESSED                      | Ufinet Brasil (WixNet do Brasil)
    #14  | AS13786  | 174        | ACTIVE LOCAL ROV               | Seaborn (Seabras USA, LLC)
    #15  | AS267613 | 160        | PARTIAL: VULNERABLE (Mixed)    | ELETRONET S.A.
    #16  | AS23106  | 156        | REGRESSED                      | American Tower Brasil
    #17  | AS22381  | 150        | REGRESSED                      | SAMM (Megatelecom)
    #18  | AS52965  | 147        | REGRESSED                      | 1Telecom
    #19  | AS53181  | 144        | REGRESSED                      | Avanca Telecom e Servicos LTDA
    #20  | AS269096 | 135        | REGRESSED                      | NORTH TECNOLOGIA

    ====================================================================================================
     IPv6 DIFFERENCES (BR networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS1031   | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | PEER 1031 LLC
    AS267613 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | ELETRONET S.A.
    AS28368  | Unverified (Transit/Peer?)     | VOLATILE                       | 0/1            | Wirelink (Sobralnet)
    AS270735 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/4            | COMPUTIZE NETWORK TELECOMUNICACOES LTDA
    AS28126  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/5            | BRISANET SERVICOS DE TELECOMUNICACOES S.
    AS262355 | PASSIVE (Clean Pipe)           | PARTIAL: VULNERABLE (Mixed)    | 1/5            | VSX Networks
    AS53158  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Net Turbo Telecom
    AS53427  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/5            | TGLOBAL NETWORKS
    AS28663  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/5            | FLYS INTERATIVA LTDA
    AS265436 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | SkyNet Telecomunicações
    AS16685  | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | TIVIT TERCEIRIZAÇÃO DE PROCESSOS, SERV. 
    AS272713 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | CDN Star Ltda
    AS266602 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | ODATA S.A.
    AS52559  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | NOVATEC TELECOM LTDA
    AS53038  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | IDC19 - WDI SOLUCOES EM TEC INFORMACAO L
    AS263457 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | Alpinet Informática Ltda
    AS263080 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | GTi TELECOMUNICACOES S/A
    AS263584 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 8/9            | WanHouse Solucoes em Tecnologia LTDA - E
    AS61624  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | ISPSHIELD (InfNOC Tecnologia)
    AS267460 | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/1            | ALLNET TELECOMUNICAÇÕES EIRELE ME
    AS52758  | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/3            | Global Network Telecomunicações do Brasi
    AS52877  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | TUPIX INTERNET EXCHANGE
    AS268487 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | PRISMA TELECOMUNICAÇÕES LTDA. EPP
    AS268047 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | Masterinfo Internet
    AS274508 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | Dicanet Telecom
    AS53162  | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | Go! Telecom
    AS264013 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | CONNECTA TELECOM INTERNET LTDA - EPP
    AS268633 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | 73s Telecom
    AS269039 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | CONNECTIONS TELECOM LTDA
    AS262708 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Bit Fibra
