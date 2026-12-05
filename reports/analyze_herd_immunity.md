    [*] Loading rov_audit_v22_final.csv...
        - Loading Cones from final_as_rank.csv... OK (88082 ASNs)
        - Loading Graph from data/downstream_graph.json... OK
    [!] 58 IXP phantom networks excluded (< 5% captive customers). Re-run build_topology for full fix.

    ================================================================================
     HERD IMMUNITY STATUS
    ================================================================================

    [GLOBAL CORE] (The 100 largest legitimate transit networks)
      Networks Secure:      61 / 100  (61.0%)
      Traffic Protected:   78.1% (by Cone Weight)
      Progress: |███████████████████████████████████████░░░░░░░░░░░|

    [TRANSIT LAYER] (The 1000 largest legitimate transit networks)
      Networks Secure:     335 / 1000  (33.5%)
      Traffic Protected:   76.1% (by Cone Weight)
      Progress: |██████████████████████████████████████░░░░░░░░░░░░|

    ================================================================================
     THE HOLDOUTS (Top Vulnerable Transit Nets)
    ================================================================================
    ------------------------------------------------------------------------------------
    Rank  | ASN      | CC |       Cone |  Excl% | Name
    ------------------------------------------------------------------------------------
    #3    | AS6461   | US |     74,256 |    46% | Zayo Bandwidth
    #4    | AS7018   | US |     73,328 |    63% | AT&T Enterprises, LLC
    #23   | AS17639  | PH |     43,037 |    62% | Converge ICT Solutions Inc.
    #24   | AS204457 | TR |     41,973 |    67% | Atlantis Telekomunikasyon Bilisim Hizmet
    #28   | AS20485  | RU |     33,654 |    50% | JSC TransTeleCom
    #33   | AS3216   | RU |     26,053 |    51% | PJSC Vimpelcom
    #41   | AS1836   | CH |     13,461 |    82% | green.ch AG
    #43   | AS12389  | RU |     11,700 |    56% | PJSC Rostelecom
    #49   | AS9498   | IN |      7,641 |    62% | Bharti Airtel Ltd.
    #54   | AS38001  | SG |      6,120 |    67% | NewMedia Express Pte. Ltd.
    #55   | AS8966   | AE |      6,103 |    10% | Etisalat (E&)
    #58   | AS6696   | BE |      5,752 |    77% | VERIXI SA
    #60   | AS13030  | CH |      5,039 |    64% | Init7 (Switzerland) Ltd.
    #62   | AS8359   | RU |      4,172 |    61% | MTS PJSC
    #64   | AS7713   | ID |      3,638 |    65% | PT Telkom Indonesia Tbk
    #66   | AS22652  | CA |      3,378 |    69% | Videotron Ltee
    #68   | AS15830  | NL |      2,987 |    54% | Equinix, Inc.
    #70   | AS42708  | SE |      2,862 |    73% | Glesys AB
    #73   | AS401753 | VG |      2,756 |   100% | BIXCE Inc
    #74   | AS4755   | IN |      2,649 |    61% | TATA Communications (formerly VSNL)
    #83   | AS14840  | BR |      1,938 |    50% | BR.DIGITAL 
    #87   | AS53062  | BR |      1,741 |    62% | ACESSOLINE TELECOMUNICACOES LTDA
    #90   | AS201054 | PL |      1,437 |    32% | Stowarzyszenie e-Poludnie
    #94   | AS4766   | KR |      1,259 |    76% | Korea Telecom
    #95   | AS46887  | US |      1,179 |    66% | Zayo (fka. Crown Castle)
    ------------------------------------------------------------------------------------

    CONCLUSION:
    CLOSE TO IMMUNITY. The Core is mostly safe, but key giants remain.
