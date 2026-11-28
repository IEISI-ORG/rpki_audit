    [*] Loading Global Audit for ID...

    ====================================================================================================
     NATIONAL ROUTING SECURITY: ID (Indonesia)
    ====================================================================================================
    Total Networks:      4,122
    Total Cone Gravity:  10,785
    ------------------------------------------------------------
    SECURE (ACTIVE/PASSIVE):   148 ( 3.6%) -> Protects 17.2% of Traffic
    VULNERABLE NETWORKS:      2759 (66.9%) -> Exposes  60.6% of Traffic
    ------------------------------------------------------------
    Seen in IPv6:        854 networks (verdict from IPv6 providers only, column v6_verdict)
      SECURE     main verdict    38 ( 4.4%)   IPv6 verdict    90 (10.5%)
      VULNERABLE main verdict   768 (89.9%)   IPv6 verdict   736 (86.2%)

    ====================================================================================================
     THE ID CORE (Top 20 Networks)
    ====================================================================================================
    ASN      | Verdict                        | IPv6 Verdict                   | Cone     | APNIC% | Name
    -------------------------------------------------------------------------------------------------------------------------------------
    AS7713   | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 3497     | 0%     | PT Telkom Indonesia Tbk
    AS136106 | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 725      | 0%     | PT Mega Akses Persada
    AS4800   | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 642      | 1%     | PT Aplikanusa Lintasarta
    AS23947  | VOLATILE                       | VOLATILE                       | 565      | -      | PT Mora Telematika Indonesia Tbk
    AS147094 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 541      | -      | PT Mitra Visioner Pratama
    AS38158  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 377      | -      | PT Cyberindo Aditama
    AS138840 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 370      | 0%     | PT Parsaoran Global Datatrans
    AS4787   | VULNERABLE (Atlas Verified)    | VULNERABLE (Atlas Verified)    | 234      | 1%     | PT Cyberindo Aditama
    AS131111 | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 223      | 0%     | PT Mora Telematika Indonesia Tbk
    AS58389  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 223      | -      | PT Sumber Data Indonesia
    AS7717   | VULNERABLE                     | VULNERABLE                     | 189      | -      | OpenIXP Route Servers
    AS133095 | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 185      | 1%     | PT Pusat Fiber Indonesia
    AS137366 | PASSIVE (Clean Pipe)           | PASSIVE (Clean Pipe)           | 178      | 0%     | PT iForte Solusi Infotek
    AS150506 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 176      | -      | PT Pusat Fiber Indonesia
    AS58495  | REGRESSED                      | REGRESSED                      | 163      | 0%     | PT Parsaoran Global Datatrans
    AS24534  | REGRESSED                      | REGRESSED                      | 160      | 0%     | PT Trans Hybrid Communication
    AS45147  | PARTIAL: VULNERABLE (Mixed)    | PARTIAL: VULNERABLE (Mixed)    | 143      | -      | PT NAP Info Lintas Nusa
    AS4761   | ACTIVE LOCAL ROV               | ACTIVE LOCAL ROV               | 139      | 44%    | PT Indosat Tbk
    AS17995  | REGRESSED                      | REGRESSED                      | 137      | 0%     | PT iForte Global Internet
    AS64315  | REGRESSED                      | REGRESSED                      | 128      | 0%     | PT Mitra Visioner Pratama

    ====================================================================================================
     TRANSIT SUPPLY CHAIN (Who provides to ID?)
    ====================================================================================================
    Rank | Upstream | Dependents | Global Status                  | Name
    ----------------------------------------------------------------------------------------------------
    #1   | AS7713   | 467        | VULNERABLE (Atlas Verified)    | PT Telkom Indonesia Tbk
    #2   | AS55655  | 274        | REGRESSED                      | PT Sarana Insan Muda Selaras
    #3   | AS4800   | 261        | VULNERABLE (Atlas Verified)    | PT Aplikanusa Lintasarta
    #4   | AS138840 | 248        | PARTIAL: VULNERABLE (Mixed)    | PT Parsaoran Global Datatrans
    #5   | AS136106 | 234        | PASSIVE (Clean Pipe)           | PT Mega Akses Persada
    #6   | AS23947  | 207        | VOLATILE                       | PT Mora Telematika Indonesia Tbk
    #7   | AS38158  | 187        | PARTIAL: VULNERABLE (Mixed)    | PT Cyberindo Aditama
    #8   | AS4761   | 139        | ACTIVE LOCAL ROV               | PT Indosat Tbk
    #9   | AS4787   | 108        | VULNERABLE (Atlas Verified)    | PT Cyberindo Aditama
    #10  | AS45296  | 99         | PROVIDER UNKNOWN (In BGP)      | PT Rabik Bangun Nusantara
    #11  | AS55685  | 98         | REGRESSED                      | PT Jala Lintas Media
    #12  | AS17995  | 90         | REGRESSED                      | PT iForte Global Internet
    #13  | AS58389  | 89         | PARTIAL: VULNERABLE (Mixed)    | PT Sumber Data Indonesia
    #14  | AS58552  | 87         | STUB: VULNERABLE               | PT Multidata Rancana Prima
    #15  | AS24534  | 79         | REGRESSED                      | PT Trans Hybrid Communication
    #16  | AS134654 | 67         | PARTIAL: VULNERABLE (Mixed)    | PT Data Utama Dinamika
    #17  | AS45147  | 64         | PARTIAL: VULNERABLE (Mixed)    | PT NAP Info Lintas Nusa
    #18  | AS138128 | 58         | PARTIAL: VULNERABLE (Mixed)    | PT Solnet Indonesia
    #19  | AS137366 | 56         | PASSIVE (Clean Pipe)           | PT iForte Solusi Infotek
    #20  | AS56258  | 52         | VULNERABLE                     | PT PGAS Telekomunikasi Nusantara

    ====================================================================================================
     IPv6 DIFFERENCES (ID networks whose IPv6 verdict class differs)
    ====================================================================================================
    IPv6 verdict: the same evidence judged with the network's IPv6 providers only (IPv6 graph).
    E.g. Hurricane Electric gives its peers IPv6 transit and filters invalids (reports/he_ipv6_peering.md).
    ASN      | Verdict                        | IPv6 Verdict                   | v6 dirty/feeds | Name
    ------------------------------------------------------------------------------------------------------------------------
    AS150506 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 1/2            | PT Pusat Fiber Indonesia
    AS24198  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/3            | PT Datakom Padma Jaya
    AS17922  | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/1            | PT Indosat Tbk
    AS55818  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | Matrix Cable Internet Exchange
    AS56258  | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/1            | PT PGAS Telekomunikasi Nusantara
    AS137367 | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/2            | PT iForte Solusi Infotek
    AS38496  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | PT Cyber Network Indonesia
    AS141968 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | PT Industri Kreatif Digital
    AS38320  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | PT Maxindo Mitra Solusi
    AS140481 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | PT Tonggak Teknologi Netikom
    AS137331 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 3/3            | PT Cloud Teknologi Nusantara
    AS142373 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | PT Multi Network Indonesia
    AS147168 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/2            | PT NTT Indonesia
    AS58463  | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | PT PGAS Telekomunikasi Nusantara
    AS133840 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | PT Jala Lintas Media
    AS17885  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | PT XL Axiata Tbk
    AS136841 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 4/4            | PT Mitra Telemedia Manunggal
    AS132641 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | PT Netciti Persada
    AS38154  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | PT Pasifik Satelit Nusantara
    AS136880 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | PT. Sumatra Multimedia Solusi
    AS151000 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | PT Awan Data Indonesia
    AS142382 | VULNERABLE                     | PARTIAL: VULNERABLE (Mixed)    | 3/4            | PT Klinik Digital Indonesia
    AS142332 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | Telnet Indonesia
    AS138876 | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/1            | CV Saranaindo
    AS10208  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 1/1            | PT. Millenium Internetindo
    AS138839 | PARTIAL: VULNERABLE (Mixed)    | PASSIVE (Clean Pipe)           | 0/1            | PT Adidaya Infocom Lestari
    AS133800 | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | PT Biznet Gio Nusantara
    AS136065 | VULNERABLE                     | PASSIVE (Clean Pipe)           | 0/2            | PT Solusi Trimegah Persada
    AS38771  | PARTIAL: VULNERABLE (Mixed)    | VULNERABLE                     | 2/2            | PT Cyberplus Media Pratama
    AS140442 | STUB: VULNERABLE               | STUB: PASSIVE (Clean Pipe)     | 0/1            | PT Nusantara Teknologi Semesta
