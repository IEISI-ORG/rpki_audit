    [*] Loading Global Audit for CO...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: CO (Colombia)
    ====================================================================================================
    Total Networks:      538
    Total Cone Gravity:  2,419
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):    65 (12.1%) -> Protects 82.1% of Traffic
    VULNERABLE NETWORKS:       365 (67.8%) -> Exposes  8.5% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        330 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict    43 (13.0%)   IPv6 verdict    56 (17.0%)
      VULNERABLE main verdict   281 (85.2%)   IPv6 verdict   270 (81.8%)

    ====================================================================================================
     THE CO CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS7195   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 1829     | 92%    | EdgeUno
    AS18678  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 163      | 7%     | INTERNEXA S.A. E.S.P
    AS52320  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 115      | -      | V.tal (GlobeNet)
    AS262191 | VULNERABLE                     | VULNERABLE                     | 59       | 2%     | LIBERTY NETWORKS DE COLOMBIA S.A.S
    AS27951  | INCONSISTENT                   | INCONSISTENT                   | 58       | 25%    | Media Commerce Partners S.A
    AS3816   | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 45       | 4%     | COLOMBIA TELECOMUNICACIONES S.A. ESP BIC
    AS262186 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 30       | 0%     | TV AZTECA SUCURSAL COLOMBIA
    AS14080  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 26       | 35%    | Telmex Colombia S.A.
    AS13489  | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 25       | 0%     | EPM Telecomunicaciones S.A. E.S.P.
    AS273103 | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 19       | 95%    | TV&MÁS S.A.S
    AS19429  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 15       | 60%    | ETB - Colombia
    AS267708 | REGRESSED                      | REGRESSED                      | 8        | 0%     | SP SISTEMAS PALACIOS LTDA
    AS265688 | INCONSISTENT                   | INCONSISTENT                   | 5        | 23%    | SINERGY SOLUCIONES INTEGRALES
    AS270075 | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 5        | 0%     | SUPER REDES S.A.S
    AS267823 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 5        | 0%     | ATENEA TELECOMUNICACIONES S.A.S
    AS272156 | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 3        | 7%     | WEB MASTER COLOMBIA SAS
    AS273020 | VULNERABLE                     | VULNERABLE                     | 2        | 0%     | IN QUALITY TELECOMUNICATIONS S.A.S. ZOMA
    AS271957 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 1        | 0%     | SOMOS NETWORKS COLOMBIA S.A.S. BIC
    AS272851 | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 1        | 69%    | GIGA FIBRA SAS
    AS273168 | VULNERABLE                     | VULNERABLE                     | 1        | -      | INFRAESTRUCTURA Y REDES SAS

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to CO?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS18678  | 65         | PARTIAL: VULNERABLE (Mixed)    | INTERNEXA S.A. E.S.P
    #2   | AS52468  | 64         | PASSIVE (Clean Pipe)           | UFINET PANAMA S.A.
    #3   | AS27951  | 48         | INCONSISTENT                   | Media Commerce Partners S.A
    #4   | AS262191 | 46         | VULNERABLE                     | LIBERTY NETWORKS DE COLOMBIA S.A.S
    #5   | AS3549   | 46         | ACTIVE LOCAL ROV               | Lumen (fka. Global Crossing)
    #6   | AS3816   | 35         | VULNERABLE (Atlas Verified)    | COLOMBIA TELECOMUNICACIONES S.A. ESP BIC
    #7   | AS3356   | 33         | CORE: ACTIVE PROTECTOR         | Lumen (Level 3)
    #8   | AS262186 | 32         | PARTIAL: VULNERABLE (Mixed)    | TV AZTECA SUCURSAL COLOMBIA
    #9   | AS262589 | 30         | PARTIAL: VULNERABLE (Mixed)    | SAMM (Internexa)
    #10  | AS13489  | 24         | VULNERABLE (Atlas Verified)    | EPM Telecomunicaciones S.A. E.S.P.
    #11  | AS7195   | 23         | ACTIVE LOCAL ROV               | EdgeUno
    #12  | AS14080  | 23         | PARTIAL: VULNERABLE (Mixed)    | Telmex Colombia S.A.
    #13  | AS19429  | 20         | ACTIVE LOCAL ROV               | ETB - Colombia
    #14  | AS23520  | 18         | PASSIVE (Clean Pipe)           | Columbus Networks USA, Inc.
    #15  | AS52320  | 15         | ACTIVE LOCAL ROV               | V.tal (GlobeNet)
    #16  | AS174    | 13         | CORE: ACTIVE PROTECTOR         | Cogent Communications, LLC
    #17  | AS18747  | 10         | PARTIAL: VULNERABLE (Mixed)    | IFX Corporation
    #18  | AS267708 | 9          | REGRESSED                      | SP SISTEMAS PALACIOS LTDA
    #19  | AS10753  | 8          | ACTIVE LOCAL ROV               | Level 3 Parent, LLC
    #20  | AS273103 | 8          | ACTIVE LOCAL ROV               | TV&MÁS S.A.S

    ====================================================================================================
     IPv6 DIFFERENCES (CO networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS18678  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/5            | INTERNEXA S.A. E.S.P
    AS271957 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/5            | SOMOS NETWORKS COLOMBIA S.A.S. BIC
    AS273001 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | TELECOMUNICACIONES DEL CATATUMBO S.A.S
    AS273057 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | REDETEK SAS
    AS273212 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | SISTEMAS, TELECOMUNICACIONES Y BIOMEDICO
    AS273131 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | NETSLINK SAS
    AS272896 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | COMSSET COMUNICACIONES SAS
    AS272869 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | INTERCOMM DE NARIÑO SAS
    AS271952 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | UNICABLE H.D. SAS
    AS267832 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | VELONET SAS
    AS270018 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | LA PREVISORA S.A. COMPAÑIA DE SEGUROS
    AS266860 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | CONEXION DIGITAL EXPRESS S.A.S.
    AS27941  | STUB: UNRELIABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | CONSULNETWORK LTDA
