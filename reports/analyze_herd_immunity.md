    [*] Loading rov_audit_v22_final.csv...
        - Loading Cones from final_as_rank.csv... OK (88189 ASNs)
        - Loading Graph from data/downstream_graph.json... OK
    [!] 59 IXP phantom networks excluded (< 5% captive customers). Re-run build_topology for full fix.

    ================================================================================
     HERD IMMUNITY STATUS
    ================================================================================

    [GLOBAL CORE] (The 100 largest legitimate transit networks)
      Networks Secure:      49 / 100  (49.0%)
      Traffic Protected:   64.2% (by Cone Weight)
      Progress: |████████████████████████████████░░░░░░░░░░░░░░░░░░|

    [TRANSIT LAYER] (The 1000 largest legitimate transit networks)
      Networks Secure:     273 / 1000  (27.3%)
      Traffic Protected:   62.5% (by Cone Weight)
      Progress: |███████████████████████████████░░░░░░░░░░░░░░░░░░░|

    ================================================================================
     THE HOLDOUTS (Top Vulnerable Transit Nets)
    ================================================================================
    ------------------------------------------------------------------------------------
    Rank  | ASN      | CC |       Cone |  Excl% | Name
    ------------------------------------------------------------------------------------
    #2    | AS174    | US |     75,575 |    49% | Cogent Communications, LLC
    #3    | AS6461   | US |     74,382 |    46% | Zayo Bandwidth
    #4    | AS7018   | US |     73,476 |    63% | AT&T Enterprises, LLC
    #9    | AS6453   | US |     71,996 |    20% | TATA Communications (America) Inc
    #23   | AS17639  | PH |     42,565 |    61% | Converge ICT Solutions Inc.
    #24   | AS204457 | TR |     41,345 |    69% | Atlantis Telekomunikasyon Bilisim Hizmet
    #27   | AS20485  | RU |     33,435 |    50% | JSC TransTeleCom
    #32   | AS3216   | RU |     27,989 |    51% | PJSC Vimpelcom
    #35   | AS50673  | NL |     24,044 |    48% | Serverius Holding B.V.
    #41   | AS1836   | CH |     13,748 |    82% | green.ch AG
    #43   | AS12389  | RU |     11,847 |    57% | PJSC Rostelecom
    #47   | AS208972 | TR |      9,155 |    56% | GIBIRNet Iletisim
    #50   | AS9498   | IN |      7,608 |    62% | Bharti Airtel Ltd.
    #51   | AS38001  | SG |      7,454 |    67% | NewMedia Express Pte. Ltd.
    #53   | AS8966   | AE |      6,993 |    10% | Etisalat (E&)
    #60   | AS6696   | BE |      5,500 |    76% | VERIXI SA
    #61   | AS13030  | CH |      4,592 |    64% | Init7 (Switzerland) Ltd.
    #62   | AS7713   | ID |      4,242 |    64% | PT Telkom Indonesia Tbk
    #65   | AS8359   | RU |      3,728 |    63% | MTS PJSC
    #66   | AS22652  | CA |      3,455 |    70% | Videotron Ltee
    #68   | AS15830  | NL |      3,181 |    54% | Equinix, Inc.
    #70   | AS42708  | SE |      2,976 |    71% | Glesys AB
    #73   | AS401753 | VG |      2,744 |   100% | BIXCE Inc
    #74   | AS4755   | IN |      2,693 |    61% | TATA Communications (formerly VSNL)
    #77   | AS9304   | HK |      2,418 |    43% | HGC Global Communications Limited
    ------------------------------------------------------------------------------------

    CONCLUSION:
    NO IMMUNITY. Major transit providers are still leaking routes.

Network names and tags: [bgp.tools](https://bgp.tools).
