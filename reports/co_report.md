    [*] Loading Global Audit for CO...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: CO (Colombia)
    ====================================================================================================
    Total Networks:      543
    Total Cone Gravity:  2,469
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):    46 ( 8.5%) -> Protects 80.8% of Traffic
    VULNERABLE NETWORKS:       394 (72.6%) -> Exposes  18.4% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        331 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict    28 ( 8.5%)   IPv6 verdict    34 (10.3%)
      VULNERABLE main verdict   300 (90.6%)   IPv6 verdict   296 (89.4%)

    ====================================================================================================
     THE CO CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS7195   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 1878     | 95%    | EdgeUno
    AS18678  | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 171      | 5%     | INTERNEXA S.A. E.S.P
    AS52320  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 112      | -      | V.tal (GlobeNet)
    AS262191 | REGRESSED                      | REGRESSED                      | 61       | 1%     | LIBERTY NETWORKS DE COLOMBIA S.A.S
    AS27951  | REGRESSED                      | REGRESSED                      | 53       | 0%     | Media Commerce Partners S.A
    AS3816   | REGRESSED                      | REGRESSED                      | 47       | 4%     | COLOMBIA TELECOMUNICACIONES S.A. ESP BIC
    AS262186 | REGRESSED                      | REGRESSED                      | 29       | 1%     | TV AZTECA SUCURSAL COLOMBIA
    AS14080  | REGRESSED                      | REGRESSED                      | 26       | 38%    | Telmex Colombia S.A.
    AS13489  | REGRESSED                      | REGRESSED                      | 23       | 0%     | EPM Telecomunicaciones S.A. E.S.P.
    AS273103 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 18       | 93%    | TV&MÁS S.A.S
    AS19429  | REGRESSED                      | REGRESSED                      | 14       | 7%     | ETB - Colombia
    AS267708 | REGRESSED                      | REGRESSED                      | 8        | 1%     | SP SISTEMAS PALACIOS LTDA
    AS270075 | REGRESSED                      | REGRESSED                      | 6        | 0%     | SUPER REDES S.A.S
    AS272156 | REGRESSED                      | REGRESSED                      | 4        | 0%     | WEB MASTER COLOMBIA SAS
    AS267823 | REGRESSED                      | REGRESSED                      | 4        | 0%     | ATENEA TELECOMUNICACIONES S.A.S
    AS265688 | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 4        | 93%    | SINERGY SOLUCIONES INTEGRALES
    AS273168 | VULNERABLE                     | VULNERABLE                     | 2        | -      | INFRAESTRUCTURA Y REDES SAS
    AS273020 | VULNERABLE                     | VULNERABLE                     | 2        | -      | IN QUALITY TELECOMUNICATIONS S.A.S. ZOMA
    AS269804 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1        | 0%     | SEPCOM COMUNICACIONES SAS
    AS271957 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 1        | 0%     | SOMOS NETWORKS COLOMBIA S.A.S. BIC

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to CO?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS18678  | 65         | VULNERABLE (Atlas Verified)    | INTERNEXA S.A. E.S.P
    #2   | AS52468  | 64         | PARTIAL: VULNERABLE (Mixed)    | UFINET PANAMA S.A.
    #3   | AS27951  | 48         | REGRESSED                      | Media Commerce Partners S.A
    #4   | AS262191 | 46         | REGRESSED                      | LIBERTY NETWORKS DE COLOMBIA S.A.S
    #5   | AS3549   | 46         | ACTIVE LOCAL ROV               | Lumen (fka. Global Crossing)
    #6   | AS3816   | 35         | REGRESSED                      | COLOMBIA TELECOMUNICACIONES S.A. ESP BIC
    #7   | AS3356   | 33         | CORE: ACTIVE PROTECTOR         | Lumen (Level 3)
    #8   | AS262186 | 32         | REGRESSED                      | TV AZTECA SUCURSAL COLOMBIA
    #9   | AS262589 | 30         | PARTIAL: VULNERABLE (Mixed)    | SAMM (Internexa)
    #10  | AS13489  | 24         | REGRESSED                      | EPM Telecomunicaciones S.A. E.S.P.
    #11  | AS14080  | 23         | REGRESSED                      | Telmex Colombia S.A.
    #12  | AS7195   | 21         | ACTIVE LOCAL ROV               | EdgeUno
    #13  | AS19429  | 20         | REGRESSED                      | ETB - Colombia
    #14  | AS23520  | 18         | PARTIAL: VULNERABLE (Mixed)    | Columbus Networks USA, Inc.
    #15  | AS52320  | 15         | ACTIVE LOCAL ROV               | V.tal (GlobeNet)
    #16  | AS174    | 13         | INCONSISTENT                   | Cogent Communications, LLC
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
    AS269804 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | SEPCOM COMUNICACIONES SAS
    AS271957 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/4            | SOMOS NETWORKS COLOMBIA S.A.S. BIC
    AS272896 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | COMSSET COMUNICACIONES SAS
    AS271952 | STUB: UNRELIABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | UNICABLE H.D. SAS
    AS270018 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | LA PREVISORA S.A. COMPAÑIA DE SEGUROS
    AS266860 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | CONEXION DIGITAL EXPRESS S.A.S.
    AS27941  | STUB: UNRELIABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | CONSULNETWORK LTDA

Network names and tags: [bgp.tools](https://bgp.tools).
