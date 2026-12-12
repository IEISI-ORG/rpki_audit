    [*] Loading rov_audit_v22_final.csv...
        - Loading Cones from final_as_rank.csv... OK (88261 ASNs)
        - Loading Graph from data/downstream_graph.json... OK
    [!] 59 IXP phantom networks excluded (< 5% captive customers). Re-run build_topology for full fix.

    ================================================================================
     HERD IMMUNITY STATUS
    ================================================================================

    [GLOBAL CORE] (The 100 largest legitimate transit networks)
      Networks Secure:      55 / 100  (55.0%)
      Traffic Protected:   70.9% (by Cone Weight)
      Progress: |███████████████████████████████████░░░░░░░░░░░░░░░|

    [TRANSIT LAYER] (The 1000 largest legitimate transit networks)
      Networks Secure:     299 / 1000  (29.9%)
      Traffic Protected:   69.0% (by Cone Weight)
      Progress: |██████████████████████████████████░░░░░░░░░░░░░░░░|

    ================================================================================
     THE HOLDOUTS (Top Vulnerable Transit Nets)
    ================================================================================
    ------------------------------------------------------------------------------------
    Rank  | ASN      | CC |       Cone |  Excl% | Name
    ------------------------------------------------------------------------------------
    #3    | AS6461   | US |     74,405 |    46% | Zayo Bandwidth
    #4    | AS7018   | US |     73,352 |    63% | AT&T Enterprises, LLC
    #8    | AS2914   | US |     72,323 |    28% | NTT America, Inc.
    #23   | AS17639  | PH |     43,042 |    62% | Converge ICT Solutions Inc.
    #25   | AS20485  | RU |     34,465 |    51% | JSC TransTeleCom
    #33   | AS3216   | RU |     25,453 |    51% | PJSC Vimpelcom
    #34   | AS50673  | NL |     23,909 |    48% | Serverius Holding B.V.
    #41   | AS1836   | CH |     13,597 |    82% | green.ch AG
    #43   | AS12389  | RU |     11,753 |    57% | PJSC Rostelecom
    #49   | AS38001  | SG |      7,774 |    67% | NewMedia Express Pte. Ltd.
    #50   | AS9498   | IN |      7,426 |    62% | Bharti Airtel Ltd.
    #53   | AS8966   | US |      6,828 |    10% | Etisalat (E&)
    #55   | AS6696   | NL |      5,898 |    77% | VERIXI SA
    #60   | AS13030  | CH |      4,780 |    64% | Init7 (Switzerland) Ltd.
    #64   | AS7713   | ID |      3,603 |    65% | PT Telkom Indonesia Tbk
    #65   | AS22652  | CA |      3,353 |    69% | Videotron Ltee
    #68   | AS15830  | US |      2,912 |    54% | Equinix, Inc.
    #71   | AS42708  | SE |      2,866 |    71% | Glesys AB
    #73   | AS401753 | VG |      2,648 |   100% | BIXCE Inc
    #74   | AS4755   | IN |      2,642 |    60% | TATA Communications (formerly VSNL)
    #81   | AS14840  | BR |      2,093 |    50% | BR.DIGITAL 
    #86   | AS53062  | BR |      1,762 |    61% | ACESSOLINE TELECOMUNICACOES LTDA
    #90   | AS201054 | PL |      1,376 |    33% | Stowarzyszenie e-Poludnie
    #92   | AS4766   | KR |      1,313 |    77% | Korea Telecom
    #95   | AS46887  | US |      1,179 |    66% | Zayo (fka. Crown Castle)
    ------------------------------------------------------------------------------------

    CONCLUSION:
    CLOSE TO IMMUNITY. The Core is mostly safe, but key giants remain.
