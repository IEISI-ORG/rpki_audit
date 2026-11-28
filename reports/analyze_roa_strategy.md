    [*] Loading Data for ROA Strategy Report...
        - Loading Cones from final_as_rank.csv... OK (88157 ASNs)
        - Loading Graph from data/downstream_graph.json... OK
        - Loading ASN data from packed file... OK (126,242 records)

    ===============================================================================================
    1. NOT SIGNED, BY ROV COVERAGE TYPE
    -----------------------------------------------------------------------------------------------
    ASN      | CC | Cone     | State                      | Signed%  | Name
    -----------------------------------------------------------------------------------------------
    AS33891  | DE | 46454    | NOT SIGNED (ROV LOCAL)     |   0.0%  | Core-Backbone GmbH
    AS48185  | BE | 29791    | NOT SIGNED (ROV PARTIAL)   |   0.0%  | team.blue NV
    AS29632  | DE | 28968    | NOT SIGNED (ROV UPSTREAM)  |   0.0%  | Netassist International EOOD
    AS56662  | PL | 12838    | NOT SIGNED (ROV PARTIAL)   |   0.0%  | Marcin Gondek
    AS16735  | BR | 2093     | NOT SIGNED (ROV LOCAL)     |   0.0%  | Algar Telecom
    AS1031   | US | 1377     | NOT SIGNED (ROV PARTIAL)   |   0.0%  | PEER 1031 LLC
    AS35598  | RU | 1041     | NOT SIGNED (ROV PARTIAL)   |   0.0%  | INETCOM CARRIER LLC
    AS62255  | SI | 701      | NOT SIGNED (ROV PARTIAL)   |   0.0%  | BiMajLink d.o.o.
    AS10429  | BR | 464      | NOT SIGNED (ROV UPSTREAM)  |   0.0%  | Vivo (Telefônica Brasil)
    AS205794 | CN | 356      | NOT SIGNED (ROV PARTIAL)   |   0.0%  | JINZE YANG
    AS3204   | EE | 326      | NOT SIGNED (ROV PARTIAL)   |   0.0%  | xTom OU
    AS62081  | PL | 276      | NOT SIGNED (ROV UPSTREAM)  |   0.0%  | Stowarzyszenie e-Poludnie
    AS263009 | BR | 249      | NOT SIGNED (ROV PARTIAL)   |   0.0%  | FORTE TELECOM LTDA.
    AS11664  | AR | 202      | NOT SIGNED (ROV LOCAL)     |   0.0%  | Techtel LMDS Comunicaciones Interactivas S.A.
    AS8732   | RU | 190      | NOT SIGNED (ROV PARTIAL)   |   0.0%  | JSC Comcor

    ===============================================================================================
    2. SIGNED (NO ROV)
    -----------------------------------------------------------------------------------------------
    ASN      | CC | Cone     | Signed%  | Name
    -----------------------------------------------------------------------------------------------
    AS6461   | US | 74214    | 100.0%  | Zayo Bandwidth
    AS3491   | HK | 71514    | 100.0%  | PCCW Global (HK) Ltd.
    AS9002   | GB | 44814    | 100.0%  | RETN Limited
    AS17639  | PH | 42418    |  97.3%  | Converge ICT Solutions Inc.
    AS204457 | TR | 41608    | 100.0%  | Atlantis Telekomunikasyon Bilisim Hizmetleri 
    AS1836   | CH | 13899    |  99.9%  | green.ch AG
    AS212024 | FR | 12170    | 100.0%  | Marc Schmitt
    AS12389  | RU | 12015    |  99.1%  | PJSC Rostelecom
    AS15830  | NL | 3345     | 100.0%  | Equinix, Inc.
    AS401753 | VG | 2788     | 100.0%  | BIXCE Inc
    AS14840  | BR | 1993     | 100.0%  | BR.DIGITAL 
    AS53062  | BR | 1751     |  97.2%  | ACESSOLINE TELECOMUNICACOES LTDA
    AS57304  | RU | 1389     | 100.0%  | RETN Russia
    AS29504  | CZ | 1328     | 100.0%  | Freenet Liberec, z.s.
    AS58717  | BD | 1153     | 100.0%  | Summit Communications Ltd

    ===============================================================================================
    3. WEIGHTED OUTREACH TARGETS
       Metric = log(Signing Opportunity,2)
       Signing Opportunity = sum over downstream customers of (100 - signed_pct) —
       partial credit, not a binary unsigned/signed cutoff: a 0%-signed customer
       contributes 100, a 95%-signed customer contributes only 5. Shown as log10
       to read as an ordinal scale rather than a raw magnitude.
    -----------------------------------------------------------------------------------------------
    ASN      | CC | Cone     | Opportunity        | Name
    -----------------------------------------------------------------------------------------------
    AS1299   | SE | 72949    | 21.70              | Arelion (fka. Telia Carrier)
    AS3356   | US | 76469    | 21.50              | Lumen (Level 3)
    AS174    | US | 75399    | 21.46              | Cogent Communications, LLC
    AS3257   | US | 72356    | 21.29              | GTT Communications Inc.
    AS6453   | US | 71851    | 21.29              | TATA Communications (America) Inc
    AS6939   | US | 71140    | 21.19              | Hurricane Electric LLC
    AS2914   | US | 72399    | 21.13              | NTT America, Inc.
    AS6762   | IT | 71345    | 21.10              | Telecom Italia Sparkle (Seabone)
    AS6461   | US | 74214    | 21.07              | Zayo Bandwidth
    AS3491   | HK | 71514    | 20.97              | PCCW Global (HK) Ltd.
    AS3320   | DE | 71321    | 20.90              | Deutsche Telekom AG
    AS12956  | ES | 71622    | 20.89              | Telxius (Telefonica Global)
    AS5511   | FR | 71433    | 20.87              | Orange S.A.
    AS9002   | GB | 44814    | 20.77              | RETN Limited
    AS22356  | BR | 84       | 20.77              | Durand do Brasil Ltda
    AS16735  | BR | 2093     | 20.73              | Algar Telecom
    AS701    | US | 72420    | 20.70              | Verizon Business
    AS4637   | HK | 5438     | 20.69              | Telstra International Limited
    AS4755   | IN | 2595     | 20.64              | TATA Communications (formerly VSNL)
    AS33891  | DE | 46454    | 20.62              | Core-Backbone GmbH
    AS8220   | GB | 7179     | 20.61              | COLT
    AS9498   | IN | 7750     | 20.59              | Bharti Airtel Ltd.
    AS9583   | IN | 604      | 20.57              | Sify Limited
    AS7713   | ID | 3497     | 20.56              | PT Telkom Indonesia Tbk
    AS7473   | SG | 334      | 20.56              | Singapore Telecommunications Ltd

    [+] Saved strategy to roa_strategy_weighted_v2.csv
