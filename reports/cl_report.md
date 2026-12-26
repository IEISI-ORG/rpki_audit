    [*] Loading Global Audit for CL...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: CL (Chile)
    ====================================================================================================
    Total Networks:      411
    Total Cone Gravity:  305
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):    41 (10.0%) -> Protects 15.7% of Traffic
    VULNERABLE NETWORKS:       282 (68.6%) -> Exposes  72.1% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        129 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict    13 (10.1%)   IPv6 verdict    21 (16.3%)
      VULNERABLE main verdict   111 (86.0%)   IPv6 verdict   105 (81.4%)

    ====================================================================================================
     THE CL CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS14259  | REGRESSED                      | REGRESSED                      | 68       | 0%     | Gtd Internet S.A.
    AS263702 | REGRESSED                      | REGRESSED                      | 63       | 0%     | GRUPO ZGH SPA
    AS7004   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 29       | 96%    | TELEFÓNICA CHILE S.A.
    AS16629  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 19       | 98%    | CTC. CORP S.A. (TELEFONICA EMPRESAS)
    AS61503  | REGRESSED                      | REGRESSED                      | 19       | 0%     | SERVICIOS DE TELECOMUNICACIONES INTERCAB
    AS6471   | Unverified (Transit/Peer?)     | -                              | 16       | -      | ENTEL CHILE S.A.
    AS263237 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 15       | -      | PowerHost Telecom SPA
    AS6429   | REGRESSED                      | REGRESSED                      | 14       | 0%     | Telmex Chile Internet S.A.
    AS266771 | REGRESSED                      | REGRESSED                      | 9        | 12%    | MAKRONET CONSULTING TECNOLOGIA E INFORMA
    AS14117  | REGRESSED                      | REGRESSED                      | 7        | 0%     | Telefonica del Sur S.A.
    AS265757 | REGRESSED                      | REGRESSED                      | 7        | 0%     | Intersur Limitada
    AS11340  | REGRESSED                      | -                              | 7        | 1%     | Red Universitaria Nacional
    AS264827 | REGRESSED                      | REGRESSED                      | 7        | 0%     | WIRCOM S.P.A.
    AS64139  | REGRESSED                      | REGRESSED                      | 5        | 0%     | GRUPO METROWAN TELECOM SPA
    AS27901  | REGRESSED                      | REGRESSED                      | 5        | 0%     | Pacifico Cable SPA.
    AS10778  | VULNERABLE                     | -                              | 4        | -      | MCL Internet
    AS262237 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 3        | -      | Orbyta S.A.
    AS266830 | REGRESSED                      | REGRESSED                      | 3        | 0%     | AIRPOINT TELECOMUNICACIONES LIMITADA
    AS27986  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 2        | -      | ENTEL CHILE S.A.
    AS271869 | REGRESSED                      | REGRESSED                      | 1        | 0%     | SERVICIOS ZONALES DE INTERNET LIMITADA

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to CL?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS14259  | 54         | REGRESSED                      | Gtd Internet S.A.
    #2   | AS263702 | 46         | REGRESSED                      | GRUPO ZGH SPA
    #3   | AS7004   | 33         | ACTIVE LOCAL ROV               | TELEFÓNICA CHILE S.A.
    #4   | AS3549   | 26         | ACTIVE LOCAL ROV               | Lumen (fka. Global Crossing)
    #5   | AS3356   | 22         | CORE: ACTIVE PROTECTOR         | Lumen (Level 3)
    #6   | AS174    | 21         | INCONSISTENT                   | Cogent Communications, LLC
    #7   | AS6429   | 21         | REGRESSED                      | Telmex Chile Internet S.A.
    #8   | AS6471   | 20         | Unverified (Transit/Peer?)     | ENTEL CHILE S.A.
    #9   | AS263237 | 18         | PARTIAL: VULNERABLE (Mixed)    | PowerHost Telecom SPA
    #10  | AS7049   | 18         | REGRESSED                      | Silica Networks Argentina S.A.
    #11  | AS16629  | 17         | ACTIVE LOCAL ROV               | CTC. CORP S.A. (TELEFONICA EMPRESAS)
    #12  | AS7195   | 14         | ACTIVE LOCAL ROV               | EdgeUno
    #13  | AS61503  | 14         | REGRESSED                      | SERVICIOS DE TELECOMUNICACIONES INTERCAB
    #14  | AS12956  | 12         | CORE: ACTIVE PROTECTOR         | Telxius (Telefonica Global)
    #15  | AS18747  | 12         | PARTIAL: VULNERABLE (Mixed)    | IFX Corporation
    #16  | AS266771 | 12         | REGRESSED                      | MAKRONET CONSULTING TECNOLOGIA E INFORMA
    #17  | AS262589 | 11         | PARTIAL: VULNERABLE (Mixed)    | SAMM (Internexa)
    #18  | AS266830 | 11         | REGRESSED                      | AIRPOINT TELECOMUNICACIONES LIMITADA
    #19  | AS52468  | 10         | PARTIAL: VULNERABLE (Mixed)    | UFINET PANAMA S.A.
    #20  | AS14117  | 9          | REGRESSED                      | Telefonica del Sur S.A.

    ====================================================================================================
     IPv6 DIFFERENCES (CL networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS27659  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Ingeniería e Informática Asociada Ltda (
    AS263784 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | BYNARYA SPA
    AS264806 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | TNA Solutions SpA
    AS265743 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | COMERCIAL WASHINGTON ERNESTO OYARCE SAZO
    AS20191  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Pontificia Universidad Catolica de Chile
    AS22047  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | VTR BANDA ANCHA S.A.
    AS28099  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | iHosting Servicios Internet Ltda.
    AS61526  | PROVIDER UNKNOWN (In BGP)      | STUB: PASSIVE (Clean Pipe)     | 0/1            | PIT CHILE SpA
    AS52489  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | TELEFÓNICA CHILE S.A.

Network names and tags: [bgp.tools](https://bgp.tools).
