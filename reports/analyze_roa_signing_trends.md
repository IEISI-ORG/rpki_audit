    [*] Fetching APNIC Labs ROA-coverage snapshots...
        - Now   (reported date 22/12/2026): 278 countries/regions
        - 3mo   (reported date 27/09/2026): 278 countries/regions
        - 6mo   (reported date 27/06/2026): 279 countries/regions
        - 12mo  (reported date 27/12/2025): 278 countries/regions
        - 24mo  (reported date 27/12/2024): 278 countries/regions

    ====================================================================================================
     GLOBAL ROA COVERAGE TREND (IPv4 Route Objects, % Valid)
    ====================================================================================================
    Period   | Reported Date  | % Valid  | Total Route Objects
    ------------------------------------------------------------
    Now      | 22/12/2026     |   69.1% |  1,326,367
    3mo      | 27/09/2026     |   68.2% |  1,289,502
    6mo      | 27/06/2026     |   65.2% |  1,267,643
    12mo     | 27/12/2025     |   57.4% |  1,231,163
    24mo     | 27/12/2024     |   48.5% |  1,213,324

    ====================================================================================================
     GLOBAL ROA COVERAGE TREND (IPv6 Route Objects, % Valid)
    ====================================================================================================
    Period   | Reported Date  | % Valid  | Total Route Objects
    ------------------------------------------------------------
    Now      | 22/12/2026     |   77.0% |    332,715
    3mo      | 27/09/2026     |   75.9% |    314,576
    6mo      | 27/06/2026     |   73.9% |    311,699
    12mo     | 27/12/2025     |   59.6% |    296,494
    24mo     | 27/12/2024     |   54.9% |    265,060

    NOTE: IPv4 and IPv6 are reported separately because they are measured
    separately by APNIC and can diverge significantly per network — do not
    average or add them into one 'global ROA coverage' number.

    ====================================================================================================
     RIR ROA COVERAGE TREND (IPv4 Route Objects, % Valid, weighted by route-object count)
    ====================================================================================================
    RIR        | ASNs (now) |     Now |     3mo |     6mo |    12mo |    24mo
    -------------------------------------------------------------------------
    afrinic    | 2,646      |   67.9% |   65.4% |   61.5% |   56.5% |   17.7%
    apnic      | 31,662     |   76.7% |   76.7% |   72.6% |   54.3% |   51.7%
    arin       | 35,825     |   54.8% |   53.8% |   51.3% |   46.7% |   34.8%
    lacnic     | 14,827     |   69.0% |   68.7% |   61.3% |   60.0% |   55.7%
    ripencc    | 38,701     |   76.3% |   74.7% |   74.4% |   69.5% |   62.2%

    ====================================================================================================
     RIR ROA COVERAGE TREND (IPv6 Route Objects, % Valid, weighted by route-object count)
    ====================================================================================================
    RIR        | ASNs (now) |     Now |     3mo |     6mo |    12mo |    24mo
    -------------------------------------------------------------------------
    afrinic    | 2,646      |   46.6% |   41.5% |   38.4% |   34.1% |   42.3%
    apnic      | 31,662     |   85.0% |   83.8% |   82.0% |   47.5% |   40.2%
    arin       | 35,825     |   76.1% |   77.4% |   76.3% |   69.6% |   61.2%
    lacnic     | 14,827     |   68.5% |   65.5% |   61.8% |   56.7% |   54.4%
    ripencc    | 38,701     |   78.0% |   77.7% |   75.9% |   77.3% |   75.5%

    [+] Full per-country trend data (IPv4 + IPv6) saved to roa_signing_trends.csv

    ====================================================================================================
     BIGGEST MOVERS — 3mo WINDOW (IPv4, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 3mo     | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    BS   | Bahamas              | arin     | 14     |  73.7% |  25.9% |  +47.8pp
    MG   | Madagascar           | afrinic  | 7      |  73.4% |  42.0% |  +31.4pp
    SL   | Sierra Leone         | afrinic  | 22     |  85.3% |  58.2% |  +27.1pp
    TL   | Timor-Leste          | apnic    | 20     |  96.3% |  69.4% |  +26.9pp
    VG   | Virgin Islands, Brit | ripencc  | 52     |  81.7% |  56.5% |  +25.2pp
    AS   | American Samoa       | apnic    | 2      |  42.5% |  19.2% |  +23.3pp
    SK   | Slovakia             | ripencc  | 225    |  65.3% |  43.5% |  +21.8pp
    IT   | Italy                | ripencc  | 1319   |  70.7% |  51.4% |  +19.3pp
    SS   | South Sudan          | afrinic  | 22     |  75.9% |  57.7% |  +18.2pp
    TJ   | Tajikistan           | ripencc  | 45     |  85.0% |  68.7% |  +16.3pp
    LR   | Liberia              | afrinic  | 16     |  60.0% |  44.6% |  +15.4pp
    LY   | Libya                | afrinic  | 27     |  79.7% |  65.4% |  +14.3pp
    TD   | Chad                 | afrinic  | 18     |  65.1% |  54.5% |  +10.6pp
    RW   | Rwanda               | afrinic  | 29     |  64.4% |  55.6% |   +8.8pp
    AU   | Australia            | apnic    | 3006   |  57.9% |  49.5% |   +8.4pp
    Decliners:
    GT   | Guatemala            | lacnic   | 80     |  53.2% |  81.7% |  -28.5pp
    BD   | Bangladesh           | apnic    | 2046   |  85.4% |  93.1% |   -7.7pp
    DK   | Denmark              | ripencc  | 470    |  53.5% |  61.0% |   -7.5pp
    BQ   | Bonaire, Sint Eustat | lacnic   | 6      |  80.4% |  87.5% |   -7.1pp
    ST   | Sao Tome and Princip | afrinic  | 2      |  76.2% |  83.3% |   -7.1pp
    SD   | Sudan                | afrinic  | 12     |  33.5% |  39.7% |   -6.2pp
    MK   | North Macedonia      | ripencc  | 68     |  41.6% |  46.8% |   -5.2pp
    VN   | Vietnam              | apnic    | 1044   |  83.2% |  87.8% |   -4.6pp
    DJ   | Djibouti             | afrinic  | 4      |  93.8% |  97.4% |   -3.6pp
    GN   | Guinea               | afrinic  | 17     |  20.2% |  23.7% |   -3.5pp
    AZ   | Azerbaijan           | ripencc  | 125    |  84.2% |  87.4% |   -3.2pp
    TG   | Togo                 | afrinic  | 11     |  59.8% |  62.3% |   -2.5pp
    UG   | Uganda               | afrinic  | 65     |  48.5% |  51.0% |   -2.5pp
    LK   | Sri Lanka            | apnic    | 33     |  93.2% |  95.5% |   -2.3pp
    AE   | United Arab Emirates | ripencc  | 228    |  82.0% |  84.2% |   -2.2pp

    ====================================================================================================
     BIGGEST MOVERS — 6mo WINDOW (IPv4, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 6mo     | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    TG   | Togo                 | afrinic  | 11     |  59.8% |  10.3% |  +49.5pp
    TJ   | Tajikistan           | ripencc  | 45     |  85.0% |  36.4% |  +48.6pp
    BS   | Bahamas              | arin     | 14     |  73.7% |  26.6% |  +47.1pp
    VG   | Virgin Islands, Brit | ripencc  | 52     |  81.7% |  42.5% |  +39.2pp
    TT   | Trinidad and Tobago  | lacnic   | 17     |  91.7% |  54.0% |  +37.7pp
    KI   | Kiribati             | apnic    | 6      | 100.0% |  63.2% |  +36.8pp
    MX   | Mexico               | lacnic   | 693    |  76.1% |  44.6% |  +31.5pp
    MG   | Madagascar           | afrinic  | 7      |  73.4% |  42.6% |  +30.8pp
    SL   | Sierra Leone         | afrinic  | 22     |  85.3% |  55.1% |  +30.2pp
    JE   | Jersey               | ripencc  | 13     |  92.2% |  62.3% |  +29.9pp
    SS   | South Sudan          | afrinic  | 22     |  75.9% |  47.9% |  +28.0pp
    TL   | Timor-Leste          | apnic    | 20     |  96.3% |  70.1% |  +26.2pp
    AS   | American Samoa       | apnic    | 2      |  42.5% |  19.7% |  +22.8pp
    SK   | Slovakia             | ripencc  | 225    |  65.3% |  42.7% |  +22.6pp
    GG   | Guernsey             | ripencc  | 12     |  71.8% |  50.0% |  +21.8pp
    Decliners:
    GT   | Guatemala            | lacnic   | 80     |  53.2% |  82.8% |  -29.6pp
    YT   | Mayotte              | afrinic  | 1      |  65.0% |  77.4% |  -12.4pp
    MK   | North Macedonia      | ripencc  | 68     |  41.6% |  50.6% |   -9.0pp
    BD   | Bangladesh           | apnic    | 2046   |  85.4% |  94.1% |   -8.7pp
    SC   | Seychelles           | ripencc  | 90     |  80.2% |  88.9% |   -8.7pp
    SD   | Sudan                | afrinic  | 12     |  33.5% |  41.8% |   -8.3pp
    KY   | Cayman Islands       | arin     | 18     |  47.3% |  55.2% |   -7.9pp
    ST   | Sao Tome and Princip | afrinic  | 2      |  76.2% |  83.8% |   -7.6pp
    DK   | Denmark              | ripencc  | 470    |  53.5% |  60.7% |   -7.2pp
    MU   | Mauritius            | afrinic  | 41     |  76.7% |  81.5% |   -4.8pp
    CV   | Cabo Verde           | afrinic  | 8      |  36.4% |  40.6% |   -4.2pp
    VE   | Venezuela            | lacnic   | 269    |  90.2% |  94.4% |   -4.2pp
    UZ   | Uzbekistan           | ripencc  | 133    |  74.1% |  77.8% |   -3.7pp
    AE   | United Arab Emirates | ripencc  | 228    |  82.0% |  85.7% |   -3.7pp
    DJ   | Djibouti             | afrinic  | 4      |  93.8% |  97.2% |   -3.4pp

    ====================================================================================================
     BIGGEST MOVERS — 12mo WINDOW (IPv4, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 12mo    | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    DJ   | Djibouti             | afrinic  | 4      |  93.8% |   3.8% |  +90.0pp
    CN   | China                | apnic    | 6494   |  88.0% |   4.1% |  +83.9pp
    ST   | Sao Tome and Princip | afrinic  | 2      |  76.2% |   3.0% |  +73.2pp
    BJ   | Benin                | afrinic  | 18     |  73.0% |   5.2% |  +67.8pp
    SO   | Somalia              | afrinic  | 22     |  84.5% |  22.0% |  +62.5pp
    CM   | Cameroon             | afrinic  | 31     |  94.4% |  35.2% |  +59.2pp
    BS   | Bahamas              | arin     | 14     |  73.7% |  24.0% |  +49.7pp
    TJ   | Tajikistan           | ripencc  | 45     |  85.0% |  35.6% |  +49.4pp
    TT   | Trinidad and Tobago  | lacnic   | 17     |  91.7% |  52.5% |  +39.2pp
    KI   | Kiribati             | apnic    | 6      | 100.0% |  61.5% |  +38.5pp
    MX   | Mexico               | lacnic   | 693    |  76.1% |  41.9% |  +34.2pp
    SL   | Sierra Leone         | afrinic  | 22     |  85.3% |  52.1% |  +33.2pp
    VG   | Virgin Islands, Brit | ripencc  | 52     |  81.7% |  48.7% |  +33.0pp
    JE   | Jersey               | ripencc  | 13     |  92.2% |  59.5% |  +32.7pp
    SS   | South Sudan          | afrinic  | 22     |  75.9% |  44.4% |  +31.5pp
    Decliners:
    CV   | Cabo Verde           | afrinic  | 8      |  36.4% |  88.7% |  -52.3pp
    GT   | Guatemala            | lacnic   | 80     |  53.2% |  90.6% |  -37.4pp
    KY   | Cayman Islands       | arin     | 18     |  47.3% |  59.6% |  -12.3pp
    DK   | Denmark              | ripencc  | 470    |  53.5% |  59.5% |   -6.0pp
    KM   | Comoros              | afrinic  | 4      |  75.0% |  80.8% |   -5.8pp
    BD   | Bangladesh           | apnic    | 2046   |  85.4% |  90.8% |   -5.4pp
    VN   | Vietnam              | apnic    | 1044   |  83.2% |  88.6% |   -5.4pp
    MP   | Northern Mariana Isl | apnic    | 2      |  93.2% |  98.1% |   -4.9pp
    PY   | Paraguay             | lacnic   | 124    |  76.5% |  81.1% |   -4.6pp
    AE   | United Arab Emirates | ripencc  | 228    |  82.0% |  85.7% |   -3.7pp
    GL   | Greenland            | ripencc  | 1      |  76.5% |  80.0% |   -3.5pp
    SD   | Sudan                | afrinic  | 12     |  33.5% |  36.8% |   -3.3pp
    TG   | Togo                 | afrinic  | 11     |  59.8% |  62.9% |   -3.1pp
    ML   | Mali                 | afrinic  | 8      |  83.3% |  86.3% |   -3.0pp
    BQ   | Bonaire, Sint Eustat | lacnic   | 6      |  80.4% |  83.3% |   -2.9pp

    ====================================================================================================
     BIGGEST MOVERS — 24mo WINDOW (IPv4, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 24mo    | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    CK   | Cook Islands         | apnic    | 2      | 100.0% |   0.0% | +100.0pp
    DJ   | Djibouti             | afrinic  | 4      |  93.8% |   3.0% |  +90.8pp
    EG   | Egypt                | afrinic  | 88     |  95.7% |   7.5% |  +88.2pp
    CN   | China                | apnic    | 6494   |  88.0% |   3.0% |  +85.0pp
    CM   | Cameroon             | afrinic  | 31     |  94.4% |  13.5% |  +80.9pp
    ST   | Sao Tome and Princip | afrinic  | 2      |  76.2% |   0.0% |  +76.2pp
    IS   | Iceland              | ripencc  | 86     |  75.8% |   1.7% |  +74.1pp
    CI   | Côte d'Ivoire        | afrinic  | 27     |  95.0% |  22.9% |  +72.1pp
    SO   | Somalia              | afrinic  | 22     |  84.5% |  13.0% |  +71.5pp
    BJ   | Benin                | afrinic  | 18     |  73.0% |   3.4% |  +69.6pp
    ZA   | South Africa         | afrinic  | 794    |  73.9% |  11.4% |  +62.5pp
    TJ   | Tajikistan           | ripencc  | 45     |  85.0% |  25.4% |  +59.6pp
    ML   | Mali                 | afrinic  | 8      |  83.3% |  25.1% |  +58.2pp
    HT   | Haiti                | lacnic   | 11     |  58.4% |   1.6% |  +56.8pp
    JE   | Jersey               | ripencc  | 13     |  92.2% |  36.4% |  +55.8pp
    Decliners:
    CV   | Cabo Verde           | afrinic  | 8      |  36.4% |  80.4% |  -44.0pp
    GT   | Guatemala            | lacnic   | 80     |  53.2% |  84.9% |  -31.7pp
    SD   | Sudan                | afrinic  | 12     |  33.5% |  57.0% |  -23.5pp
    KM   | Comoros              | afrinic  | 4      |  75.0% |  90.5% |  -15.5pp
    PE   | Peru                 | lacnic   | 236    |  35.8% |  49.2% |  -13.4pp
    IE   | Ireland              | ripencc  | 292    |  64.5% |  76.1% |  -11.6pp
    AO   | Angola               | afrinic  | 78     |  49.1% |  58.9% |   -9.8pp
    VN   | Vietnam              | apnic    | 1044   |  83.2% |  91.0% |   -7.8pp
    CG   | Congo                | afrinic  | 15     |  16.2% |  23.7% |   -7.5pp
    PY   | Paraguay             | lacnic   | 124    |  76.5% |  83.9% |   -7.4pp
    BD   | Bangladesh           | apnic    | 2046   |  85.4% |  91.6% |   -6.2pp
    AE   | United Arab Emirates | ripencc  | 228    |  82.0% |  88.0% |   -6.0pp
    ME   | Montenegro           | ripencc  | 30     |  48.8% |  53.8% |   -5.0pp
    LK   | Sri Lanka            | apnic    | 33     |  93.2% |  98.0% |   -4.8pp
    GL   | Greenland            | ripencc  | 1      |  76.5% |  80.6% |   -4.1pp

    ====================================================================================================
     BIGGEST MOVERS — 3mo WINDOW (IPv6, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 3mo     | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    BS   | Bahamas              | arin     | 14     | 100.0% |   5.2% |  +94.8pp
    CL   | Chile                | lacnic   | 411    |  93.1% |  64.7% |  +28.4pp
    ID   | Indonesia            | apnic    | 4192   |  76.3% |  57.3% |  +19.0pp
    ZA   | South Africa         | afrinic  | 794    |  54.0% |  35.3% |  +18.7pp
    RO   | Romania              | ripencc  | 1086   |  80.2% |  63.6% |  +16.6pp
    KH   | Cambodia             | apnic    | 139    |  95.5% |  84.8% |  +10.7pp
    VE   | Venezuela            | lacnic   | 269    |  96.5% |  86.2% |  +10.3pp
    OM   | Oman                 | ripencc  | 24     |  58.7% |  51.1% |   +7.6pp
    AO   | Angola               | afrinic  | 78     |  89.2% |  83.3% |   +5.9pp
    LK   | Sri Lanka            | apnic    | 33     |  97.0% |  91.2% |   +5.8pp
    AM   | Armenia              | ripencc  | 160    |  93.6% |  88.0% |   +5.6pp
    BD   | Bangladesh           | apnic    | 2046   |  91.1% |  86.0% |   +5.1pp
    CZ   | Czechia              | ripencc  | 723    |  81.0% |  76.2% |   +4.8pp
    DZ   | Algeria              | afrinic  | 14     |  15.4% |  11.1% |   +4.3pp
    NP   | Nepal                | apnic    | 213    |  96.5% |  92.3% |   +4.2pp
    Decliners:
    ME   | Montenegro           | ripencc  | 30     |  53.8% |  77.8% |  -24.0pp
    LA   | Laos                 | apnic    | 43     |  77.3% |  94.4% |  -17.1pp
    IL   | Israel               | ripencc  | 389    |  67.1% |  74.4% |   -7.3pp
    GE   | Georgia              | ripencc  | 180    |  82.0% |  89.1% |   -7.1pp
    CM   | Cameroon             | afrinic  | 31     |  89.3% |  95.8% |   -6.5pp
    SO   | Somalia              | afrinic  | 22     |  79.3% |  85.2% |   -5.9pp
    PT   | Portugal             | ripencc  | 166    |  88.2% |  94.0% |   -5.8pp
    HK   | Hong Kong            | apnic    | 1409   |  44.9% |  50.2% |   -5.3pp
    MA   | Morocco              | afrinic  | 33     |  39.2% |  44.4% |   -5.2pp
    TJ   | Tajikistan           | ripencc  | 45     |  80.6% |  85.2% |   -4.6pp
    UG   | Uganda               | afrinic  | 65     |  85.7% |  89.8% |   -4.1pp
    PY   | Paraguay             | lacnic   | 124    |  52.9% |  56.9% |   -4.0pp
    MC   | Monaco               | ripencc  | 5      |  87.5% |  91.3% |   -3.8pp
    AL   | Albania              | ripencc  | 134    |  67.3% |  71.1% |   -3.8pp
    SA   | Saudi Arabia         | ripencc  | 203    |  82.7% |  86.4% |   -3.7pp

    ====================================================================================================
     BIGGEST MOVERS — 6mo WINDOW (IPv6, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 6mo     | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    BS   | Bahamas              | arin     | 14     | 100.0% |   6.5% |  +93.5pp
    RO   | Romania              | ripencc  | 1086   |  80.2% |  25.8% |  +54.4pp
    ZW   | Zimbabwe             | afrinic  | 31     |  57.1% |   9.4% |  +47.7pp
    TH   | Thailand             | apnic    | 624    |  91.9% |  58.8% |  +33.1pp
    TJ   | Tajikistan           | ripencc  | 45     |  80.6% |  47.8% |  +32.8pp
    CL   | Chile                | lacnic   | 411    |  93.1% |  64.5% |  +28.6pp
    ZA   | South Africa         | afrinic  | 794    |  54.0% |  30.1% |  +23.9pp
    MX   | Mexico               | lacnic   | 693    |  80.9% |  59.3% |  +21.6pp
    ID   | Indonesia            | apnic    | 4192   |  76.3% |  55.5% |  +20.8pp
    MA   | Morocco              | afrinic  | 33     |  39.2% |  21.6% |  +17.6pp
    LK   | Sri Lanka            | apnic    | 33     |  97.0% |  81.4% |  +15.6pp
    SD   | Sudan                | afrinic  | 12     |  79.2% |  63.6% |  +15.6pp
    AZ   | Azerbaijan           | ripencc  | 125    |  89.3% |  73.8% |  +15.5pp
    KH   | Cambodia             | apnic    | 139    |  95.5% |  81.8% |  +13.7pp
    AO   | Angola               | afrinic  | 78     |  89.2% |  77.1% |  +12.1pp
    Decliners:
    ME   | Montenegro           | ripencc  | 30     |  53.8% |  85.2% |  -31.4pp
    AL   | Albania              | ripencc  | 134    |  67.3% |  96.6% |  -29.3pp
    TK   | Tokelau              | ripencc  | 3      |   7.7% |  33.3% |  -25.6pp
    PR   | Puerto Rico          | arin     | 124    |  32.1% |  46.7% |  -14.6pp
    LA   | Laos                 | apnic    | 43     |  77.3% |  91.4% |  -14.1pp
    FJ   | Fiji                 | apnic    | 20     |  87.0% | 100.0% |  -13.0pp
    GE   | Georgia              | ripencc  | 180    |  82.0% |  91.2% |   -9.2pp
    MO   | Macao                | apnic    | 14     |  67.0% |  75.3% |   -8.3pp
    ES   | Spain                | ripencc  | 1177   |  79.8% |  85.9% |   -6.1pp
    PY   | Paraguay             | lacnic   | 124    |  52.9% |  58.8% |   -5.9pp
    PT   | Portugal             | ripencc  | 166    |  88.2% |  93.5% |   -5.3pp
    BB   | Barbados             | arin     | 10     |  13.6% |  18.2% |   -4.6pp
    HN   | Honduras             | lacnic   | 116    |  91.5% |  95.7% |   -4.2pp
    MP   | Northern Mariana Isl | apnic    | 2      |  15.0% |  19.0% |   -4.0pp
    UZ   | Uzbekistan           | ripencc  | 133    |  85.5% |  89.1% |   -3.6pp

    ====================================================================================================
     BIGGEST MOVERS — 12mo WINDOW (IPv6, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 12mo    | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    BS   | Bahamas              | arin     | 14     | 100.0% |   4.9% |  +95.1pp
    CN   | China                | apnic    | 6494   |  97.2% |   2.1% |  +95.1pp
    SO   | Somalia              | afrinic  | 22     |  79.3% |  12.0% |  +67.3pp
    SD   | Sudan                | afrinic  | 12     |  79.2% |  19.0% |  +60.2pp
    JM   | Jamaica              | arin     | 16     |  68.2% |  33.3% |  +34.9pp
    VI   | Virgin Islands, U.S. | arin     | 12     |  73.0% |  42.1% |  +30.9pp
    CL   | Chile                | lacnic   | 411    |  93.1% |  64.4% |  +28.7pp
    TJ   | Tajikistan           | ripencc  | 45     |  80.6% |  52.2% |  +28.4pp
    BD   | Bangladesh           | apnic    | 2046   |  91.1% |  66.8% |  +24.3pp
    MX   | Mexico               | lacnic   | 693    |  80.9% |  56.7% |  +24.2pp
    MA   | Morocco              | afrinic  | 33     |  39.2% |  15.1% |  +24.1pp
    ID   | Indonesia            | apnic    | 4192   |  76.3% |  54.5% |  +21.8pp
    ZW   | Zimbabwe             | afrinic  | 31     |  57.1% |  36.8% |  +20.3pp
    PH   | Philippines          | apnic    | 677    |  84.9% |  65.0% |  +19.9pp
    ZM   | Zambia               | afrinic  | 24     | 100.0% |  83.3% |  +16.7pp
    Decliners:
    AE   | United Arab Emirates | ripencc  | 228    |  51.0% |  87.0% |  -36.0pp
    AL   | Albania              | ripencc  | 134    |  67.3% |  98.1% |  -30.8pp
    BT   | Bhutan               | apnic    | 43     |  71.4% |  97.6% |  -26.2pp
    ME   | Montenegro           | ripencc  | 30     |  53.8% |  77.8% |  -24.0pp
    SA   | Saudi Arabia         | ripencc  | 203    |  82.7% |  96.9% |  -14.2pp
    PR   | Puerto Rico          | arin     | 124    |  32.1% |  45.9% |  -13.8pp
    LA   | Laos                 | apnic    | 43     |  77.3% |  91.1% |  -13.8pp
    FJ   | Fiji                 | apnic    | 20     |  87.0% | 100.0% |  -13.0pp
    HK   | Hong Kong            | apnic    | 1409   |  44.9% |  57.6% |  -12.7pp
    ES   | Spain                | ripencc  | 1177   |  79.8% |  91.8% |  -12.0pp
    NG   | Nigeria              | afrinic  | 290    |  44.4% |  53.3% |   -8.9pp
    UY   | Uruguay              | lacnic   | 45     |  45.9% |  54.8% |   -8.9pp
    MO   | Macao                | apnic    | 14     |  67.0% |  75.6% |   -8.6pp
    PS   | Palestine, State of  | ripencc  | 70     |  87.0% |  95.0% |   -8.0pp
    LY   | Libya                | afrinic  | 27     |  90.4% |  98.2% |   -7.8pp

    ====================================================================================================
     BIGGEST MOVERS — 24mo WINDOW (IPv6, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 24mo    | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    BS   | Bahamas              | arin     | 14     | 100.0% |   2.8% |  +97.2pp
    CN   | China                | apnic    | 6494   |  97.2% |   1.6% |  +95.6pp
    IS   | Iceland              | ripencc  | 86     |  91.4% |  17.7% |  +73.7pp
    JP   | Japan                | apnic    | 986    |  84.0% |  18.1% |  +65.9pp
    GH   | Ghana                | afrinic  | 117    |  91.2% |  33.3% |  +57.9pp
    FJ   | Fiji                 | apnic    | 20     |  87.0% |  32.0% |  +55.0pp
    VI   | Virgin Islands, U.S. | arin     | 12     |  73.0% |  20.0% |  +53.0pp
    JM   | Jamaica              | arin     | 16     |  68.2% |  17.2% |  +51.0pp
    SD   | Sudan                | afrinic  | 12     |  79.2% |  28.6% |  +50.6pp
    MC   | Monaco               | ripencc  | 5      |  87.5% |  41.7% |  +45.8pp
    SN   | Senegal              | afrinic  | 18     |  95.0% |  50.0% |  +45.0pp
    UZ   | Uzbekistan           | ripencc  | 133    |  85.5% |  45.0% |  +40.5pp
    SC   | Seychelles           | ripencc  | 90     |  80.3% |  40.4% |  +39.9pp
    SO   | Somalia              | afrinic  | 22     |  79.3% |  42.9% |  +36.4pp
    CL   | Chile                | lacnic   | 411    |  93.1% |  58.0% |  +35.1pp
    Decliners:
    CD   | Congo, The Democrati | afrinic  | 52     |  27.7% |  85.2% |  -57.5pp
    KE   | Kenya                | afrinic  | 269    |  33.0% |  84.0% |  -51.0pp
    AE   | United Arab Emirates | ripencc  | 228    |  51.0% |  83.8% |  -32.8pp
    AL   | Albania              | ripencc  | 134    |  67.3% |  97.5% |  -30.2pp
    MA   | Morocco              | afrinic  | 33     |  39.2% |  69.2% |  -30.0pp
    BT   | Bhutan               | apnic    | 43     |  71.4% | 100.0% |  -28.6pp
    MO   | Macao                | apnic    | 14     |  67.0% |  93.9% |  -26.9pp
    MZ   | Mozambique           | afrinic  | 34     |  47.8% |  72.7% |  -24.9pp
    NG   | Nigeria              | afrinic  | 290    |  44.4% |  62.4% |  -18.0pp
    PR   | Puerto Rico          | arin     | 124    |  32.1% |  50.0% |  -17.9pp
    LA   | Laos                 | apnic    | 43     |  77.3% |  95.0% |  -17.7pp
    IL   | Israel               | ripencc  | 389    |  67.1% |  83.6% |  -16.5pp
    TZ   | Tanzania             | afrinic  | 130    |  33.6% |  48.9% |  -15.3pp
    MU   | Mauritius            | afrinic  | 41     |   1.8% |  16.7% |  -14.9pp
    SA   | Saudi Arabia         | ripencc  | 203    |  82.7% |  96.5% |  -13.8pp

    ====================================================================================================
     SPOTLIGHT: CHINA (CN)
    ====================================================================================================
    ASNs: 6494  |  RIR: apnic
    IPv4:
      Now  : 88.0% of IPv4 route objects covered by a valid ROA
      3mo  : 89.5% of IPv4 route objects covered by a valid ROA
      6mo  : 86.6% of IPv4 route objects covered by a valid ROA
      12mo : 4.1% of IPv4 route objects covered by a valid ROA
      24mo : 3.0% of IPv4 route objects covered by a valid ROA
    IPv6:
      Now  : 97.2% of IPv6 route objects covered by a valid ROA
      3mo  : 97.6% of IPv6 route objects covered by a valid ROA
      6mo  : 95.6% of IPv6 route objects covered by a valid ROA
      12mo : 2.1% of IPv6 route objects covered by a valid ROA
      24mo : 1.6% of IPv6 route objects covered by a valid ROA

Network names and tags: [bgp.tools](https://bgp.tools).
