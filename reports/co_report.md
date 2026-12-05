    [*] Loading Global Audit for CO...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: CO (Colombia)
    ====================================================================================================
    Total Networks:      543
    Total Cone Gravity:  2,507
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):    42 ( 7.7%) -> Protects 88.0% of Traffic
    VULNERABLE NETWORKS:       398 (73.3%) -> Exposes  10.6% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        334 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict    25 ( 7.5%)   IPv6 verdict    33 ( 9.9%)
      VULNERABLE main verdict   306 (91.6%)   IPv6 verdict   298 (89.2%)

    ====================================================================================================
     THE CO CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS7195   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 1907     | 92%    | EdgeUno
    AS18678  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 170      | 7%     | INTERNEXA S.A. E.S.P
    AS52320  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 120      | -      | V.tal (GlobeNet)
    AS262191 | REGRESSED                      | REGRESSED                      | 60       | 2%     | LIBERTY NETWORKS DE COLOMBIA S.A.S
    AS27951  | INCONSISTENT                   | INCONSISTENT                   | 55       | 25%    | Media Commerce Partners S.A
    AS3816   | REGRESSED                      | REGRESSED                      | 45       | 4%     | COLOMBIA TELECOMUNICACIONES S.A. ESP BIC
    AS262186 | REGRESSED                      | REGRESSED                      | 28       | 0%     | TV AZTECA SUCURSAL COLOMBIA
    AS14080  | REGRESSED                      | REGRESSED                      | 26       | 35%    | Telmex Colombia S.A.
    AS13489  | REGRESSED                      | REGRESSED                      | 25       | 0%     | EPM Telecomunicaciones S.A. E.S.P.
    AS273103 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 20       | 95%    | TV&MÁS S.A.S
    AS19429  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 15       | 60%    | ETB - Colombia
    AS267708 | REGRESSED                      | REGRESSED                      | 8        | 0%     | SP SISTEMAS PALACIOS LTDA
    AS270075 | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 7        | 0%     | SUPER REDES S.A.S
    AS267823 | REGRESSED                      | REGRESSED                      | 4        | 0%     | ATENEA TELECOMUNICACIONES S.A.S
    AS265688 | INCONSISTENT                   | INCONSISTENT                   | 4        | 23%    | SINERGY SOLUCIONES INTEGRALES
    AS272156 | REGRESSED                      | REGRESSED                      | 3        | 7%     | WEB MASTER COLOMBIA SAS
    AS273020 | REGRESSED                      | REGRESSED                      | 2        | 0%     | IN QUALITY TELECOMUNICATIONS S.A.S. ZOMA
    AS27845  | REGRESSED                      | REGRESSED                      | 1        | 9%     | Empresa de Recursos Tecnologicos S.A E.S
    AS273168 | VULNERABLE                     | VULNERABLE                     | 1        | -      | INFRAESTRUCTURA Y REDES SAS
    AS271957 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 1        | 0%     | SOMOS NETWORKS COLOMBIA S.A.S. BIC

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to CO?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS18678  | 65         | PASSIVE (Clean Pipe)           | INTERNEXA S.A. E.S.P
    #2   | AS52468  | 64         | PASSIVE (Clean Pipe)           | UFINET PANAMA S.A.
    #3   | AS27951  | 48         | INCONSISTENT                   | Media Commerce Partners S.A
    #4   | AS262191 | 46         | REGRESSED                      | LIBERTY NETWORKS DE COLOMBIA S.A.S
    #5   | AS3549   | 46         | ACTIVE LOCAL ROV               | Lumen (fka. Global Crossing)
    #6   | AS3816   | 35         | REGRESSED                      | COLOMBIA TELECOMUNICACIONES S.A. ESP BIC
    #7   | AS3356   | 33         | CORE: ACTIVE PROTECTOR         | Lumen (Level 3)
    #8   | AS262186 | 32         | REGRESSED                      | TV AZTECA SUCURSAL COLOMBIA
    #9   | AS262589 | 30         | PARTIAL: VULNERABLE (Mixed)    | SAMM (Internexa)
    #10  | AS13489  | 24         | REGRESSED                      | EPM Telecomunicaciones S.A. E.S.P.
    #11  | AS7195   | 23         | ACTIVE LOCAL ROV               | EdgeUno
    #12  | AS14080  | 23         | REGRESSED                      | Telmex Colombia S.A.
    #13  | AS19429  | 20         | PARTIAL: VULNERABLE (Mixed)    | ETB - Colombia
    #14  | AS23520  | 18         | PASSIVE (Clean Pipe)           | Columbus Networks USA, Inc.
    #15  | AS52320  | 15         | ACTIVE LOCAL ROV               | V.tal (GlobeNet)
    #16  | AS174    | 13         | CORE: ACTIVE PROTECTOR         | Cogent Communications, LLC
    #17  | AS18747  | 10         | PARTIAL: VULNERABLE (Mixed)    | IFX Corporation
    #18  | AS267708 | 9          | REGRESSED                      | SP SISTEMAS PALACIOS LTDA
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
    AS271952 | STUB: UNRELIABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | UNICABLE H.D. SAS
    AS267832 | STUB: UNRELIABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | VELONET SAS
    AS270018 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | LA PREVISORA S.A. COMPAÑIA DE SEGUROS
    AS266860 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | CONEXION DIGITAL EXPRESS S.A.S.
    AS26605  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Universidad Industrial de Santander - UI
    AS27941  | STUB: UNRELIABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | CONSULNETWORK LTDA
