    [*] Loading rov_audit_v22_final.csv...
        - Loading Cones from final_as_rank.csv... OK (88136 ASNs)
        - Loading Graph from data/downstream_graph.json... OK
    [!] 58 IXP phantom networks excluded (< 5% captive customers). Re-run build_topology for full fix.

    ================================================================================
     HERD IMMUNITY STATUS
    ================================================================================

    [GLOBAL CORE] (The 100 largest legitimate transit networks)
      Networks Secure:      55 / 100  (55.0%)
      Traffic Protected:   72.3% (by Cone Weight)
      Progress: |████████████████████████████████████░░░░░░░░░░░░░░|

    [TRANSIT LAYER] (The 1000 largest legitimate transit networks)
      Networks Secure:     306 / 1000  (30.6%)
      Traffic Protected:   70.4% (by Cone Weight)
      Progress: |███████████████████████████████████░░░░░░░░░░░░░░░|

    ================================================================================
     THE HOLDOUTS (Top Vulnerable Transit Nets)
    ================================================================================
    ------------------------------------------------------------------------------------
    Rank  | ASN      | CC |       Cone |  Excl% | Name
    ------------------------------------------------------------------------------------
    #3    | AS6461   | US |     74,360 |    46% | Zayo Bandwidth
    #4    | AS7018   | US |     73,378 |    63% | AT&T Enterprises, LLC
    #11   | AS3491   | US |     71,655 |    20% | PCCW Global (HK) Ltd.
    #23   | AS17639  | PH |     42,967 |    62% | Converge ICT Solutions Inc.
    #27   | AS20485  | RU |     33,721 |    51% | JSC TransTeleCom
    #33   | AS3216   | RU |     26,452 |    52% | PJSC Vimpelcom
    #34   | AS50673  | NL |     25,192 |    48% | Serverius Holding B.V.
    #40   | AS50304  | GB |     14,329 |    84% | Blix Solutions AS
    #41   | AS1836   | CH |     13,561 |    82% | green.ch AG
    #43   | AS12389  | RU |     11,830 |    57% | PJSC Rostelecom
    #49   | AS38001  | SG |      7,820 |    62% | NewMedia Express Pte. Ltd.
    #50   | AS9498   | IN |      7,562 |    62% | Bharti Airtel Ltd.
    #54   | AS8966   | US |      6,453 |    10% | Etisalat (E&)
    #57   | AS52468  | BR |      5,682 |    64% | UFINET PANAMA S.A.
    #61   | AS13030  | CH |      4,496 |    64% | Init7 (Switzerland) Ltd.
    #63   | AS8359   | RU |      3,941 |    62% | MTS PJSC
    #64   | AS7713   | ID |      3,866 |    64% | PT Telkom Indonesia Tbk
    #65   | AS22652  | CA |      3,410 |    68% | Videotron Ltee
    #66   | AS15830  | US |      3,396 |    54% | Equinix, Inc.
    #70   | AS31133  | RU |      3,006 |    49% | PJSC MegaFon
    #71   | AS42708  | SE |      2,966 |    71% | Glesys AB
    #73   | AS401753 | VG |      2,873 |   100% | BIXCE Inc
    #74   | AS4755   | IN |      2,683 |    61% | TATA Communications (formerly VSNL)
    #77   | AS9304   | HK |      2,418 |    44% | HGC Global Communications Limited
    #84   | AS53062  | BR |      1,776 |    60% | EVO DIGITAL
    ------------------------------------------------------------------------------------

    CONCLUSION:
    NO IMMUNITY. Major transit providers are still leaking routes.
