    [*] Loading rov_audit_v22_final.csv...
        - Loading Cones from final_as_rank.csv... OK (88157 ASNs)
        - Loading Graph from data/downstream_graph.json... OK
    [!] 57 IXP phantom networks excluded (< 5% captive customers). Re-run build_topology for full fix.

    ================================================================================
     HERD IMMUNITY STATUS
    ================================================================================

    [GLOBAL CORE] (The 100 largest legitimate transit networks)
      Networks Secure:      60 / 100  (60.0%)
      Traffic Protected:   72.7% (by Cone Weight)
      Progress: |████████████████████████████████████░░░░░░░░░░░░░░|

    [TRANSIT LAYER] (The 1000 largest legitimate transit networks)
      Networks Secure:     351 / 1000  (35.1%)
      Traffic Protected:   71.1% (by Cone Weight)
      Progress: |███████████████████████████████████░░░░░░░░░░░░░░░|

    ================================================================================
     THE HOLDOUTS (Top Vulnerable Transit Nets)
    ================================================================================
    ------------------------------------------------------------------------------------
    Rank  | ASN      | CC |       Cone |  Excl% | Name
    ------------------------------------------------------------------------------------
    #3    | AS6461   | US |     74,214 |    46% | Zayo Bandwidth
    #4    | AS7018   | US |     73,252 |    63% | AT&T Enterprises, LLC
    #11   | AS3491   | HK |     71,514 |    19% | PCCW Global (HK) Ltd.
    #21   | AS9002   | GB |     44,814 |    33% | RETN Limited
    #22   | AS17639  | PH |     42,418 |    64% | Converge ICT Solutions Inc.
    #23   | AS204457 | TR |     41,608 |    67% | Atlantis Telekomunikasyon Bilisim Hizmet
    #32   | AS3216   | RU |     25,771 |    51% | PJSC Vimpelcom
    #39   | AS1836   | CH |     13,899 |    82% | green.ch AG
    #41   | AS12389  | RU |     12,015 |    56% | PJSC Rostelecom
    #47   | AS9498   | IN |      7,750 |    62% | Bharti Airtel Ltd.
    #52   | AS8966   | AE |      6,130 |    10% | Etisalat (E&)
    #59   | AS13030  | CH |      4,760 |    63% | Init7 (Switzerland) Ltd.
    #61   | AS8359   | RU |      3,602 |    64% | MTS PJSC
    #63   | AS22652  | CA |      3,510 |    69% | Videotron Ltee
    #64   | AS7713   | ID |      3,497 |    65% | PT Telkom Indonesia Tbk
    #65   | AS15830  | NL |      3,345 |    54% | Equinix, Inc.
    #70   | AS401753 | VG |      2,788 |   100% | BIXCE Inc
    #78   | AS14840  | BR |      1,993 |    51% | BR.DIGITAL 
    #81   | AS53062  | BR |      1,751 |    61% | ACESSOLINE TELECOMUNICACOES LTDA
    #84   | AS57304  | RU |      1,389 |    27% | RETN Russia
    #88   | AS46887  | US |      1,174 |    66% | Zayo (fka. Crown Castle)
    #89   | AS58717  | BD |      1,153 |    80% | Summit Communications Ltd
    #91   | AS201054 | PL |      1,121 |    32% | Stowarzyszenie e-Poludnie
    #92   | AS9930   | MY |      1,116 |    59% | TIME dotCom Bhd
    #93   | AS59919  | IT |      1,072 |   100% | Brainbox S.r.l.
    ------------------------------------------------------------------------------------

    CONCLUSION:
    NO IMMUNITY. Major transit providers are still leaking routes.
