    [*] Loading Global Audit for CO...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: CO (Colombia)
    ====================================================================================================
    Total Networks:      530
    Total Cone Gravity:  1,222
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):    28 ( 5.3%) -> Protects 74.0% of Traffic
    VULNERABLE NETWORKS:       399 (75.3%) -> Exposes  18.6% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        332 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict    20 ( 6.0%)   IPv6 verdict    26 ( 7.8%)
      VULNERABLE main verdict   308 (92.8%)   IPv6 verdict   302 (91.0%)

    ====================================================================================================
     THE CO CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS23520  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 707      | 0%     | Columbus Networks USA, Inc.
    AS18678  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 190      | 6%     | INTERNEXA S.A. E.S.P
    AS262191 | VULNERABLE                     | VULNERABLE                     | 61       | 2%     | LIBERTY NETWORKS DE COLOMBIA S.A.S
    AS27951  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 55       | 37%    | Media Commerce Partners S.A
    AS3816   | REGRESSED                      | REGRESSED                      | 45       | 4%     | COLOMBIA TELECOMUNICACIONES S.A. ESP BIC
    AS262186 | REGRESSED                      | REGRESSED                      | 29       | 0%     | TV AZTECA SUCURSAL COLOMBIA
    AS14080  | REGRESSED                      | REGRESSED                      | 26       | 35%    | Telmex Colombia S.A.
    AS13489  | REGRESSED                      | REGRESSED                      | 25       | 0%     | EPM Telecomunicaciones S.A. E.S.P.
    AS273103 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 19       | 96%    | TV&MÁS S.A.S
    AS18747  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 16       | 7%     | IFX Corporation
    AS19429  | INCONSISTENT                   | INCONSISTENT                   | 13       | 18%    | ETB - Colombia
    AS267708 | REGRESSED                      | REGRESSED                      | 8        | 0%     | SP SISTEMAS PALACIOS LTDA
    AS270075 | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 7        | 0%     | SUPER REDES S.A.S
    AS272156 | REGRESSED                      | REGRESSED                      | 4        | 1%     | WEB MASTER COLOMBIA SAS
    AS267823 | REGRESSED                      | REGRESSED                      | 4        | 0%     | ATENEA TELECOMUNICACIONES S.A.S
    AS265688 | INCONSISTENT                   | INCONSISTENT                   | 4        | 20%    | SINERGY SOLUCIONES INTEGRALES
    AS273020 | REGRESSED                      | REGRESSED                      | 2        | 1%     | IN QUALITY TELECOMUNICATIONS S.A.S. ZOMA
    AS271957 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 1        | 0%     | SOMOS NETWORKS COLOMBIA S.A.S. BIC
    AS26619  | REGRESSED                      | REGRESSED                      | 1        | 1%     | GTD COLOMBIA S.A.S
    AS267788 | REGRESSED                      | REGRESSED                      | 1        | 0%     | IP TECHNOLOGIES S.A.S.

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to CO?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS18678  | 72         | PASSIVE (Clean Pipe)           | INTERNEXA S.A. E.S.P
    #2   | AS52468  | 61         | PASSIVE (Clean Pipe)           | UFINET PANAMA S.A.
    #3   | AS27951  | 48         | PARTIAL: VULNERABLE (Mixed)    | Media Commerce Partners S.A
    #4   | AS262191 | 48         | VULNERABLE                     | LIBERTY NETWORKS DE COLOMBIA S.A.S
    #5   | AS3816   | 35         | REGRESSED                      | COLOMBIA TELECOMUNICACIONES S.A. ESP BIC
    #6   | AS3549   | 34         | ACTIVE LOCAL ROV               | Lumen (fka. Global Crossing)
    #7   | AS262186 | 32         | REGRESSED                      | TV AZTECA SUCURSAL COLOMBIA
    #8   | AS262589 | 31         | PARTIAL: VULNERABLE (Mixed)    | SAMM (Internexa)
    #9   | AS3356   | 30         | CORE: ACTIVE PROTECTOR         | Lumen (Level 3)
    #10  | AS7195   | 25         | ACTIVE LOCAL ROV               | EdgeUno
    #11  | AS13489  | 25         | REGRESSED                      | EPM Telecomunicaciones S.A. E.S.P.
    #12  | AS14080  | 24         | REGRESSED                      | Telmex Colombia S.A.
    #13  | AS19429  | 20         | INCONSISTENT                   | ETB - Colombia
    #14  | AS23520  | 19         | PASSIVE (Clean Pipe)           | Columbus Networks USA, Inc.
    #15  | AS52320  | 16         | ACTIVE LOCAL ROV               | V.tal (GlobeNet)
    #16  | AS174    | 13         | CORE: ACTIVE PROTECTOR         | Cogent Communications, LLC
    #17  | AS267708 | 9          | REGRESSED                      | SP SISTEMAS PALACIOS LTDA
    #18  | AS18747  | 9          | PARTIAL: VULNERABLE (Mixed)    | IFX Corporation
    #19  | AS273103 | 8          | PARTIAL: VULNERABLE (Mixed)    | TV&MÁS S.A.S
    #20  | AS10753  | 8          | PARTIAL: VULNERABLE (Mixed)    | Level 3 Parent, LLC

    ====================================================================================================
     IPv6 DIFFERENCES (CO networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS273212 | STUB: UNRELIABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | SISTEMAS, TELECOMUNICACIONES Y BIOMEDICO
    AS272896 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | COMSSET COMUNICACIONES SAS
    AS270018 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | LA PREVISORA S.A. COMPAÑIA DE SEGUROS
    AS266860 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | CONEXION DIGITAL EXPRESS S.A.S.
    AS26605  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Universidad Industrial de Santander - UI
    AS27941  | STUB: UNRELIABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | CONSULNETWORK LTDA
