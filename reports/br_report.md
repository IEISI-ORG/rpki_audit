    [*] Loading Global Audit for BR...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: BR (Brazil)
    ====================================================================================================
    Total Networks:      9,213
    Total Cone Gravity:  22,514
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   388 ( 4.2%) -> Protects 16.7% of Traffic
    VULNERABLE NETWORKS:      8319 (90.3%) -> Exposes  74.0% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        7,664 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict   314 ( 4.1%)   IPv6 verdict   451 ( 5.9%)
      VULNERABLE main verdict  7239 (94.5%)   IPv6 verdict  7117 (92.9%)

    ====================================================================================================
     THE BR CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS16735  | VOLATILE                       | VOLATILE                       | 2224     | 91%    | Algar Telecom
    AS14840  | REGRESSED                      | REGRESSED                      | 1938     | 1%     | BR.DIGITAL 
    AS53062  | REGRESSED                      | REGRESSED                      | 1741     | 1%     | ACESSOLINE TELECOMUNICACOES LTDA
    AS4230   | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 912      | 19%    | Claro (Embratel)
    AS61832  | REGRESSED                      | REGRESSED                      | 749      | 0%     | Giga+ Empresas
    AS267613 | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 532      | -      | ELETRONET S.A.
    AS271253 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 527      | 93%    | LINK BRASIL TELECOMUNICACOES LTDA
    AS61568  | REGRESSED                      | REGRESSED                      | 498      | 1%     | ALOO TELECOM - FSF TECNOLOGIA SA
    AS28283  | REGRESSED                      | REGRESSED                      | 467      | 0%     | Adyl Telecom
    AS10429  | REGRESSED                      | REGRESSED                      | 467      | 0%     | Vivo (Telefônica Brasil)
    AS52965  | REGRESSED                      | REGRESSED                      | 263      | 7%     | 1Telecom
    AS264409 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 256      | -      | Huge Networks
    AS22381  | REGRESSED                      | REGRESSED                      | 251      | 2%     | SAMM (Megatelecom)
    AS263009 | REGRESSED                      | REGRESSED                      | 246      | 0%     | FORTE TELECOM LTDA.
    AS11432  | REGRESSED                      | REGRESSED                      | 245      | 0%     | Telium Telecomunicações Ltda
    AS53181  | REGRESSED                      | REGRESSED                      | 244      | 0%     | Avanca Telecom e Servicos LTDA
    AS23106  | REGRESSED                      | REGRESSED                      | 235      | 0%     | American Tower Brasil
    AS28368  | Unverified (Transit/Peer?)     | VOLATILE                       | 235      | -      | Wirelink (Sobralnet)
    AS28146  | REGRESSED                      | REGRESSED                      | 220      | 0%     | MHNET TELECOM
    AS52573  | REGRESSED                      | REGRESSED                      | 199      | 0%     | Une Telecom Ltda

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to BR?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS3356   | 534        | CORE: ACTIVE PROTECTOR         | Lumen (Level 3)
    #2   | AS16735  | 530        | VOLATILE                       | Algar Telecom
    #3   | AS14840  | 480        | REGRESSED                      | BR.DIGITAL 
    #4   | AS52468  | 450        | PASSIVE (Clean Pipe)           | UFINET PANAMA S.A.
    #5   | AS53062  | 393        | REGRESSED                      | ACESSOLINE TELECOMUNICACOES LTDA
    #6   | AS4230   | 341        | VULNERABLE (Atlas Verified)    | Claro (Embratel)
    #7   | AS10429  | 269        | REGRESSED                      | Vivo (Telefônica Brasil)
    #8   | AS61832  | 257        | REGRESSED                      | Giga+ Empresas
    #9   | AS28283  | 215        | REGRESSED                      | Adyl Telecom
    #10  | AS271253 | 199        | PARTIAL: VULNERABLE (Mixed)    | LINK BRASIL TELECOMUNICACOES LTDA
    #11  | AS11432  | 194        | REGRESSED                      | Telium Telecomunicações Ltda
    #12  | AS61568  | 187        | REGRESSED                      | ALOO TELECOM - FSF TECNOLOGIA SA
    #13  | AS13786  | 173        | ACTIVE LOCAL ROV               | Seaborn (Seabras USA, LLC)
    #14  | AS53013  | 172        | VOLATILE                       | Ufinet Brasil (WixNet do Brasil)
    #15  | AS267613 | 160        | ACTIVE LOCAL ROV               | ELETRONET S.A.
    #16  | AS23106  | 157        | REGRESSED                      | American Tower Brasil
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
    AS28368  | Unverified (Transit/Peer?)     | VOLATILE                       | 0/1            | Wirelink (Sobralnet)
    AS270735 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/4            | COMPUTIZE NETWORK TELECOMUNICACOES LTDA
    AS262355 | PASSIVE (Clean Pipe)           | PARTIAL: VULNERABLE (Mixed)    | 1/5            | VSX Networks
    AS28189  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/4            | NOVVACORE
    AS53158  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Net Turbo Telecom
    AS61599  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/5            | EAI TELECOMUNICACOES LTDA
    AS28663  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/5            | FLYS INTERATIVA LTDA
    AS273421 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | MAZA Global Carrier
    AS28352  | PARTIAL: VULNERABLE (Mixed)    | UNRELIABLE                     | 1/1            | NETSPEED LTDA
    AS16685  | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | TIVIT TERCEIRIZAÇÃO DE PROCESSOS, SERV. 
    AS28271  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | DataCorpore Serviços e Representações
    AS263457 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | Alpinet Informática Ltda
    AS272713 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | CDN Star Ltda
    AS53038  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | IDC19 - WDI SOLUCOES EM TEC INFORMACAO L
    AS273490 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | FIBRION INTERNET LTDA
    AS219536 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | TEVIO DATACENTER NO BRASIL LTDA
    AS267321 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | NTISP TELECOM
    AS268518 | Unverified (Transit/Peer?)     | PASSIVE (Clean Pipe)           | 0/1            | Star Net
    AS267460 | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/1            | ALLNET TELECOMUNICAÇÕES EIRELE ME
    AS268633 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | 73s Telecom
    AS53162  | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | Go! Telecom
    AS262996 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | MEGAMINAS TELECOMUNICACOES LTDA
    AS262967 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | OPTIDATA LTDA
    AS269518 | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/1            | INFIBRA TELECOM SERVICOS DE COMUNICACAO 
    AS272786 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | X99 INTERNET
    AS269244 | PARTIAL: VULNERABLE (Mixed)    | UNRELIABLE                     | 1/1            | DEAN MURILO GONCALVES OLIVEIRA - ME
    AS272184 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | Hslink Solucoes e Tecnologia
    AS61624  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | ISPSHIELD (InfNOC Tecnologia)
    AS268047 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | Masterinfo Internet
    AS262609 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | CL9 Tecnologias Ltda.
