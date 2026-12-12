    [*] Loading Data for ROA Strategy Report...
        - Loading Cones from final_as_rank.csv... OK (88261 ASNs)
        - Loading Graph from data/downstream_graph.json... OK
        - Loading ASN data from packed file... OK (126,562 records)

    ===============================================================================================
    1. NOT SIGNED, BY ROV COVERAGE TYPE
    -----------------------------------------------------------------------------------------------
    ASN      | CC | Cone     | State                      | Signed%  | Name
    -----------------------------------------------------------------------------------------------
    AS33891  | DE | 45215    | NOT SIGNED (ROV LOCAL)     |   0.0%  | Core-Backbone GmbH
    AS48185  | GB | 29099    | NOT SIGNED (ROV PARTIAL)   |   0.0%  | team.blue NV
    AS29632  | DE | 28470    | NOT SIGNED (ROV UPSTREAM)  |   0.0%  | Netassist International EOOD
    AS56662  | PL | 11623    | NOT SIGNED (ROV PARTIAL)   |   0.0%  | Marcin Gondek
    AS16735  | BR | 2259     | NOT SIGNED (ROV LOCAL)     |   0.0%  | Algar Telecom
    AS1031   | BR | 1257     | NOT SIGNED (ROV PARTIAL)   |   0.0%  | PEER 1031 LLC
    AS35598  | RU | 1112     | NOT SIGNED (ROV PARTIAL)   |   0.0%  | INETCOM CARRIER LLC
    AS41051  | CH | 944      | NOT SIGNED (ROV UPSTREAM)  |   0.0%  | Default Gateway GmbH
    AS4635   | HK | 771      | NOT SIGNED (ROV PARTIAL)   |   0.0%  | HKIX Route Servers
    AS62255  | RU | 754      | NOT SIGNED (ROV PARTIAL)   |   0.0%  | BiMajLink d.o.o.
    AS205794 | CN | 343      | NOT SIGNED (ROV PARTIAL)   |   0.0%  | JINZE YANG
    AS3204   | EE | 279      | NOT SIGNED (ROV UPSTREAM)  |   0.0%  | xTom OU
    AS62081  | PL | 275      | NOT SIGNED (ROV UPSTREAM)  |   0.0%  | Stowarzyszenie e-Poludnie
    AS11664  | AR | 205      | NOT SIGNED (ROV LOCAL)     |   0.0%  | Techtel LMDS Comunicaciones Interactivas S.A.
    AS8732   | RU | 193      | NOT SIGNED (ROV PARTIAL)   |   0.0%  | JSC Comcor

    ===============================================================================================
    2. SIGNED (NO ROV)
    -----------------------------------------------------------------------------------------------
    ASN      | CC | Cone     | Signed%  | Name
    -----------------------------------------------------------------------------------------------
    AS6461   | US | 74405    | 100.0%  | Zayo Bandwidth
    AS2914   | US | 72323    | 100.0%  | NTT America, Inc.
    AS17639  | PH | 43042    |  97.3%  | Converge ICT Solutions Inc.
    AS1836   | CH | 13597    |  99.9%  | green.ch AG
    AS12389  | RU | 11753    |  99.1%  | PJSC Rostelecom
    AS38001  | SG | 7774     | 100.0%  | NewMedia Express Pte. Ltd.
    AS15830  | US | 2912     | 100.0%  | Equinix, Inc.
    AS42708  | SE | 2866     | 100.0%  | Glesys AB
    AS401753 | VG | 2648     | 100.0%  | BIXCE Inc
    AS4755   | IN | 2642     | 100.0%  | TATA Communications (formerly VSNL)
    AS14840  | BR | 2093     | 100.0%  | BR.DIGITAL 
    AS29504  | CZ | 1279     | 100.0%  | Freenet Liberec, z.s.
    AS59919  | IT | 982      | 100.0%  | Brainbox S.r.l.
    AS58717  | BD | 967      |  95.7%  | Summit Communications Ltd
    AS9930   | MY | 961      |  99.7%  | TIME dotCom Bhd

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
    AS1299   | US | 73179    | 21.70              | Arelion (fka. Telia Carrier)
    AS3356   | US | 76569    | 21.49              | Lumen (Level 3)
    AS174    | US | 75528    | 21.45              | Cogent Communications, LLC
    AS3257   | US | 72458    | 21.29              | GTT Communications Inc.
    AS6453   | US | 71924    | 21.23              | TATA Communications (America) Inc
    AS6939   | US | 71074    | 21.17              | Hurricane Electric LLC
    AS2914   | US | 72323    | 21.12              | NTT America, Inc.
    AS6762   | IT | 71454    | 21.07              | Telecom Italia Sparkle (Seabone)
    AS6461   | US | 74405    | 21.05              | Zayo Bandwidth
    AS3491   | US | 71669    | 20.95              | PCCW Global (HK) Ltd.
    AS3320   | DE | 71399    | 20.88              | Deutsche Telekom AG
    AS5511   | FR | 71333    | 20.86              | Orange S.A.
    AS12956  | US | 71658    | 20.82              | Telxius (Telefonica Global)
    AS9002   | RU | 44372    | 20.74              | RETN Limited
    AS4637   | US | 5683     | 20.67              | Telstra International Limited
    AS4755   | IN | 2642     | 20.61              | TATA Communications (formerly VSNL)
    AS8220   | US | 7187     | 20.59              | COLT
    AS16735  | BR | 2259     | 20.57              | Algar Telecom
    AS9583   | IN | 548      | 20.55              | Sify Limited
    AS7473   | US | 305      | 20.54              | Singapore Telecommunications Ltd
    AS7713   | ID | 3603     | 20.53              | PT Telkom Indonesia Tbk
    AS8966   | US | 6828     | 20.52              | Etisalat (E&)
    AS23764  | HK | 1615     | 20.48              | China Telecom Global
    AS136106 | ID | 712      | 20.48              | PT Mega Akses Persada
    AS31133  | RU | 2807     | 20.20              | PJSC MegaFon

    [+] Saved strategy to roa_strategy_weighted_v2.csv
