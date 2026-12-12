    [*] Loading Global Audit for CL...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: CL (Chile)
    ====================================================================================================
    Total Networks:      385
    Total Cone Gravity:  283
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):    35 ( 9.1%) -> Protects 17.3% of Traffic
    VULNERABLE NETWORKS:       272 (70.6%) -> Exposes  75.6% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        124 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict    20 (16.1%)   IPv6 verdict    29 (23.4%)
      VULNERABLE main verdict   102 (82.3%)   IPv6 verdict    94 (75.8%)

    ====================================================================================================
     THE CL CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS263702 | REGRESSED                      | REGRESSED                      | 64       | 0%     | GRUPO ZGH SPA
    AS14259  | REGRESSED                      | REGRESSED                      | 61       | 1%     | Gtd Internet S.A.
    AS7004   | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 29       | 94%    | TELEFÓNICA CHILE S.A.
    AS61503  | REGRESSED                      | REGRESSED                      | 19       | 0%     | SERVICIOS DE TELECOMUNICACIONES INTERCAB
    AS16629  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 19       | 96%    | CTC. CORP S.A. (TELEFONICA EMPRESAS)
    AS6471   | Unverified (Transit/Peer?)     | -                              | 18       | -      | ENTEL CHILE S.A.
    AS6429   | REGRESSED                      | REGRESSED                      | 14       | 0%     | Telmex Chile Internet S.A.
    AS266771 | REGRESSED                      | REGRESSED                      | 9        | 5%     | MAKRONET CONSULTING TECNOLOGIA E INFORMA
    AS14117  | REGRESSED                      | REGRESSED                      | 8        | 0%     | Telefonica del Sur S.A.
    AS265757 | REGRESSED                      | REGRESSED                      | 7        | 0%     | Intersur Limitada
    AS11340  | REGRESSED                      | -                              | 6        | 12%    | Red Universitaria Nacional
    AS64139  | REGRESSED                      | REGRESSED                      | 5        | 0%     | GRUPO METROWAN TELECOM SPA
    AS264827 | REGRESSED                      | REGRESSED                      | 5        | 0%     | WIRCOM S.P.A.
    AS10778  | REGRESSED                      | -                              | 4        | -      | MCL Internet
    AS27901  | REGRESSED                      | REGRESSED                      | 4        | 0%     | Pacifico Cable SPA.
    AS262237 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 3        | -      | Orbyta S.A.
    AS266830 | REGRESSED                      | REGRESSED                      | 3        | 1%     | AIRPOINT TELECOMUNICACIONES LIMITADA
    AS27986  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 2        | -      | ENTEL CHILE S.A.
    AS265662 | REGRESSED                      | REGRESSED                      | 1        | 0%     | TLINK SPA
    AS271869 | REGRESSED                      | REGRESSED                      | 1        | 0%     | SERVICIOS ZONALES DE INTERNET LIMITADA

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to CL?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS14259  | 53         | REGRESSED                      | Gtd Internet S.A.
    #2   | AS263702 | 46         | REGRESSED                      | GRUPO ZGH SPA
    #3   | AS7004   | 33         | PASSIVE (Clean Pipe)           | TELEFÓNICA CHILE S.A.
    #4   | AS6429   | 22         | REGRESSED                      | Telmex Chile Internet S.A.
    #5   | AS6471   | 20         | Unverified (Transit/Peer?)     | ENTEL CHILE S.A.
    #6   | AS3549   | 20         | ACTIVE LOCAL ROV               | Lumen (fka. Global Crossing)
    #7   | AS174    | 19         | CORE: ACTIVE PROTECTOR         | Cogent Communications, LLC
    #8   | AS263237 | 18         | PARTIAL: VULNERABLE (Mixed)    | PowerHost Telecom SPA
    #9   | AS16629  | 17         | ACTIVE LOCAL ROV               | CTC. CORP S.A. (TELEFONICA EMPRESAS)
    #10  | AS7049   | 16         | REGRESSED                      | Silica Networks Argentina S.A.
    #11  | AS3356   | 15         | CORE: ACTIVE PROTECTOR         | Lumen (Level 3)
    #12  | AS61503  | 14         | REGRESSED                      | SERVICIOS DE TELECOMUNICACIONES INTERCAB
    #13  | AS7195   | 12         | ACTIVE LOCAL ROV               | EdgeUno
    #14  | AS266771 | 12         | REGRESSED                      | MAKRONET CONSULTING TECNOLOGIA E INFORMA
    #15  | AS12956  | 10         | CORE: ACTIVE PROTECTOR         | Telxius (Telefonica Global)
    #16  | AS18747  | 10         | PARTIAL: VULNERABLE (Mixed)    | IFX Corporation
    #17  | AS266830 | 10         | REGRESSED                      | AIRPOINT TELECOMUNICACIONES LIMITADA
    #18  | AS262589 | 9          | PARTIAL: VULNERABLE (Mixed)    | SAMM (Internexa)
    #19  | AS14117  | 9          | REGRESSED                      | Telefonica del Sur S.A.
    #20  | AS52468  | 8          | PASSIVE (Clean Pipe)           | UFINET PANAMA S.A.

    ====================================================================================================
     IPv6 DIFFERENCES (CL networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS262237 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 2/3            | Orbyta S.A.
    AS27986  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | ENTEL CHILE S.A.
    AS267848 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Mainstreet Ltda
    AS263784 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | BYNARYA SPA
    AS264806 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | TNA Solutions SpA
    AS265743 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | COMERCIAL WASHINGTON ERNESTO OYARCE SAZO
    AS20191  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Pontificia Universidad Catolica de Chile
    AS27978  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Telmex Servicios Empresariales S.A.
    AS61506  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Insacom y Cia. Limitada
    AS61526  | PROVIDER UNKNOWN (In BGP)      | STUB: PASSIVE (Clean Pipe)     | 0/1            | PIT CHILE SP
