    [*] Loading Data...
        - Loading ASN data from packed file... OK (126,242 records)
        - Loading Cones from final_as_rank.csv... OK (88157 ASNs)
        - Loading Graph from data/downstream_graph.json... OK
    [*] Fetching real ASPA objects from console.rpki-client.org...
        - 4,260 ASNs have a real, published ASPA object

    ====================================================================================================
     1. REAL ASPA ADOPTION (Ground Truth, not a Model)
    ====================================================================================================
    Total audited ASNs:                     123,792
    ASNs with an inferred upstream (customers): 87,796
    ASNs with a real published ASPA object:  4,260 (3.44% of all ASNs, 4.85% of ASNs with a provider to declare)
    Average declared providers per ASPA record: 3.31 (max 246)

    ====================================================================================================
     2. MODEL vs REALITY — 'Ready-to-Sign Giants'
    ====================================================================================================
    Giants (cone > 100) with 100% ROA hygiene and 100% secure upstreams:
      Ready-to-sign giants:     114
      ...who HAVE signed ASPA:  16 (14.0%)
      ...who HAVEN'T yet:       98 (86.0%)

      Top 10 ready-but-unsigned (by cone, actionable outreach targets):
        AS6939   | cone 71,140  | Hurricane Electric LLC
        AS35280  | cone 52,695  | F5 Networks SARL
        AS9002   | cone 44,814  | RETN Limited
        AS34549  | cone 33,786  | meerfarbig GmbH & Co. KG
        AS6204   | cone 29,545  | ZET Communications S.R.L.
        AS50304  | cone 14,720  | Blix Solutions AS
        AS1836   | cone 13,899  | green.ch AG
        AS56655  | cone 13,221  | Gigahost AS
        AS52468  | cone 6,727   | UFINET PANAMA S.A.
        AS31500  | cone 5,636   | Global Network Management Inc

    ====================================================================================================
     3. TOPOLOGY VALIDATION — Declared ASPA Providers vs Our Inferred Upstreams
    ====================================================================================================
    For ASNs where we have BOTH a real ASPA declaration and an inferred upstream set:
      ASNs comparable (both declared and inferred data exist): 3,817
      Exact match (Jaccard = 1.0):    1,785 (46.8%)
      Mean Jaccard overlap:           0.730
      Median Jaccard overlap:         0.750

      Biggest mismatches (declared vs inferred providers disagree most):
        AS269288 | DW SOLUTIONS SERVICOS DE TELECOMUNI | Jaccard 0.00 | declared=[52873, 61618] inferred=[52872]
        AS150697 | S N FIBER                           | Jaccard 0.00 | declared=[136969] inferred=[139088, 139820]
        AS154383 | ZORNTECH WEB SOLUTIONS              | Jaccard 0.00 | declared=[17644, 23470, 55492, 63969, 138640, 139921] inferred=[207208]
        AS18025  | Bhutan Telecom Ltd                  | Jaccard 0.00 | declared=[18024] inferred=[17660]
        AS136809 | FAST ZONE IT                        | Jaccard 0.00 | declared=[17644, 150142] inferred=[62610, 63199, 401322]
        AS153947 | FAST ZONE IT                        | Jaccard 0.00 | declared=[17644, 150142] inferred=[51765]
        AS23930  | VITRO INC.                          | Jaccard 0.00 | declared=[1299, 3491, 4635, 4637, 4779, 6648, 7707, 9299, 15169, 15412, 17639, 18187, 18392, 23942, 24095, 24115, 55821, 59360, 135607] inferred=[7629]
        AS141733 | Legion Telecom Pty Ltd              | Jaccard 0.00 | declared=[2764] inferred=[141457]
        AS140995 | The 1 Web Solution                  | Jaccard 0.00 | declared=[58689] inferred=[137491]
        AS155053 | Foorty Digital                      | Jaccard 0.00 | declared=[10075] inferred=[150178]

    ====================================================================================================
     4. REAL ADOPTERS BY RIR
    ====================================================================================================
      ripencc    | 2,229 adopters
      arin       |   868 adopters
      apnic      |   791 adopters
      lacnic     |   367 adopters
      afrinic    |     2 adopters

    ====================================================================================================
     TOP 15 REAL ASPA ADOPTERS BY CONE SIZE
    ====================================================================================================
    ASN      | Country         | Cone     | Verdict              | Name
    ----------------------------------------------------------------------------------------------------
    AS174    | United States   | 75,399   | CORE: ACTIVE PROTECT | Cogent Communications, LLC
    AS7018   | United States   | 73,252   | CORE: UNPROTECTED    | AT&T Enterprises, LLC
    AS1299   | Sweden          | 72,949   | CORE: ACTIVE PROTECT | Arelion (fka. Telia Carrier)
    AS3257   | United States   | 72,356   | CORE: ACTIVE PROTECT | GTT Communications Inc.
    AS6762   | Italy           | 71,345   | CORE: ACTIVE PROTECT | Telecom Italia Sparkle (Seabone)
    AS3320   | Germany         | 71,321   | CORE: ACTIVE PROTECT | Deutsche Telekom AG
    AS6830   | Netherlands     | 71,241   | CORE: ACTIVE PROTECT | Liberty Global Europe Holding B.V.
    AS33891  | Germany         | 46,454   | ACTIVE LOCAL ROV     | Core-Backbone GmbH
    AS34019  | France          | 34,277   | ACTIVE LOCAL ROV     | Hivane Association
    AS12779  | Italy           | 28,833   | ACTIVE LOCAL ROV     | IT.Gate S.p.A.
    AS25091  | Switzerland     | 19,692   | PASSIVE (Clean Pipe) | IP-Max SA
    AS56662  | Poland          | 12,838   | PARTIAL: VULNERABLE  | Marcin Gondek
    AS212024 | France          | 12,170   | VULNERABLE           | Marc Schmitt
    AS49673  | Russian Federat | 9,818    | PARTIAL: VULNERABLE  | Truenetwork LLC
    AS204092 | France          | 9,301    | ACTIVE LOCAL ROV     | Association GRIFON

    [+] Full cross-reference saved to aspa_real_vs_model.csv
