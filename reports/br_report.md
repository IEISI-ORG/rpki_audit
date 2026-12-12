    [*] Loading Global Audit for BR...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: BR (Brazil)
    ====================================================================================================
    Total Networks:      9,233
    Total Cone Gravity:  207,502
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   262 ( 2.8%) -> Protects 89.8% of Traffic
    VULNERABLE NETWORKS:      8465 (91.7%) -> Exposes  8.1% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        7,698 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict   215 ( 2.8%)   IPv6 verdict   335 ( 4.4%)
      VULNERABLE main verdict  7367 (95.7%)   IPv6 verdict  7261 (94.3%)

    ====================================================================================================
     THE BR CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS24482  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 67936    | -      | SG.GS
    AS35280  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 52597    | -      | F5 Networks SARL
    AS37721  | VOLATILE                       | VOLATILE                       | 52463    | 99%    | Virtual Technologies & Solutions
    AS52468  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 4968     | 0%     | UFINET PANAMA S.A.
    AS16735  | VOLATILE                       | VOLATILE                       | 2259     | 83%    | Algar Telecom
    AS14840  | REGRESSED                      | REGRESSED                      | 2093     | 1%     | BR.DIGITAL 
    AS53062  | REGRESSED                      | REGRESSED                      | 1762     | 0%     | ACESSOLINE TELECOMUNICACOES LTDA
    AS7195   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 1634     | 95%    | EdgeUno
    AS14907  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 1543     | -      | Wikimedia Foundation Inc.
    AS1031   | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 1257     | -      | PEER 1031 LLC
    AS37468  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 910      | 99%    | Angola Cables
    AS4230   | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 898      | 19%    | Claro (Embratel)
    AS13786  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 882      | -      | Seaborn (Seabras USA, LLC)
    AS61832  | REGRESSED                      | REGRESSED                      | 696      | 0%     | Giga+ Empresas
    AS271253 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 547      | 78%    | LINK BRASIL TELECOMUNICACOES LTDA
    AS61568  | REGRESSED                      | REGRESSED                      | 535      | 0%     | ALOO TELECOM - FSF TECNOLOGIA SA
    AS267613 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 494      | 0%     | ELETRONET S.A.
    AS28283  | REGRESSED                      | REGRESSED                      | 485      | 10%    | Adyl Telecom
    AS10429  | REGRESSED                      | REGRESSED                      | 465      | 0%     | Vivo (Telefônica Brasil)
    AS28368  | Unverified (Transit/Peer?)     | VOLATILE                       | 261      | -      | Wirelink (Sobralnet)

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to BR?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS3356   | 555        | CORE: ACTIVE PROTECTOR         | Lumen (Level 3)
    #2   | AS16735  | 534        | VOLATILE                       | Algar Telecom
    #3   | AS14840  | 482        | REGRESSED                      | BR.DIGITAL 
    #4   | AS52468  | 454        | PASSIVE (Clean Pipe)           | UFINET PANAMA S.A.
    #5   | AS53062  | 396        | REGRESSED                      | ACESSOLINE TELECOMUNICACOES LTDA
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
    AS28368  | Unverified (Transit/Peer?)     | VOLATILE                       | 0/1            | Wirelink (Sobralnet)
    AS270735 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/4            | COMPUTIZE NETWORK TELECOMUNICACOES LTDA
    AS262355 | PASSIVE (Clean Pipe)           | PARTIAL: VULNERABLE (Mixed)    | 1/5            | VSX Networks
    AS53427  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/5            | TGLOBAL NETWORKS
    AS53158  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Net Turbo Telecom
    AS61599  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/5            | EAI TELECOMUNICACOES LTDA
    AS401322 | PARTIAL: VULNERABLE (Mixed)    | UNRELIABLE                     | 1/1            | NetO Corp
    AS28663  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/5            | FLYS INTERATIVA LTDA
    AS28352  | PARTIAL: VULNERABLE (Mixed)    | UNRELIABLE                     | 1/1            | NETSPEED LTDA
    AS16685  | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | TIVIT TERCEIRIZAÇÃO DE PROCESSOS, SERV. 
    AS266602 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | ODATA S.A.
    AS263080 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | GTi TELECOMUNICACOES S/A
    AS53038  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | IDC19 - WDI SOLUCOES EM TEC INFORMACAO L
    AS263457 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | Alpinet Informática Ltda
    AS264013 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | CONNECTA TELECOM INTERNET LTDA - EPP
    AS269039 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | CONNECTIONS TELECOM LTDA
    AS263471 | PASSIVE (Clean Pipe)           | PARTIAL: VULNERABLE (Mixed)    | 1/2            | Intervel Informatica Ltda
    AS268633 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | 73s Telecom
    AS262708 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Bit Fibra
    AS262609 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | CL9 Tecnologias Ltda.
    AS28296  | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/1            | Acessa Telecomunicações Ltda
    AS52877  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | TUPIX INTERNET EXCHANGE
    AS267321 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | NTISP TELECOM
    AS267460 | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/1            | ALLNET TELECOMUNICAÇÕES EIRELE ME
    AS269244 | PARTIAL: VULNERABLE (Mixed)    | UNRELIABLE                     | 2/2            | DEAN MURILO GONCALVES OLIVEIRA - ME
    AS269518 | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/1            | INFIBRA TELECOM SERVICOS DE COMUNICACAO 
    AS61624  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | ISPSHIELD (InfNOC Tecnologia)
    AS272786 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | X99 INTERNET
    AS272275 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | 5HM TELECOMUNICAÇÃO LTDA ME
