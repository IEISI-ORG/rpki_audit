    [*] Loading Data for ROA Strategy Report...
        - Loading Cones from final_as_rank.csv... OK (88189 ASNs)
        - Loading Graph from data/downstream_graph.json... OK
        - Loading ASN data from packed file... OK (126,745 records)

    ===============================================================================================
    1. NOT SIGNED, BY ROV COVERAGE TYPE
    -----------------------------------------------------------------------------------------------
    ASN      | CC | Cone     | State                      | Signed%  | Name
    -----------------------------------------------------------------------------------------------
    AS33891  | DE | 45116    | NOT SIGNED (ROV LOCAL)     |   0.0%  | Core-Backbone GmbH
    AS48185  | BE | 28780    | NOT SIGNED (ROV PARTIAL)   |   0.0%  | team.blue NV
    AS29632  | BG | 28642    | NOT SIGNED (ROV UPSTREAM)  |   0.0%  | Netassist International EOOD
    AS56662  | PL | 11274    | NOT SIGNED (ROV PARTIAL)   |   0.0%  | Marcin Gondek
    AS16735  | BR | 2262     | NOT SIGNED (ROV LOCAL)     |   0.0%  | Algar Telecom
    AS41051  | CH | 1121     | NOT SIGNED (ROV UPSTREAM)  |   0.0%  | Default Gateway GmbH
    AS35598  | RU | 996      | NOT SIGNED (ROV PARTIAL)   |   0.0%  | INETCOM CARRIER LLC
    AS62255  | SI | 738      | NOT SIGNED (ROV PARTIAL)   |   0.0%  | BiMajLink d.o.o.
    AS205794 | CN | 340      | NOT SIGNED (ROV PARTIAL)   |   0.0%  | JINZE YANG
    AS3204   | EE | 297      | NOT SIGNED (ROV PARTIAL)   |   0.0%  | xTom OU
    AS62081  | PL | 274      | NOT SIGNED (ROV PARTIAL)   |   0.0%  | Stowarzyszenie e-Poludnie
    AS8732   | RU | 211      | NOT SIGNED (ROV PARTIAL)   |   0.0%  | JSC Comcor
    AS31242  | PL | 89       | NOT SIGNED (ROV PARTIAL)   |   0.0%  | P4 Sp. z o.o.
    AS52554  | BR | 85       | NOT SIGNED (ROV PARTIAL)   |   0.0%  | Rede MegasNet Telecomunicações
    AS703    | US | 79       | NOT SIGNED (ROV PARTIAL)   |   0.0%  | Verizon Business - APAC

    ===============================================================================================
    2. SIGNED (NO ROV)
    -----------------------------------------------------------------------------------------------
    ASN      | CC | Cone     | Signed%  | Name
    -----------------------------------------------------------------------------------------------
    AS174    | US | 75575    | 100.0%  | Cogent Communications, LLC
    AS6461   | US | 74382    | 100.0%  | Zayo Bandwidth
    AS6453   | US | 71996    | 100.0%  | TATA Communications (America) Inc
    AS17639  | PH | 42565    |  97.3%  | Converge ICT Solutions Inc.
    AS204457 | TR | 41345    | 100.0%  | Atlantis Telekomunikasyon Bilisim Hizmetleri 
    AS1836   | CH | 13748    |  99.9%  | green.ch AG
    AS12389  | RU | 11847    |  99.1%  | PJSC Rostelecom
    AS208972 | TR | 9155     | 100.0%  | GIBIRNet Iletisim
    AS38001  | SG | 7454     | 100.0%  | NewMedia Express Pte. Ltd.
    AS13030  | CH | 4592     |  95.9%  | Init7 (Switzerland) Ltd.
    AS15830  | NL | 3181     | 100.0%  | Equinix, Inc.
    AS42708  | SE | 2976     | 100.0%  | Glesys AB
    AS401753 | VG | 2744     | 100.0%  | BIXCE Inc
    AS4755   | IN | 2693     | 100.0%  | TATA Communications (formerly VSNL)
    AS9304   | HK | 2418     | 100.0%  | HGC Global Communications Limited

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
    AS1299   | SE | 73203    | 21.68              | Arelion (fka. Telia Carrier)
    AS3356   | US | 76626    | 21.51              | Lumen (Level 3)
    AS174    | US | 75575    | 21.41              | Cogent Communications, LLC
    AS3257   | US | 72570    | 21.31              | GTT Communications Inc.
    AS6939   | US | 71485    | 21.30              | Hurricane Electric LLC
    AS6453   | US | 71996    | 21.20              | TATA Communications (America) Inc
    AS6762   | IT | 71784    | 21.13              | Telecom Italia Sparkle (Seabone)
    AS2914   | US | 72369    | 21.12              | NTT America, Inc.
    AS3491   | HK | 71916    | 21.01              | PCCW Global (HK) Ltd.
    AS5511   | FR | 71794    | 20.99              | Orange S.A.
    AS3320   | DE | 71733    | 20.98              | Deutsche Telekom AG
    AS12956  | ES | 71771    | 20.94              | Telxius (Telefonica Global)
    AS9002   | GB | 44242    | 20.90              | RETN Limited
    AS6461   | US | 74382    | 20.79              | Zayo Bandwidth
    AS7713   | ID | 4242     | 20.75              | PT Telkom Indonesia Tbk
    AS8966   | AE | 6993     | 20.74              | Etisalat (E&)
    AS23764  | HK | 2180     | 20.74              | China Telecom Global
    AS701    | US | 72629    | 20.44              | Verizon Business
    AS4637   | HK | 5574     | 20.35              | Telstra International Limited
    AS12389  | RU | 11847    | 20.26              | PJSC Rostelecom
    AS22356  | BR | 87       | 20.20              | Durand do Brasil Ltda
    AS3216   | RU | 27989    | 20.19              | PJSC Vimpelcom
    AS3741   | ZA | 93       | 20.19              | Dimension Data
    AS4755   | IN | 2693     | 20.16              | TATA Communications (formerly VSNL)
    AS4230   | BR | 956      | 20.11              | Claro (Embratel)

    [+] Saved strategy to roa_strategy_weighted_v2.csv

Network names and tags: [bgp.tools](https://bgp.tools).
