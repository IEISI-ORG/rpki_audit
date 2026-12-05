    [*] Loading Data for ROA Strategy Report...
        - Loading Cones from final_as_rank.csv... OK (88082 ASNs)
        - Loading Graph from data/downstream_graph.json... OK
        - Loading ASN data from packed file... OK (126,375 records)

    ===============================================================================================
    1. NOT SIGNED, BY ROV COVERAGE TYPE
    -----------------------------------------------------------------------------------------------
    ASN      | CC | Cone     | State                      | Signed%  | Name
    -----------------------------------------------------------------------------------------------
    AS33891  | DE | 46239    | NOT SIGNED (ROV LOCAL)     |   0.0%  | Core-Backbone GmbH
    AS48185  | BE | 29059    | NOT SIGNED (ROV PARTIAL)   |   0.0%  | team.blue NV
    AS29632  | DE | 28967    | NOT SIGNED (ROV UPSTREAM)  |   0.0%  | Netassist International EOOD
    AS56662  | PL | 11578    | NOT SIGNED (ROV PARTIAL)   |   0.0%  | Marcin Gondek
    AS16735  | BR | 2224     | NOT SIGNED (ROV LOCAL)     |   0.0%  | Algar Telecom
    AS1031   | US | 1321     | NOT SIGNED (ROV PARTIAL)   |   0.0%  | PEER 1031 LLC
    AS35598  | RU | 1038     | NOT SIGNED (ROV PARTIAL)   |   0.0%  | INETCOM CARRIER LLC
    AS4635   | HK | 776      | NOT SIGNED (ROV PARTIAL)   |   0.0%  | HKIX Route Servers
    AS62255  | SI | 731      | NOT SIGNED (ROV PARTIAL)   |   0.0%  | BiMajLink d.o.o.
    AS24115  | SG | 499      | NOT SIGNED (ROV UPSTREAM)  |   0.0%  | Equinix IX
    AS205794 | CN | 345      | NOT SIGNED (ROV PARTIAL)   |   0.0%  | JINZE YANG
    AS3204   | EE | 286      | NOT SIGNED (ROV UPSTREAM)  |   0.0%  | xTom OU
    AS62081  | PL | 276      | NOT SIGNED (ROV UPSTREAM)  |   0.0%  | Stowarzyszenie e-Poludnie
    AS11664  | AR | 203      | NOT SIGNED (ROV LOCAL)     |   0.0%  | Techtel LMDS Comunicaciones Interactivas S.A.
    AS8732   | RU | 192      | NOT SIGNED (ROV PARTIAL)   |   0.0%  | JSC Comcor

    ===============================================================================================
    2. SIGNED (NO ROV)
    -----------------------------------------------------------------------------------------------
    ASN      | CC | Cone     | Signed%  | Name
    -----------------------------------------------------------------------------------------------
    AS6461   | US | 74256    | 100.0%  | Zayo Bandwidth
    AS17639  | PH | 43037    |  97.3%  | Converge ICT Solutions Inc.
    AS204457 | TR | 41973    | 100.0%  | Atlantis Telekomunikasyon Bilisim Hizmetleri 
    AS1836   | CH | 13461    |  99.9%  | green.ch AG
    AS12389  | RU | 11700    |  99.1%  | PJSC Rostelecom
    AS38001  | SG | 6120     | 100.0%  | NewMedia Express Pte. Ltd.
    AS15830  | NL | 2987     | 100.0%  | Equinix, Inc.
    AS42708  | SE | 2862     | 100.0%  | Glesys AB
    AS401753 | VG | 2756     | 100.0%  | BIXCE Inc
    AS4755   | IN | 2649     | 100.0%  | TATA Communications (formerly VSNL)
    AS14840  | BR | 1938     | 100.0%  | BR.DIGITAL 
    AS29504  | CZ | 1280     | 100.0%  | Freenet Liberec, z.s.
    AS58717  | BD | 970      |  97.8%  | Summit Communications Ltd
    AS59919  | IT | 957      | 100.0%  | Brainbox S.r.l.
    AS9930   | MY | 938      |  99.7%  | TIME dotCom Bhd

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
    AS1299   | SE | 73027    | 21.69              | Arelion (fka. Telia Carrier)
    AS3356   | US | 76494    | 21.49              | Lumen (Level 3)
    AS174    | US | 75460    | 21.45              | Cogent Communications, LLC
    AS3257   | US | 72437    | 21.29              | GTT Communications Inc.
    AS6453   | US | 71928    | 21.26              | TATA Communications (America) Inc
    AS6939   | US | 71064    | 21.19              | Hurricane Electric LLC
    AS2914   | US | 72461    | 21.11              | NTT America, Inc.
    AS6762   | IT | 71434    | 21.09              | Telecom Italia Sparkle (Seabone)
    AS6461   | US | 74256    | 21.06              | Zayo Bandwidth
    AS3491   | HK | 71606    | 20.95              | PCCW Global (HK) Ltd.
    AS3320   | DE | 71388    | 20.89              | Deutsche Telekom AG
    AS12956  | ES | 71635    | 20.86              | Telxius (Telefonica Global)
    AS5511   | FR | 71448    | 20.85              | Orange S.A.
    AS9002   | GB | 44328    | 20.80              | RETN Limited
    AS4637   | HK | 5573     | 20.72              | Telstra International Limited
    AS4755   | IN | 2649     | 20.65              | TATA Communications (formerly VSNL)
    AS16735  | BR | 2224     | 20.65              | Algar Telecom
    AS8220   | GB | 6813     | 20.63              | COLT
    AS9583   | IN | 540      | 20.59              | Sify Limited
    AS7713   | ID | 3638     | 20.58              | PT Telkom Indonesia Tbk
    AS7473   | SG | 313      | 20.58              | Singapore Telecommunications Ltd
    AS8966   | AE | 6103     | 20.57              | Etisalat (E&)
    AS23764  | HK | 1676     | 20.53              | China Telecom Global
    AS136106 | ID | 718      | 20.53              | PT Mega Akses Persada
    AS31133  | RU | 2801     | 20.19              | PJSC MegaFon

    [+] Saved strategy to roa_strategy_weighted_v2.csv
