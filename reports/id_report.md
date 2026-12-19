    [*] Loading Global Audit for ID...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: ID (Indonesia)
    ====================================================================================================
    Total Networks:      4,175
    Total Cone Gravity:  11,224
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   106 ( 2.5%) -> Protects 9.2% of Traffic
    VULNERABLE NETWORKS:      2854 (68.4%) -> Exposes  73.4% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        849 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict    28 ( 3.3%)   IPv6 verdict    52 ( 6.1%)
      VULNERABLE main verdict   787 (92.7%)   IPv6 verdict   776 (91.4%)

    ====================================================================================================
     THE ID CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS7713   | REGRESSED                      | REGRESSED                      | 3866     | 0%     | PT Telkom Indonesia Tbk
    AS136106 | REGRESSED                      | REGRESSED                      | 671      | 1%     | PT Mega Akses Persada
    AS4800   | REGRESSED                      | REGRESSED                      | 638      | 1%     | PT Aplikanusa Lintasarta
    AS23947  | VOLATILE                       | VOLATILE                       | 579      | -      | PT Mora Telematika Indonesia Tbk
    AS147094 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 538      | -      | PT Mitra Visioner Pratama
    AS38158  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 396      | -      | PT Cyberindo Aditama
    AS138840 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 363      | 1%     | PT Parsaoran Global Datatrans
    AS58389  | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 255      | 3%     | PT Sumber Data Indonesia
    AS58495  | REGRESSED                      | REGRESSED                      | 236      | 0%     | PT Parsaoran Global Datatrans
    AS4787   | REGRESSED                      | REGRESSED                      | 231      | 1%     | PT Cyberindo Aditama
    AS150506 | VULNERABLE                     | PASSIVE (Clean Pipe)           | 209      | -      | PT Pusat Fiber Indonesia
    AS131111 | REGRESSED                      | REGRESSED                      | 208      | 0%     | PT Mora Telematika Indonesia Tbk
    AS7717   | VULNERABLE                     | -                              | 195      | -      | OpenIXP Route Servers
    AS133095 | REGRESSED                      | REGRESSED                      | 194      | 1%     | PT Pusat Fiber Indonesia
    AS137366 | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 181      | 0%     | PT iForte Solusi Infotek
    AS24534  | REGRESSED                      | REGRESSED                      | 157      | 0%     | PT Trans Hybrid Communication
    AS17995  | REGRESSED                      | REGRESSED                      | 143      | 1%     | PT iForte Global Internet
    AS45147  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 139      | -      | PT NAP Info Lintas Nusa
    AS4761   | REGRESSED                      | REGRESSED                      | 138      | 46%    | PT Indosat Tbk
    AS64315  | VULNERABLE                     | VULNERABLE                     | 135      | 0%     | PT Mitra Visioner Pratama

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to ID?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS7713   | 467        | REGRESSED                      | PT Telkom Indonesia Tbk
    #2   | AS55655  | 274        | REGRESSED                      | PT Sarana Insan Muda Selaras
    #3   | AS4800   | 261        | REGRESSED                      | PT Aplikanusa Lintasarta
    #4   | AS138840 | 248        | PARTIAL: VULNERABLE (Mixed)    | PT Parsaoran Global Datatrans
    #5   | AS136106 | 234        | REGRESSED                      | PT Mega Akses Persada
    #6   | AS23947  | 207        | VOLATILE                       | PT Mora Telematika Indonesia Tbk
    #7   | AS38158  | 187        | PARTIAL: VULNERABLE (Mixed)    | PT Cyberindo Aditama
    #8   | AS4761   | 139        | REGRESSED                      | PT Indosat Tbk
    #9   | AS4787   | 108        | REGRESSED                      | PT Cyberindo Aditama
    #10  | AS45296  | 99         | PROVIDER UNKNOWN (In BGP)      | PT Rabik Bangun Nusantara
    #11  | AS55685  | 98         | REGRESSED                      | PT Jala Lintas Media
    #12  | AS17995  | 90         | REGRESSED                      | PT iForte Global Internet
    #13  | AS58389  | 89         | PASSIVE (Clean Pipe)           | PT Sumber Data Indonesia
    #14  | AS58552  | 87         | STUB: VULNERABLE               | PT Multidata Rancana Prima
    #15  | AS24534  | 79         | REGRESSED                      | PT Trans Hybrid Communication
    #16  | AS134654 | 67         | PARTIAL: VULNERABLE (Mixed)    | PT Data Utama Dinamika
    #17  | AS45147  | 63         | PARTIAL: VULNERABLE (Mixed)    | PT NAP Info Lintas Nusa
    #18  | AS138128 | 58         | PARTIAL: VULNERABLE (Mixed)    | PT Solnet Indonesia
    #19  | AS137366 | 56         | PASSIVE (Clean Pipe)           | PT iForte Solusi Infotek
    #20  | AS56258  | 53         | VULNERABLE                     | PT PGAS Telekomunikasi Nusantara

    ====================================================================================================
     IPv6 DIFFERENCES (ID networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS150506 | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/1            | PT Pusat Fiber Indonesia
    AS134654 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | PT Data Utama Dinamika
    AS24198  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | PT Datakom Padma Jaya
    AS17922  | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/1            | PT Indosat Tbk
    AS56258  | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/1            | PT PGAS Telekomunikasi Nusantara
    AS38757  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | PT Indonesia Comnets Plus
    AS137367 | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/1            | PT iForte Solusi Infotek
    AS24538  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | PT Digital Satelite Indonesia
    AS140481 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | PT Tonggak Teknologi Netikom
    AS137331 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | PT Cloud Teknologi Nusantara
    AS58463  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | PT PGAS Telekomunikasi Nusantara
    AS133840 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | PT Jala Lintas Media
    AS24213  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | PT Arsen Kusuma Indonesia
    AS154523 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | PT Ali Telematika Nusantara
    AS38154  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | PT Pasifik Satelit Nusantara
    AS151404 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | 3GO TECHNOLOGY PTE. LTD.
    AS131219 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | Indosat Singapore Pte. Ltd.
    AS151000 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | PT Awan Data Indonesia
    AS133800 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | PT Biznet Gio Nusantara
    AS140442 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | PT Nusantara Teknologi Semesta
    AS139427 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | PT Lintas Persada Optika
    AS142332 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | Telnet Indonesia
    AS149400 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | PT Cyber Akses Indonesia
    AS149688 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | PT Satelit Nusantara Tiga
    AS23953  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | PT Artha Telekomindo
    AS4833   | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | PT Gaharu Sejahtera
    AS58392  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | PT Sewiwi Indonesia
    AS138070 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | PT Jejaring Mitra Persada
    AS137853 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | TELNET CO.,LTD
    AS46023  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | PT Quantum Tera Network
