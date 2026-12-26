    [*] Loading Global Audit for ID...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: ID (Indonesia)
    ====================================================================================================
    Total Networks:      4,192
    Total Cone Gravity:  11,625
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   102 ( 2.4%) -> Protects 4.9% of Traffic
    VULNERABLE NETWORKS:      2866 (68.4%) -> Exposes  77.4% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        850 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict    25 ( 2.9%)   IPv6 verdict    45 ( 5.3%)
      VULNERABLE main verdict   795 (93.5%)   IPv6 verdict   784 (92.2%)

    ====================================================================================================
     THE ID CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS7713   | REGRESSED                      | REGRESSED                      | 4242     | 0%     | PT Telkom Indonesia Tbk
    AS136106 | REGRESSED                      | REGRESSED                      | 686      | 0%     | PT Mega Akses Persada
    AS4800   | REGRESSED                      | REGRESSED                      | 653      | 1%     | PT Aplikanusa Lintasarta
    AS23947  | VOLATILE                       | VOLATILE                       | 564      | -      | PT Mora Telematika Indonesia Tbk
    AS147094 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 547      | -      | PT Mitra Visioner Pratama
    AS38158  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 396      | -      | PT Cyberindo Aditama
    AS138840 | VULNERABLE                     | VULNERABLE                     | 383      | 1%     | PT Parsaoran Global Datatrans
    AS58389  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 269      | 1%     | PT Sumber Data Indonesia
    AS150506 | VULNERABLE                     | PASSIVE (Clean Pipe)           | 238      | -      | PT Pusat Fiber Indonesia
    AS4787   | REGRESSED                      | REGRESSED                      | 238      | 0%     | PT Cyberindo Aditama
    AS131111 | REGRESSED                      | REGRESSED                      | 212      | 0%     | PT Mora Telematika Indonesia Tbk
    AS133095 | REGRESSED                      | REGRESSED                      | 199      | 0%     | PT Pusat Fiber Indonesia
    AS137366 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 188      | 0%     | PT iForte Solusi Infotek
    AS7717   | VULNERABLE                     | Unverified (Transit/Peer?)     | 177      | -      | OpenIXP Route Servers
    AS24534  | REGRESSED                      | REGRESSED                      | 156      | 0%     | PT Trans Hybrid Communication
    AS17995  | REGRESSED                      | REGRESSED                      | 145      | 1%     | PT iForte Global Internet
    AS64315  | VULNERABLE                     | VULNERABLE                     | 139      | 0%     | PT Mitra Visioner Pratama
    AS4761   | REGRESSED                      | REGRESSED                      | 139      | 16%    | PT Indosat Tbk
    AS138128 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 136      | -      | PT Solnet Indonesia
    AS45147  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 135      | -      | PT NAP Info Lintas Nusa

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to ID?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS7713   | 467        | REGRESSED                      | PT Telkom Indonesia Tbk
    #2   | AS55655  | 274        | REGRESSED                      | PT Sarana Insan Muda Selaras
    #3   | AS4800   | 261        | REGRESSED                      | PT Aplikanusa Lintasarta
    #4   | AS138840 | 248        | VULNERABLE                     | PT Parsaoran Global Datatrans
    #5   | AS136106 | 234        | REGRESSED                      | PT Mega Akses Persada
    #6   | AS23947  | 207        | VOLATILE                       | PT Mora Telematika Indonesia Tbk
    #7   | AS38158  | 187        | PARTIAL: VULNERABLE (Mixed)    | PT Cyberindo Aditama
    #8   | AS4761   | 139        | REGRESSED                      | PT Indosat Tbk
    #9   | AS4787   | 108        | REGRESSED                      | PT Cyberindo Aditama
    #10  | AS45296  | 99         | PROVIDER UNKNOWN (In BGP)      | PT Rabik Bangun Nusantara
    #11  | AS55685  | 98         | REGRESSED                      | PT Jala Lintas Media
    #12  | AS17995  | 90         | REGRESSED                      | PT iForte Global Internet
    #13  | AS58389  | 89         | PARTIAL: VULNERABLE (Mixed)    | PT Sumber Data Indonesia
    #14  | AS58552  | 87         | STUB: VULNERABLE               | PT Multidata Rancana Prima
    #15  | AS24534  | 79         | REGRESSED                      | PT Trans Hybrid Communication
    #16  | AS134654 | 67         | PARTIAL: VULNERABLE (Mixed)    | PT Data Utama Dinamika
    #17  | AS45147  | 64         | PARTIAL: VULNERABLE (Mixed)    | PT NAP Info Lintas Nusa
    #18  | AS138128 | 58         | PARTIAL: VULNERABLE (Mixed)    | PT Solnet Indonesia
    #19  | AS137366 | 56         | PARTIAL: VULNERABLE (Mixed)    | PT iForte Solusi Infotek
    #20  | AS56258  | 52         | VULNERABLE                     | PT PGAS Telekomunikasi Nusantara

    ====================================================================================================
     IPv6 DIFFERENCES (ID networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS58389  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/4            | PT Sumber Data Indonesia
    AS150506 | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/1            | PT Pusat Fiber Indonesia
    AS7717   | VULNERABLE                     | Unverified (Transit/Peer?)     | 0/0            | OpenIXP Route Servers
    AS24198  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | PT Datakom Padma Jaya
    AS17922  | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/1            | PT Indosat Tbk
    AS56258  | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/1            | PT PGAS Telekomunikasi Nusantara
    AS55818  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Matrix Cable Internet Exchange
    AS137367 | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/1            | PT iForte Solusi Infotek
    AS24538  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | PT Digital Satelite Indonesia
    AS133840 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | PT Jala Lintas Media
    AS137331 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | PT Cloud Teknologi Nusantara
    AS140481 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | PT Tonggak Teknologi Netikom
    AS58463  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | PT PGAS Telekomunikasi Nusantara
    AS24213  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | PT Arsen Kusuma Indonesia
    AS151000 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | PT Awan Data Indonesia
    AS154523 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | PT Ali Telematika Nusantara
    AS142332 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | Telnet Indonesia
    AS140442 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | PT Nusantara Teknologi Semesta
    AS139427 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | PT Lintas Persada Optika
    AS149688 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | PT Satelit Nusantara Tiga
    AS149400 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | PT Cyber Akses Indonesia
    AS23953  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | PT Artha Telekomindo
    AS4833   | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | PT Gaharu Sejahtera
    AS58392  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | PT Sewiwi Indonesia
    AS138070 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | PT Jejaring Mitra Persada
    AS46023  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | PT Quantum Tera Network
    AS38523  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | PT. SRIWIJAYA INTERNET SERVICES
    AS38515  | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | PT Grahamedia Informasi

Network names and tags: [bgp.tools](https://bgp.tools).
