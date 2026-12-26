    [*] Loading Data...
        - Loading ASN data from packed file... OK (126,745 records)
        - Loading Cones from final_as_rank.csv... OK (88189 ASNs)
        - Loading Graph from data/downstream_graph.json... OK
    [*] Fetching real ASPA objects from console.rpki-client.org...
        - 4,722 ASNs have a real, published ASPA object

    ====================================================================================================
     1. REAL ASPA ADOPTION (Ground Truth, not a Model)
    ====================================================================================================
    Total audited ASNs:                     124,135
    ASNs with an inferred upstream (customers): 87,787
    ASNs with a real published ASPA object:  4,722 (3.80% of all ASNs, 5.38% of ASNs with a provider to declare)
    Average declared providers per ASPA record: 3.27 (max 252)

    ====================================================================================================
     2. MODEL vs REALITY — 'Ready-to-Sign Giants'
    ====================================================================================================
    Giants (cone > 100) with 100% ROA hygiene and 100% secure upstreams:
      Ready-to-sign giants:     66
      ...who HAVE signed ASPA:  5 (7.6%)
      ...who HAVEN'T yet:       61 (92.4%)

      Top 10 ready-but-unsigned (by cone, actionable outreach targets):
        AS6939   | cone 71,485  | Hurricane Electric LLC
        AS9002   | cone 44,242  | RETN Limited
        AS48362  | cone 33,375  | Stadtwerke Feldkirch
        AS50304  | cone 15,029  | Blix Solutions AS
        AS56655  | cone 12,741  | Gigahost AS
        AS12389  | cone 11,847  | PJSC Rostelecom
        AS31500  | cone 5,594   | Global Network Management Inc
        AS13030  | cone 4,592   | Init7 (Switzerland) Ltd.
        AS38255  | cone 4,086   | China Education and Research Network (CERNET)
        AS57304  | cone 1,377   | RETN Russia

    ====================================================================================================
     3. TOPOLOGY VALIDATION — Declared ASPA Providers vs Our Inferred Upstreams
    ====================================================================================================
    For ASNs where we have BOTH a real ASPA declaration and an inferred upstream set:
      ASNs comparable (both declared and inferred data exist): 4,226
      Exact match (Jaccard = 1.0):    2,021 (47.8%)
      Mean Jaccard overlap:           0.735
      Median Jaccard overlap:         0.800

      Biggest mismatches (declared vs inferred providers disagree most):
        AS272111 | DATA ONLINE PERU S.A.C.             | Jaccard 0.00 | declared=[272106, 272112, 273067] inferred=[12252]
        AS269288 | DW SOLUTIONS SERVICOS DE TELECOMUNI | Jaccard 0.00 | declared=[52873, 61618] inferred=[52872]
        AS150697 | S N FIBER                           | Jaccard 0.00 | declared=[136969] inferred=[139088, 139820]
        AS23930  | VITRO INC.                          | Jaccard 0.00 | declared=[1299, 3491, 4635, 4637, 4779, 6648, 7707, 9299, 15169, 15412, 17639, 18187, 18392, 23942, 24095, 24115, 55821, 59360, 135607] inferred=[7629]
        AS141733 | Legion Telecom Pty Ltd              | Jaccard 0.00 | declared=[2764] inferred=[141457]
        AS140995 | The 1 Web Solution                  | Jaccard 0.00 | declared=[58689] inferred=[137491]
        AS18025  | Bhutan Telecom Ltd                  | Jaccard 0.00 | declared=[18024] inferred=[17660]
        AS136809 | FAST ZONE IT                        | Jaccard 0.00 | declared=[17644, 150142] inferred=[62610, 63199, 401322]
        AS133908 | Kal Cables Private Limited          | Jaccard 0.00 | declared=[134034] inferred=[18002]
        AS134382 | M/S Legenda IT                      | Jaccard 0.00 | declared=[10075] inferred=[58945]

    ====================================================================================================
     4. REAL ADOPTERS BY RIR
    ====================================================================================================
      ripencc    | 2,372 adopters
      apnic      |   973 adopters
      arin       |   934 adopters
      lacnic     |   437 adopters
      afrinic    |     3 adopters

    ====================================================================================================
     TOP 15 REAL ASPA ADOPTERS BY CONE SIZE
    ====================================================================================================
    ASN      | Country         | Cone     | Verdict              | Name
    ----------------------------------------------------------------------------------------------------
    AS174    | United States   | 75,575   | INCONSISTENT         | Cogent Communications, LLC
    AS7018   | United States   | 73,476   | REGRESSED            | AT&T Enterprises, LLC
    AS1299   | Sweden          | 73,203   | CORE: ACTIVE PROTECT | Arelion (fka. Telia Carrier)
    AS3257   | United States   | 72,570   | CORE: ACTIVE PROTECT | GTT Communications Inc.
    AS6762   | Italy           | 71,784   | CORE: ACTIVE PROTECT | Telecom Italia Sparkle (Seabone)
    AS3320   | Germany         | 71,733   | CORE: ACTIVE PROTECT | Deutsche Telekom AG
    AS6830   | Netherlands     | 71,652   | CORE: ACTIVE PROTECT | Liberty Global Europe Holding B.V.
    AS33891  | Germany         | 45,116   | ACTIVE LOCAL ROV     | Core-Backbone GmbH
    AS34019  | France          | 37,236   | Unverified (Transit/ | Hivane Association
    AS12779  | Italy           | 27,813   | ACTIVE LOCAL ROV     | IT.Gate S.p.A.
    AS25091  | Switzerland     | 14,548   | PARTIAL: VULNERABLE  | IP-Max SA
    AS56662  | Poland          | 11,274   | PARTIAL: VULNERABLE  | Marcin Gondek
    AS49673  | Russian Federat | 9,173    | PARTIAL: VULNERABLE  | Truenetwork LLC
    AS208972 | Türkiye         | 9,155    | REGRESSED            | GIBIRNet Iletisim
    AS204092 | France          | 8,936    | ACTIVE LOCAL ROV     | Association GRIFON

    [+] Full cross-reference saved to aspa_real_vs_model.csv

Network names and tags: [bgp.tools](https://bgp.tools).
