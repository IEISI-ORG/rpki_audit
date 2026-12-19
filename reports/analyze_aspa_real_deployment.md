    [*] Loading Data...
        - Loading ASN data from packed file... OK (126,685 records)
        - Loading Cones from final_as_rank.csv... OK (88136 ASNs)
        - Loading Graph from data/downstream_graph.json... OK
    [*] Fetching real ASPA objects from console.rpki-client.org...
        - 4,643 ASNs have a real, published ASPA object

    ====================================================================================================
     1. REAL ASPA ADOPTION (Ground Truth, not a Model)
    ====================================================================================================
    Total audited ASNs:                     124,075
    ASNs with an inferred upstream (customers): 87,776
    ASNs with a real published ASPA object:  4,643 (3.74% of all ASNs, 5.29% of ASNs with a provider to declare)
    Average declared providers per ASPA record: 3.28 (max 251)

    ====================================================================================================
     2. MODEL vs REALITY — 'Ready-to-Sign Giants'
    ====================================================================================================
    Giants (cone > 100) with 100% ROA hygiene and 100% secure upstreams:
      Ready-to-sign giants:     122
      ...who HAVE signed ASPA:  15 (12.3%)
      ...who HAVEN'T yet:       107 (87.7%)

      Top 10 ready-but-unsigned (by cone, actionable outreach targets):
        AS6939   | cone 71,128  | Hurricane Electric LLC
        AS35280  | cone 51,797  | F5 Networks SARL
        AS9002   | cone 43,913  | RETN Limited
        AS34927  | cone 33,938  | iFog GmbH
        AS34549  | cone 33,780  | meerfarbig GmbH & Co. KG
        AS48362  | cone 33,215  | Stadtwerke Feldkirch
        AS6204   | cone 23,050  | ZET Communications S.R.L.
        AS50304  | cone 14,329  | Blix Solutions AS
        AS1836   | cone 13,561  | green.ch AG
        AS56655  | cone 13,119  | Gigahost AS

    ====================================================================================================
     3. TOPOLOGY VALIDATION — Declared ASPA Providers vs Our Inferred Upstreams
    ====================================================================================================
    For ASNs where we have BOTH a real ASPA declaration and an inferred upstream set:
      ASNs comparable (both declared and inferred data exist): 4,157
      Exact match (Jaccard = 1.0):    1,991 (47.9%)
      Mean Jaccard overlap:           0.735
      Median Jaccard overlap:         0.800

      Biggest mismatches (declared vs inferred providers disagree most):
        AS272111 | DATA ONLINE PERU S.A.C.             | Jaccard 0.00 | declared=[272106, 272112, 273067] inferred=[12252]
        AS269288 | DW SOLUTIONS SERVICOS DE TELECOMUNI | Jaccard 0.00 | declared=[52873, 61618] inferred=[52872]
        AS40544  | ParadoxNetworks, Inc                | Jaccard 0.00 | declared=[52025] inferred=[400304]
        AS150697 | S N FIBER                           | Jaccard 0.00 | declared=[136969] inferred=[139088, 139820]
        AS18025  | Bhutan Telecom Ltd                  | Jaccard 0.00 | declared=[18024] inferred=[17660]
        AS136809 | FAST ZONE IT                        | Jaccard 0.00 | declared=[17644, 150142] inferred=[62610, 63199, 401322]
        AS141733 | Legion Telecom Pty Ltd              | Jaccard 0.00 | declared=[2764] inferred=[141457]
        AS23930  | VITRO INC.                          | Jaccard 0.00 | declared=[1299, 3491, 4635, 4637, 4779, 6648, 7707, 9299, 15169, 15412, 17639, 18187, 18392, 23942, 24095, 24115, 55821, 59360, 135607] inferred=[7629]
        AS140995 | The 1 Web Solution                  | Jaccard 0.00 | declared=[58689] inferred=[137491]
        AS133908 | Kal Cables Private Limited          | Jaccard 0.00 | declared=[134034] inferred=[18002]

    ====================================================================================================
     4. REAL ADOPTERS BY RIR
    ====================================================================================================
      ripencc    | 2,326 adopters
      arin       |   955 adopters
      apnic      |   938 adopters
      lacnic     |   418 adopters
      afrinic    |     4 adopters

    ====================================================================================================
     TOP 15 REAL ASPA ADOPTERS BY CONE SIZE
    ====================================================================================================
    ASN      | Country         | Cone     | Verdict              | Name
    ----------------------------------------------------------------------------------------------------
    AS174    | United States   | 75,481   | CORE: ACTIVE PROTECT | Cogent Communications, LLC
    AS7018   | United States   | 73,378   | REGRESSED            | AT&T Enterprises, LLC
    AS1299   | United States   | 73,068   | CORE: ACTIVE PROTECT | Arelion (fka. Telia Carrier)
    AS3257   | United States   | 72,477   | CORE: ACTIVE PROTECT | GTT Communications Inc.
    AS6762   | Italy           | 71,498   | CORE: ACTIVE PROTECT | Telecom Italia Sparkle (Seabone)
    AS3320   | Germany         | 71,448   | CORE: ACTIVE PROTECT | Deutsche Telekom AG
    AS6830   | Netherlands     | 71,369   | CORE: ACTIVE PROTECT | Liberty Global Europe Holding B.V.
    AS33891  | Germany         | 45,693   | ACTIVE LOCAL ROV     | Core-Backbone GmbH
    AS34019  | France          | 32,324   | ACTIVE LOCAL ROV     | Hivane Association
    AS12779  | Italy           | 27,770   | ACTIVE LOCAL ROV     | IT.Gate S.p.A.
    AS25091  | Russian Federat | 14,929   | PASSIVE (Clean Pipe) | IP-Max SA
    AS212024 | Germany         | 12,055   | PASSIVE (Clean Pipe) | Marc Schmitt
    AS56662  | Poland          | 11,741   | PARTIAL: VULNERABLE  | Marcin Gondek
    AS49673  | Russian Federat | 9,436    | PARTIAL: VULNERABLE  | Truenetwork LLC
    AS204092 | Netherlands     | 8,905    | ACTIVE LOCAL ROV     | Association GRIFON

    [+] Full cross-reference saved to aspa_real_vs_model.csv
