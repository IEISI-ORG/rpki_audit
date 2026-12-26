    [*] Loading Global Audit for BR...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: BR (Brazil)
    ====================================================================================================
    Total Networks:      10,030
    Total Cone Gravity:  22,831
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   324 ( 3.2%) -> Protects 14.3% of Traffic
    VULNERABLE NETWORKS:      8404 (83.8%) -> Exposes  73.8% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        7,687 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict   263 ( 3.4%)   IPv6 verdict   392 ( 5.1%)
      VULNERABLE main verdict  7321 (95.2%)   IPv6 verdict  7201 (93.7%)

    ====================================================================================================
     THE BR CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS16735  | VOLATILE                       | VOLATILE                       | 2262     | 41%    | Algar Telecom
    AS14840  | REGRESSED                      | REGRESSED                      | 2063     | 1%     | BR.DIGITAL 
    AS53062  | REGRESSED                      | REGRESSED                      | 1780     | 0%     | EVO DIGITAL
    AS4230   | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 956      | 14%    | Claro (Embratel)
    AS61832  | REGRESSED                      | REGRESSED                      | 662      | 0%     | Giga+ Empresas
    AS61568  | REGRESSED                      | REGRESSED                      | 542      | 1%     | ALOO TELECOM - FSF TECNOLOGIA SA
    AS271253 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 524      | 89%    | LINK BRASIL TELECOMUNICACOES LTDA
    AS28283  | REGRESSED                      | REGRESSED                      | 495      | 0%     | Adyl Telecom
    AS267613 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 487      | 0%     | ELETRONET S.A.
    AS10429  | REGRESSED                      | REGRESSED                      | 445      | 0%     | Vivo (Telefônica Brasil)
    AS28368  | Unverified (Transit/Peer?)     | VOLATILE                       | 274      | -      | Wirelink (Sobralnet)
    AS52965  | REGRESSED                      | REGRESSED                      | 272      | 0%     | 1Telecom
    AS264409 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 248      | -      | Huge Networks
    AS53181  | REGRESSED                      | REGRESSED                      | 247      | 0%     | Avanca Telecom e Servicos LTDA
    AS263009 | REGRESSED                      | REGRESSED                      | 245      | 0%     | FORTE TELECOM LTDA.
    AS23106  | REGRESSED                      | REGRESSED                      | 244      | 0%     | American Tower Brasil
    AS11432  | REGRESSED                      | REGRESSED                      | 242      | 0%     | Telium Telecomunicações Ltda
    AS22381  | REGRESSED                      | REGRESSED                      | 221      | 1%     | SAMM (Megatelecom)
    AS263903 | REGRESSED                      | REGRESSED                      | 217      | 0%     | INFORBARRA TELECOM
    AS269194 | REGRESSED                      | REGRESSED                      | 206      | 0%     | ST1 INTERNET

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to BR?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS3356   | 534        | CORE: ACTIVE PROTECTOR         | Lumen (Level 3)
    #2   | AS16735  | 530        | VOLATILE                       | Algar Telecom
    #3   | AS14840  | 480        | REGRESSED                      | BR.DIGITAL 
    #4   | AS52468  | 450        | PARTIAL: VULNERABLE (Mixed)    | UFINET PANAMA S.A.
    #5   | AS53062  | 393        | REGRESSED                      | EVO DIGITAL
    #6   | AS4230   | 341        | VULNERABLE (Atlas Verified)    | Claro (Embratel)
    #7   | AS10429  | 269        | REGRESSED                      | Vivo (Telefônica Brasil)
    #8   | AS61832  | 257        | REGRESSED                      | Giga+ Empresas
    #9   | AS28283  | 215        | REGRESSED                      | Adyl Telecom
    #10  | AS271253 | 199        | PARTIAL: VULNERABLE (Mixed)    | LINK BRASIL TELECOMUNICACOES LTDA
    #11  | AS11432  | 194        | REGRESSED                      | Telium Telecomunicações Ltda
    #12  | AS61568  | 187        | REGRESSED                      | ALOO TELECOM - FSF TECNOLOGIA SA
    #13  | AS13786  | 172        | ACTIVE LOCAL ROV               | Seaborn (Seabras USA, LLC)
    #14  | AS53013  | 172        | VOLATILE                       | Ufinet Brasil (WixNet do Brasil)
    #15  | AS267613 | 160        | PARTIAL: VULNERABLE (Mixed)    | ELETRONET S.A.
    #16  | AS23106  | 156        | REGRESSED                      | American Tower Brasil
    #17  | AS22381  | 150        | REGRESSED                      | SAMM (Megatelecom)
    #18  | AS52965  | 147        | REGRESSED                      | 1Telecom
    #19  | AS53181  | 144        | REGRESSED                      | Avanca Telecom e Servicos LTDA
    #20  | AS269096 | 134        | REGRESSED                      | NORTH TECNOLOGIA

    ====================================================================================================
     IPv6 DIFFERENCES (BR networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS267613 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | ELETRONET S.A.
    AS28368  | Unverified (Transit/Peer?)     | VOLATILE                       | 0/1            | Wirelink (Sobralnet)
    AS270735 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/5            | COMPUTIZE NETWORK TELECOMUNICACOES LTDA
    AS53158  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Net Turbo Telecom
    AS265436 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | SkyNet Telecomunicações
    AS16685  | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | TIVIT TERCEIRIZAÇÃO DE PROCESSOS, SERV. 
    AS52559  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | NOVATEC TELECOM LTDA
    AS53038  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | IDC19 - WDI SOLUCOES EM TEC INFORMACAO L
    AS266602 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | ODATA S.A.
    AS273490 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | FIBRION INTERNET LTDA
    AS266103 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | AGILITY TELECOM
    AS263584 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 7/8            | WanHouse Solucoes em Tecnologia LTDA - E
    AS219536 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | TEVIO DATACENTER NO BRASIL LTDA
    AS262609 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | CL9 Tecnologias Ltda.
    AS61624  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | ISPSHIELD (InfNOC Tecnologia)
    AS262708 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Bit Fibra
    AS262706 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | Ultranet Telecomunicações Ltda
    AS263471 | PASSIVE (Clean Pipe)           | PARTIAL: VULNERABLE (Mixed)    | 1/2            | Intervel Informatica Ltda
    AS274508 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | Dicanet Telecom
    AS262967 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | OPTIDATA LTDA
    AS52877  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | TUPIX INTERNET EXCHANGE
    AS269039 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | CONNECTIONS TELECOM LTDA
    AS268047 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | Masterinfo Internet
    AS52758  | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/3            | Global Network Telecomunicações do Brasi
    AS268633 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | 73s Telecom
    AS267460 | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/1            | ALLNET TELECOMUNICAÇÕES EIRELE ME
    AS269518 | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/1            | INFIBRA TELECOM SERVICOS DE COMUNICACAO 
    AS53162  | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | Go! Telecom
    AS267038 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | YES TELECOM TELECOMUNICAÇÕES LTDA
    AS272184 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | Hslink Solucoes e Tecnologia

Network names and tags: [bgp.tools](https://bgp.tools).
