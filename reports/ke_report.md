    [*] Loading Global Audit for KE...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: KE (Kenya)
    ====================================================================================================
    Total Networks:      200
    Total Cone Gravity:  362
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):    11 ( 5.5%) -> Protects 0.8% of Traffic
    VULNERABLE NETWORKS:       162 (81.0%) -> Exposes  69.6% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        71 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict     4 ( 5.6%)   IPv6 verdict    10 (14.1%)
      VULNERABLE main verdict    60 (84.5%)   IPv6 verdict    55 (77.5%)

    ====================================================================================================
     THE KE CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS328977 | REGRESSED                      | REGRESSED                      | 186      | 0%     | Wavex Internet Service Provider LTD
    AS37061  | Unverified (Transit/Peer?)     | VULNERABLE                     | 37       | 0%     | Safaricom Limited
    AS327708 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 34       | 1%     | Airtel Rwanda Ltd
    AS9129   | VULNERABLE                     | VULNERABLE                     | 26       | 0%     | MTN Business Kenya
    AS15808  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 18       | 1%     | NTT DATA (Dimension Data)
    AS328490 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 11       | 0%     | Unwired Communications Limited
    AS36926  | VULNERABLE                     | VULNERABLE                     | 11       | 0%     | Airtel Networks Kenya Limited
    AS36866  | VULNERABLE                     | VULNERABLE                     | 8        | 0%     | Jamii Telecommunications Limited
    AS12556  | REGRESSED                      | -                              | 5        | 6%     | Internet Solutions (Kenya)
    AS37305  | REGRESSED                      | REGRESSED                      | 4        | 1%     | Frontier Optical Networks Ltd
    AS329029 | REGRESSED                      | REGRESSED                      | 3        | 1%     | Mymanga Networks
    AS36914  | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 3        | 98%    | Kenya Education Network
    AS37684  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 3        | -      | Angani Limited
    AS328858 | REGRESSED                      | REGRESSED                      | 2        | 0%     | Express Data Networks Limited
    AS33771  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 2        | 2%     | Safaricom Limited
    AS12455  | REGRESSED                      | REGRESSED                      | 2        | 1%     | Kenyan Post & Telecommunications Company
    AS328578 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 2        | 0%     | KEMNET TECHNOLOGIES LIMITED
    AS329437 | VULNERABLE                     | -                              | 2        | 0%     | VENNET SOLUTIONS LIMITED
    AS328993 | REGRESSED                      | -                              | 1        | 0%     | Click Fiber Communications Limited
    AS328482 | REGRESSED                      | -                              | 1        | 1%     | SKY TREND NETWORKS LIMITED

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to KE?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS37100  | 39         | ACTIVE LOCAL ROV               | SEACOM Limited
    #2   | AS37061  | 30         | Unverified (Transit/Peer?)     | Safaricom Limited
    #3   | AS30844  | 27         | PARTIAL: VULNERABLE (Mixed)    | Liquid Intelligent Technologies 
    #4   | AS37662  | 21         | PARTIAL: VULNERABLE (Mixed)    | West Indian Ocean Cable Company (WIOCC)
    #5   | AS15808  | 19         | PARTIAL: VULNERABLE (Mixed)    | NTT DATA (Dimension Data)
    #6   | AS6939   | 16         | ACTIVE (Atlas Verified)        | Hurricane Electric LLC
    #7   | AS9129   | 15         | VULNERABLE                     | MTN Business Kenya
    #8   | AS37271  | 13         | PARTIAL: VULNERABLE (Mixed)    | Workonline Communications(Pty) Ltd
    #9   | AS58453  | 8          | PARTIAL: VULNERABLE (Mixed)    | China Mobile International
    #10  | AS6774   | 8          | REGRESSED                      | BICS (Belgacom)
    #11  | AS16637  | 7          | REGRESSED                      | MTN SA (Bayobab)
    #12  | AS36866  | 6          | VULNERABLE                     | Jamii Telecommunications Limited
    #13  | AS36926  | 5          | VULNERABLE                     | Airtel Networks Kenya Limited
    #14  | AS329437 | 5          | VULNERABLE                     | VENNET SOLUTIONS LIMITED
    #15  | AS33771  | 4          | PARTIAL: VULNERABLE (Mixed)    | Safaricom Limited
    #16  | AS8966   | 4          | REGRESSED                      | Etisalat (E&)
    #17  | AS60171  | 4          | ACTIVE LOCAL ROV               | AFR-IX TELECOM S.A.
    #18  | AS328490 | 4          | PARTIAL: VULNERABLE (Mixed)    | Unwired Communications Limited
    #19  | AS37305  | 4          | REGRESSED                      | Frontier Optical Networks Ltd
    #20  | AS12455  | 4          | REGRESSED                      | Kenyan Post & Telecommunications Company

    ====================================================================================================
     IPv6 DIFFERENCES (KE networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS37061  | Unverified (Transit/Peer?)     | VULNERABLE                     | 1/1            | Safaricom Limited
    AS329717 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Kuramanet Ltd
    AS329693 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | ATLANTIC TECH FIBER LTD
    AS329246 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | HANIF TELECOM LIMITED
    AS328739 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | KENYA PORTS AUTHORITY
    AS328835 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Easy BroadBand Limited
    AS36915  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/2            | Echotel International Kenya Limited
