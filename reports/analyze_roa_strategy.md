    [*] Loading Data for ROA Strategy Report...
        - Loading Cones from final_as_rank.csv... OK (88136 ASNs)
        - Loading Graph from data/downstream_graph.json... OK
        - Loading ASN data from packed file... OK (126,685 records)

    ===============================================================================================
    1. NOT SIGNED, BY ROV COVERAGE TYPE
    -----------------------------------------------------------------------------------------------
    ASN      | CC | Cone     | State                      | Signed%  | Name
    -----------------------------------------------------------------------------------------------
    AS33891  | DE | 45693    | NOT SIGNED (ROV LOCAL)     |   0.0%  | Core-Backbone GmbH
    AS48185  | GB | 29270    | NOT SIGNED (ROV PARTIAL)   |   0.0%  | team.blue NV
    AS29632  | DE | 28628    | NOT SIGNED (ROV UPSTREAM)  |   0.0%  | Netassist International EOOD
    AS56662  | PL | 11741    | NOT SIGNED (ROV PARTIAL)   |   0.0%  | Marcin Gondek
    AS16735  | BR | 2382     | NOT SIGNED (ROV LOCAL)     |   0.0%  | Algar Telecom
    AS1031   | BR | 1021     | NOT SIGNED (ROV PARTIAL)   |   0.0%  | PEER 1031 LLC
    AS35598  | RU | 984      | NOT SIGNED (ROV PARTIAL)   |   0.0%  | INETCOM CARRIER LLC
    AS41051  | CH | 946      | NOT SIGNED (ROV UPSTREAM)  |   0.0%  | Default Gateway GmbH
    AS62255  | RU | 760      | NOT SIGNED (ROV PARTIAL)   |   0.0%  | BiMajLink d.o.o.
    AS205794 | CN | 348      | NOT SIGNED (ROV PARTIAL)   |   0.0%  | JINZE YANG
    AS62081  | PL | 272      | NOT SIGNED (ROV UPSTREAM)  |   0.0%  | Stowarzyszenie e-Poludnie
    AS3204   | EE | 259      | NOT SIGNED (ROV UPSTREAM)  |   0.0%  | xTom OU
    AS8732   | RU | 191      | NOT SIGNED (ROV PARTIAL)   |   0.0%  | JSC Comcor
    AS31242  | PL | 89       | NOT SIGNED (ROV UPSTREAM)  |   0.0%  | P4 Sp. z o.o.
    AS52554  | BR | 85       | NOT SIGNED (ROV PARTIAL)   |   0.0%  | Rede MegasNet Telecomunicações

    ===============================================================================================
    2. SIGNED (NO ROV)
    -----------------------------------------------------------------------------------------------
    ASN      | CC | Cone     | Signed%  | Name
    -----------------------------------------------------------------------------------------------
    AS6461   | US | 74360    | 100.0%  | Zayo Bandwidth
    AS3491   | US | 71655    | 100.0%  | PCCW Global (HK) Ltd.
    AS17639  | PH | 42967    |  97.3%  | Converge ICT Solutions Inc.
    AS50304  | GB | 14329    | 100.0%  | Blix Solutions AS
    AS1836   | CH | 13561    |  99.9%  | green.ch AG
    AS12389  | RU | 11830    |  99.1%  | PJSC Rostelecom
    AS38001  | SG | 7820     | 100.0%  | NewMedia Express Pte. Ltd.
    AS52468  | BR | 5682     | 100.0%  | UFINET PANAMA S.A.
    AS13030  | CH | 4496     |  95.9%  | Init7 (Switzerland) Ltd.
    AS15830  | US | 3396     | 100.0%  | Equinix, Inc.
    AS31133  | RU | 3006     |  99.8%  | PJSC MegaFon
    AS42708  | SE | 2966     | 100.0%  | Glesys AB
    AS401753 | VG | 2873     | 100.0%  | BIXCE Inc
    AS4755   | IN | 2683     | 100.0%  | TATA Communications (formerly VSNL)
    AS9304   | HK | 2418     |  96.5%  | HGC Global Communications Limited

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
    AS1299   | US | 73068    | 21.69              | Arelion (fka. Telia Carrier)
    AS3356   | US | 76532    | 21.52              | Lumen (Level 3)
    AS174    | US | 75481    | 21.41              | Cogent Communications, LLC
    AS6939   | US | 71128    | 21.32              | Hurricane Electric LLC
    AS3257   | US | 72477    | 21.31              | GTT Communications Inc.
    AS6453   | US | 71912    | 21.20              | TATA Communications (America) Inc
    AS6762   | IT | 71498    | 21.13              | Telecom Italia Sparkle (Seabone)
    AS2914   | US | 72286    | 21.10              | NTT America, Inc.
    AS3491   | US | 71655    | 21.00              | PCCW Global (HK) Ltd.
    AS3320   | DE | 71448    | 20.99              | Deutsche Telekom AG
    AS5511   | FR | 71384    | 20.99              | Orange S.A.
    AS12956  | US | 71676    | 20.93              | Telxius (Telefonica Global)
    AS9002   | RU | 43913    | 20.93              | RETN Limited
    AS6461   | US | 74360    | 20.80              | Zayo Bandwidth
    AS7713   | ID | 3866     | 20.76              | PT Telkom Indonesia Tbk
    AS8966   | US | 6453     | 20.75              | Etisalat (E&)
    AS23764  | HK | 1603     | 20.75              | China Telecom Global
    AS701    | US | 72539    | 20.44              | Verizon Business
    AS4637   | US | 5674     | 20.33              | Telstra International Limited
    AS22356  | DE | 98       | 20.21              | Durand do Brasil Ltda
    AS12389  | RU | 11830    | 20.19              | PJSC Rostelecom
    AS4755   | IN | 2683     | 20.13              | TATA Communications (formerly VSNL)
    AS3216   | RU | 26452    | 20.12              | PJSC Vimpelcom
    AS4230   | BR | 990      | 20.11              | Claro (Embratel)
    AS37468  | BR | 840      | 20.08              | Angola Cables

    [+] Saved strategy to roa_strategy_weighted_v2.csv
