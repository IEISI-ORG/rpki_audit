    [*] Loading Global Audit for CO...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: CO (Colombia)
    ====================================================================================================
    Total Networks:      532
    Total Cone Gravity:  1,222
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):    27 ( 5.1%) -> Protects 14.3% of Traffic
    VULNERABLE NETWORKS:       400 (75.2%) -> Exposes  84.0% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        333 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict    22 ( 6.6%)   IPv6 verdict    29 ( 8.7%)
      VULNERABLE main verdict   308 (92.5%)   IPv6 verdict   303 (91.0%)

    ====================================================================================================
     THE CO CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS23520  | REGRESSED                      | REGRESSED                      | 726      | 0%     | Columbus Networks USA, Inc.
    AS18678  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 171      | 5%     | INTERNEXA S.A. E.S.P
    AS262191 | REGRESSED                      | REGRESSED                      | 60       | 2%     | LIBERTY NETWORKS DE COLOMBIA S.A.S
    AS27951  | REGRESSED                      | REGRESSED                      | 54       | 19%    | Media Commerce Partners S.A
    AS3816   | REGRESSED                      | REGRESSED                      | 47       | 4%     | COLOMBIA TELECOMUNICACIONES S.A. ESP BIC
    AS262186 | REGRESSED                      | REGRESSED                      | 29       | 1%     | TV AZTECA SUCURSAL COLOMBIA
    AS14080  | REGRESSED                      | REGRESSED                      | 26       | 35%    | Telmex Colombia S.A.
    AS13489  | REGRESSED                      | REGRESSED                      | 26       | 0%     | EPM Telecomunicaciones S.A. E.S.P.
    AS273103 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 19       | 90%    | TV&MÁS S.A.S
    AS19429  | REGRESSED                      | REGRESSED                      | 14       | 3%     | ETB - Colombia
    AS18747  | REGRESSED                      | REGRESSED                      | 13       | 2%     | IFX Corporation
    AS270075 | REGRESSED                      | REGRESSED                      | 7        | 0%     | SUPER REDES S.A.S
    AS267708 | REGRESSED                      | REGRESSED                      | 7        | 1%     | SP SISTEMAS PALACIOS LTDA
    AS265688 | VOLATILE                       | VOLATILE                       | 4        | 46%    | SINERGY SOLUCIONES INTEGRALES
    AS272156 | REGRESSED                      | REGRESSED                      | 4        | 0%     | WEB MASTER COLOMBIA SAS
    AS267823 | REGRESSED                      | REGRESSED                      | 4        | 0%     | ATENEA TELECOMUNICACIONES S.A.S
    AS273020 | VULNERABLE                     | VULNERABLE                     | 2        | 0%     | IN QUALITY TELECOMUNICATIONS S.A.S. ZOMA
    AS273168 | VULNERABLE                     | VULNERABLE                     | 2        | -      | INFRAESTRUCTURA Y REDES SAS
    AS10299  | REGRESSED                      | REGRESSED                      | 1        | 0%     | EMPRESAS MUNICIPALES DE CALI E.I.C.E. E.
    AS269804 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1        | 0%     | SEPCOM COMUNICACIONES SAS

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to CO?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS18678  | 72         | PASSIVE (Clean Pipe)           | INTERNEXA S.A. E.S.P
    #2   | AS52468  | 61         | REGRESSED                      | UFINET PANAMA S.A.
    #3   | AS27951  | 48         | REGRESSED                      | Media Commerce Partners S.A
    #4   | AS262191 | 48         | REGRESSED                      | LIBERTY NETWORKS DE COLOMBIA S.A.S
    #5   | AS3816   | 35         | REGRESSED                      | COLOMBIA TELECOMUNICACIONES S.A. ESP BIC
    #6   | AS3549   | 34         | ACTIVE LOCAL ROV               | Lumen (fka. Global Crossing)
    #7   | AS262186 | 32         | REGRESSED                      | TV AZTECA SUCURSAL COLOMBIA
    #8   | AS262589 | 31         | PARTIAL: VULNERABLE (Mixed)    | SAMM (Internexa)
    #9   | AS3356   | 30         | CORE: ACTIVE PROTECTOR         | Lumen (Level 3)
    #10  | AS7195   | 25         | ACTIVE LOCAL ROV               | EdgeUno
    #11  | AS13489  | 25         | REGRESSED                      | EPM Telecomunicaciones S.A. E.S.P.
    #12  | AS14080  | 24         | REGRESSED                      | Telmex Colombia S.A.
    #13  | AS19429  | 20         | REGRESSED                      | ETB - Colombia
    #14  | AS23520  | 19         | REGRESSED                      | Columbus Networks USA, Inc.
    #15  | AS52320  | 16         | ACTIVE LOCAL ROV               | V.tal (GlobeNet)
    #16  | AS174    | 13         | CORE: ACTIVE PROTECTOR         | Cogent Communications, LLC
    #17  | AS267708 | 9          | REGRESSED                      | SP SISTEMAS PALACIOS LTDA
    #18  | AS18747  | 9          | REGRESSED                      | IFX Corporation
    #19  | AS273103 | 8          | PARTIAL: VULNERABLE (Mixed)    | TV&MÁS S.A.S
    #20  | AS10753  | 8          | PARTIAL: VULNERABLE (Mixed)    | Level 3 Parent, LLC

    ====================================================================================================
     IPv6 DIFFERENCES (CO networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS271957 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/4            | SOMOS NETWORKS COLOMBIA S.A.S. BIC
    AS269804 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | SEPCOM COMUNICACIONES SAS
    AS273212 | STUB: UNRELIABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | SISTEMAS, TELECOMUNICACIONES Y BIOMEDICO
    AS272896 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | COMSSET COMUNICACIONES SAS
    AS267832 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | VELONET SAS
    AS270018 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | LA PREVISORA S.A. COMPAÑIA DE SEGUROS
    AS266860 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | CONEXION DIGITAL EXPRESS S.A.S.
    AS27941  | STUB: UNRELIABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | CONSULNETWORK LTDA
