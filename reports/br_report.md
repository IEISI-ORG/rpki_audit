    [*] Loading Global Audit for BR...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: BR (Brazil)
    ====================================================================================================
    Total Networks:      9,204
    Total Cone Gravity:  22,283
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   451 ( 4.9%) -> Protects 20.7% of Traffic
    VULNERABLE NETWORKS:      8119 (88.2%) -> Exposes  57.9% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        7,662 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict   380 ( 5.0%)   IPv6 verdict   533 ( 7.0%)
      VULNERABLE main verdict  7039 (91.9%)   IPv6 verdict  6910 (90.2%)

    ====================================================================================================
     THE BR CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS16735  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 2093     | 93%    | Algar Telecom
    AS14840  | REGRESSED                      | REGRESSED                      | 1993     | 1%     | BR.DIGITAL 
    AS53062  | REGRESSED                      | REGRESSED                      | 1751     | 0%     | ACESSOLINE TELECOMUNICACOES LTDA
    AS4230   | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 919      | 17%    | Claro (Embratel)
    AS61832  | REGRESSED                      | REGRESSED                      | 686      | 0%     | Giga+ Empresas
    AS61568  | REGRESSED                      | REGRESSED                      | 529      | 1%     | ALOO TELECOM - FSF TECNOLOGIA SA
    AS267613 | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 493      | -      | ELETRONET S.A.
    AS10429  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 464      | 0%     | Vivo (Telefônica Brasil)
    AS28283  | REGRESSED                      | REGRESSED                      | 464      | 0%     | Adyl Telecom
    AS271253 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 461      | 92%    | LINK BRASIL TELECOMUNICACOES LTDA
    AS264409 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 258      | -      | Huge Networks
    AS22381  | REGRESSED                      | REGRESSED                      | 255      | 0%     | SAMM (Megatelecom)
    AS52965  | REGRESSED                      | REGRESSED                      | 254      | 10%    | 1Telecom
    AS53181  | REGRESSED                      | REGRESSED                      | 253      | 0%     | Avanca Telecom e Servicos LTDA
    AS263009 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 249      | 0%     | FORTE TELECOM LTDA.
    AS11432  | REGRESSED                      | REGRESSED                      | 241      | 0%     | Telium Telecomunicações Ltda
    AS28368  | Unverified (Transit/Peer?)     | VOLATILE                       | 234      | -      | Wirelink (Sobralnet)
    AS23106  | REGRESSED                      | REGRESSED                      | 232      | 0%     | American Tower Brasil
    AS28146  | REGRESSED                      | REGRESSED                      | 217      | 0%     | MHNET TELECOM
    AS52573  | REGRESSED                      | REGRESSED                      | 193      | 0%     | Une Telecom Ltda

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to BR?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS3356   | 534        | CORE: ACTIVE PROTECTOR         | Lumen (Level 3)
    #2   | AS16735  | 530        | ACTIVE LOCAL ROV               | Algar Telecom
    #3   | AS14840  | 480        | REGRESSED                      | BR.DIGITAL 
    #4   | AS52468  | 450        | PASSIVE (Clean Pipe)           | UFINET PANAMA S.A.
    #5   | AS53062  | 393        | REGRESSED                      | ACESSOLINE TELECOMUNICACOES LTDA
    #6   | AS4230   | 341        | VULNERABLE (Atlas Verified)    | Claro (Embratel)
    #7   | AS10429  | 269        | PASSIVE (Clean Pipe)           | Vivo (Telefônica Brasil)
    #8   | AS61832  | 257        | REGRESSED                      | Giga+ Empresas
    #9   | AS28283  | 215        | REGRESSED                      | Adyl Telecom
    #10  | AS271253 | 199        | PARTIAL: VULNERABLE (Mixed)    | LINK BRASIL TELECOMUNICACOES LTDA
    #11  | AS11432  | 194        | REGRESSED                      | Telium Telecomunicações Ltda
    #12  | AS61568  | 187        | REGRESSED                      | ALOO TELECOM - FSF TECNOLOGIA SA
    #13  | AS13786  | 173        | ACTIVE LOCAL ROV               | Seaborn (Seabras USA, LLC)
    #14  | AS53013  | 172        | REGRESSED                      | Ufinet Brasil (WixNet do Brasil)
    #15  | AS267613 | 160        | ACTIVE LOCAL ROV               | ELETRONET S.A.
    #16  | AS23106  | 157        | REGRESSED                      | American Tower Brasil
    #17  | AS22381  | 150        | REGRESSED                      | SAMM (Megatelecom)
    #18  | AS52965  | 147        | REGRESSED                      | 1Telecom
    #19  | AS53181  | 144        | REGRESSED                      | Avanca Telecom e Servicos LTDA
    #20  | AS269096 | 135        | PARTIAL: VULNERABLE (Mixed)    | NORTH TECNOLOGIA

    ====================================================================================================
     IPv6 DIFFERENCES (BR networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS263009 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | FORTE TELECOM LTDA.
    AS28368  | Unverified (Transit/Peer?)     | VOLATILE                       | 0/1            | Wirelink (Sobralnet)
    AS266931 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | NOVELL INTERNET
    AS262355 | PASSIVE (Clean Pipe)           | PARTIAL: VULNERABLE (Mixed)    | 1/5            | VSX Networks
    AS262847 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | DBUG TELECOM LTDA
    AS53158  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Net Turbo Telecom
    AS28189  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | NOVVACORE
    AS265482 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | NET EXPRESS BRASIL LTDA - ME
    AS268235 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | VLA TELECOMUNICACOES LTDA
    AS61599  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/5            | EAI TELECOMUNICACOES LTDA
    AS266129 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 3/3            | LOCALLINK TELECOMUNICAÇÕES LTDA - ME
    AS273421 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | MAZA Telecom
    AS28663  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/5            | FLYS INTERATIVA LTDA
    AS268976 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/4            | Weclix Telecom S/A
    AS273443 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 16/16          | CONEXAO IPV4
    AS265436 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | SkyNet Telecomunicações
    AS264162 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Turbi Ultra Fibra
    AS262317 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | ROS Telecom
    AS267121 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | ATPlus Telecom
    AS264217 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | Sem Fone Telecomunicações Ltda
    AS28352  | PARTIAL: VULNERABLE (Mixed)    | UNRELIABLE                     | 1/1            | NETSPEED LTDA
    AS28271  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | DataCorpore Serviços e Representações
    AS266592 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | REAL LIFE INTERNET
    AS53038  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | IDC19 - WDI SOLUCOES EM TEC INFORMACAO L
    AS273461 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | Atjp Corp
    AS263080 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | GTi TELECOMUNICACOES S/A
    AS262865 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | Ired Internet Ltda
    AS263457 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | Alpinet Informática Ltda
    AS16685  | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | TIVIT TERCEIRIZAÇÃO DE PROCESSOS, SERV. 
    AS264528 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | KASATECH PROVEDOR DE INTERNET LTDA
