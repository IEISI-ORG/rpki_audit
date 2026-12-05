    [*] Loading Data...
        - Loading ASN data from packed file... OK (126,375 records)
        - Loading Cones from final_as_rank.csv... OK (88082 ASNs)
        - Loading Graph from data/downstream_graph.json... OK
    [*] Fetching real ASPA objects from console.rpki-client.org...
        - 4,370 ASNs have a real, published ASPA object

    ====================================================================================================
     1. REAL ASPA ADOPTION (Ground Truth, not a Model)
    ====================================================================================================
    Total audited ASNs:                     123,885
    ASNs with an inferred upstream (customers): 87,695
    ASNs with a real published ASPA object:  4,370 (3.53% of all ASNs, 4.98% of ASNs with a provider to declare)
    Average declared providers per ASPA record: 3.29 (max 249)

    ====================================================================================================
     2. MODEL vs REALITY — 'Ready-to-Sign Giants'
    ====================================================================================================
    Giants (cone > 100) with 100% ROA hygiene and 100% secure upstreams:
      Ready-to-sign giants:     134
      ...who HAVE signed ASPA:  15 (11.2%)
      ...who HAVEN'T yet:       119 (88.8%)

      Top 10 ready-but-unsigned (by cone, actionable outreach targets):
        AS6939   | cone 71,064  | Hurricane Electric LLC
        AS35280  | cone 52,938  | F5 Networks SARL
        AS9002   | cone 44,328  | RETN Limited
        AS17639  | cone 43,037  | Converge ICT Solutions Inc.
        AS34549  | cone 33,907  | meerfarbig GmbH & Co. KG
        AS48362  | cone 33,821  | Stadtwerke Feldkirch
        AS34927  | cone 33,526  | iFog GmbH
        AS6204   | cone 25,325  | ZET Communications S.R.L.
        AS50304  | cone 13,551  | Blix Solutions AS
        AS1836   | cone 13,461  | green.ch AG

    ====================================================================================================
     3. TOPOLOGY VALIDATION — Declared ASPA Providers vs Our Inferred Upstreams
    ====================================================================================================
    For ASNs where we have BOTH a real ASPA declaration and an inferred upstream set:
      ASNs comparable (both declared and inferred data exist): 3,907
      Exact match (Jaccard = 1.0):    1,841 (47.1%)
      Mean Jaccard overlap:           0.731
      Median Jaccard overlap:         0.750

      Biggest mismatches (declared vs inferred providers disagree most):
        AS269288 | DW SOLUTIONS SERVICOS DE TELECOMUNI | Jaccard 0.00 | declared=[52873, 61618] inferred=[52872]
        AS150697 | S N FIBER                           | Jaccard 0.00 | declared=[136969] inferred=[139088, 139820]
        AS154383 | ZORNTECH WEB SOLUTIONS              | Jaccard 0.00 | declared=[17644, 23470, 55492, 63969, 138640, 139921] inferred=[207208]
        AS136809 | FAST ZONE IT                        | Jaccard 0.00 | declared=[17644, 150142] inferred=[62610, 63199, 401322]
        AS153947 | FAST ZONE IT                        | Jaccard 0.00 | declared=[17644, 150142] inferred=[51765]
        AS141733 | Legion Telecom Pty Ltd              | Jaccard 0.00 | declared=[2764] inferred=[141457]
        AS18025  | Bhutan Telecom Ltd                  | Jaccard 0.00 | declared=[18024] inferred=[17660]
        AS23930  | VITRO INC.                          | Jaccard 0.00 | declared=[1299, 3491, 4635, 4637, 4779, 6648, 7707, 9299, 15169, 15412, 17639, 18187, 18392, 23942, 24095, 24115, 55821, 59360, 135607] inferred=[7629]
        AS134382 | M/S Legenda IT                      | Jaccard 0.00 | declared=[10075] inferred=[58945]
        AS133298 | Netflow broadband Pvt Ltd.          | Jaccard 0.00 | declared=[150593] inferred=[18229]

    ====================================================================================================
     4. REAL ADOPTERS BY RIR
    ====================================================================================================
      ripencc    | 2,269 adopters
      arin       |   882 adopters
      apnic      |   834 adopters
      lacnic     |   380 adopters
      afrinic    |     2 adopters

    ====================================================================================================
     TOP 15 REAL ASPA ADOPTERS BY CONE SIZE
    ====================================================================================================
    ASN      | Country         | Cone     | Verdict              | Name
    ----------------------------------------------------------------------------------------------------
    AS174    | United States   | 75,460   | CORE: ACTIVE PROTECT | Cogent Communications, LLC
    AS7018   | United States   | 73,328   | REGRESSED            | AT&T Enterprises, LLC
    AS1299   | Sweden          | 73,027   | CORE: ACTIVE PROTECT | Arelion (fka. Telia Carrier)
    AS3257   | United States   | 72,437   | CORE: ACTIVE PROTECT | GTT Communications Inc.
    AS6762   | Italy           | 71,434   | CORE: ACTIVE PROTECT | Telecom Italia Sparkle (Seabone)
    AS3320   | Germany         | 71,388   | CORE: ACTIVE PROTECT | Deutsche Telekom AG
    AS6830   | Netherlands     | 71,307   | CORE: ACTIVE PROTECT | Liberty Global Europe Holding B.V.
    AS33891  | Germany         | 46,239   | ACTIVE LOCAL ROV     | Core-Backbone GmbH
    AS34019  | France          | 34,125   | ACTIVE LOCAL ROV     | Hivane Association
    AS12779  | Italy           | 28,037   | ACTIVE LOCAL ROV     | IT.Gate S.p.A.
    AS25091  | Switzerland     | 17,496   | PASSIVE (Clean Pipe) | IP-Max SA
    AS56662  | Poland          | 11,578   | PARTIAL: VULNERABLE  | Marcin Gondek
    AS212024 | France          | 11,515   | PARTIAL: VULNERABLE  | Marc Schmitt
    AS49673  | Russian Federat | 9,070    | PARTIAL: VULNERABLE  | Truenetwork LLC
    AS204092 | France          | 8,695    | ACTIVE LOCAL ROV     | Association GRIFON

    [+] Full cross-reference saved to aspa_real_vs_model.csv
