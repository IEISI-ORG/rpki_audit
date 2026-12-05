    [*] Fetching APNIC Labs ROA-coverage snapshots...
        - Now   (reported date 28/11/2026): 278 countries/regions
        - 3mo   (reported date 06/09/2026): 278 countries/regions
        - 6mo   (reported date 06/06/2026): 279 countries/regions
        - 12mo  (reported date 06/12/2025): 250 countries/regions
        - 24mo  (reported date 06/12/2024): 279 countries/regions

    ====================================================================================================
     GLOBAL ROA COVERAGE TREND (IPv4 Route Objects, % Valid)
    ====================================================================================================
    Period   | Reported Date  | % Valid  | Total Route Objects
    ------------------------------------------------------------
    Now      | 28/11/2026     |   69.2% |  1,317,027
    3mo      | 06/09/2026     |   68.0% |  1,270,493
    6mo      | 06/06/2026     |   63.6% |  1,281,161
    12mo     | 06/12/2025     |   56.9% |  1,227,019
    24mo     | 06/12/2024     |   48.3% |  1,203,958

    ====================================================================================================
     GLOBAL ROA COVERAGE TREND (IPv6 Route Objects, % Valid)
    ====================================================================================================
    Period   | Reported Date  | % Valid  | Total Route Objects
    ------------------------------------------------------------
    Now      | 28/11/2026     |   76.5% |    324,584
    3mo      | 06/09/2026     |   75.1% |    309,072
    6mo      | 06/06/2026     |   72.1% |    310,032
    12mo     | 06/12/2025     |   60.5% |    295,270
    24mo     | 06/12/2024     |   55.0% |    265,316

    NOTE: IPv4 and IPv6 are reported separately because they are measured
    separately by APNIC and can diverge significantly per network — do not
    average or add them into one 'global ROA coverage' number.

    ====================================================================================================
     RIR ROA COVERAGE TREND (IPv4 Route Objects, % Valid, weighted by route-object count)
    ====================================================================================================
    RIR        | ASNs (now) |     Now |     3mo |     6mo |    12mo |    24mo
    -------------------------------------------------------------------------
    afrinic    | 2,475      |   67.7% |   64.3% |   61.3% |   44.4% |   17.3%
    apnic      | 31,558     |   77.5% |   76.4% |   69.1% |   54.2% |   51.3%
    arin       | 35,758     |   54.9% |   53.5% |   49.6% |   46.5% |   34.8%
    lacnic     | 13,928     |   69.3% |   68.4% |   60.9% |   60.2% |   53.7%
    ripencc    | 38,627     |   75.9% |   74.4% |   74.0% |   69.3% |   63.1%

    ====================================================================================================
     RIR ROA COVERAGE TREND (IPv6 Route Objects, % Valid, weighted by route-object count)
    ====================================================================================================
    RIR        | ASNs (now) |     Now |     3mo |     6mo |    12mo |    24mo
    -------------------------------------------------------------------------
    afrinic    | 2,475      |   46.6% |   41.3% |   38.2% |   35.7% |   42.4%
    apnic      | 31,558     |   84.0% |   83.5% |   76.3% |   49.3% |   40.5%
    arin       | 35,758     |   74.2% |   76.9% |   76.4% |   69.8% |   60.9%
    lacnic     | 13,928     |   68.0% |   62.5% |   60.8% |   57.6% |   54.5%
    ripencc    | 38,627     |   79.3% |   77.9% |   78.1% |   76.9% |   75.5%

    [+] Full per-country trend data (IPv4 + IPv6) saved to roa_signing_trends.csv

    ====================================================================================================
     BIGGEST MOVERS — 3mo WINDOW (IPv4, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 3mo     | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    BS   | Bahamas              | arin     | 14     |  72.3% |  26.2% |  +46.1pp
    TJ   | Tajikistan           | ripencc  | 45     |  84.3% |  39.9% |  +44.4pp
    VG   | Virgin Islands, Brit | ripencc  | 51     |  79.3% |  48.1% |  +31.2pp
    MG   | Madagascar           | afrinic  | 7      |  73.3% |  44.5% |  +28.8pp
    TL   | Timor-Leste          | apnic    | 21     |  96.3% |  70.6% |  +25.7pp
    AS   | American Samoa       | apnic    | 2      |  42.5% |  18.7% |  +23.8pp
    SL   | Sierra Leone         | afrinic  | 22     |  81.0% |  58.3% |  +22.7pp
    SK   | Slovakia             | ripencc  | 228    |  64.1% |  43.6% |  +20.5pp
    IT   | Italy                | ripencc  | 1321   |  69.9% |  51.1% |  +18.8pp
    KE   | Kenya                | afrinic  | 250    |  77.9% |  60.4% |  +17.5pp
    LR   | Liberia              | afrinic  | 15     |  59.6% |  42.9% |  +16.7pp
    SS   | South Sudan          | afrinic  | 20     |  72.6% |  57.3% |  +15.3pp
    CK   | Cook Islands         | apnic    | 2      | 100.0% |  87.5% |  +12.5pp
    KI   | Kiribati             | apnic    | 6      | 100.0% |  89.5% |  +10.5pp
    LY   | Libya                | afrinic  | 27     |  80.7% |  70.3% |  +10.4pp
    Decliners:
    GT   | Guatemala            | lacnic   | 79     |  53.0% |  81.5% |  -28.5pp
    BQ   | Bonaire, Sint Eustat | lacnic   | 6      |  80.4% |  97.2% |  -16.8pp
    ST   | Sao Tome and Princip | afrinic  | 2      |  76.2% |  83.3% |   -7.1pp
    SD   | Sudan                | afrinic  | 11     |  36.0% |  42.3% |   -6.3pp
    DK   | Denmark              | ripencc  | 468    |  55.3% |  61.1% |   -5.8pp
    VE   | Venezuela            | lacnic   | 266    |  89.8% |  95.0% |   -5.2pp
    MD   | Moldova              | ripencc  | 207    |  85.5% |  89.7% |   -4.2pp
    TG   | Togo                 | afrinic  | 11     |  59.2% |  63.3% |   -4.1pp
    MU   | Mauritius            | afrinic  | 42     |  77.3% |  81.3% |   -4.0pp
    VC   | Saint Vincent and th | arin     | 6      |  38.2% |  42.0% |   -3.8pp
    DJ   | Djibouti             | afrinic  | 4      |  93.7% |  97.3% |   -3.6pp
    AE   | United Arab Emirates | ripencc  | 223    |  81.6% |  85.0% |   -3.4pp
    AG   | Antigua and Barbuda  | arin     | 18     |  20.0% |  23.3% |   -3.3pp
    SC   | Seychelles           | ripencc  | 88     |  81.0% |  84.2% |   -3.2pp
    OM   | Oman                 | ripencc  | 25     |  95.3% |  97.8% |   -2.5pp

    ====================================================================================================
     BIGGEST MOVERS — 6mo WINDOW (IPv4, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 6mo     | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    ST   | Sao Tome and Princip | afrinic  | 2      |  76.2% |   5.9% |  +70.3pp
    TG   | Togo                 | afrinic  | 11     |  59.2% |   9.7% |  +49.5pp
    TJ   | Tajikistan           | ripencc  | 45     |  84.3% |  37.2% |  +47.1pp
    BS   | Bahamas              | arin     | 14     |  72.3% |  27.5% |  +44.8pp
    JE   | Jersey               | ripencc  | 13     |  92.2% |  54.5% |  +37.7pp
    TT   | Trinidad and Tobago  | lacnic   | 16     |  91.5% |  54.6% |  +36.9pp
    KI   | Kiribati             | apnic    | 6      | 100.0% |  63.2% |  +36.8pp
    VG   | Virgin Islands, Brit | ripencc  | 51     |  79.3% |  47.5% |  +31.8pp
    MX   | Mexico               | lacnic   | 675    |  75.5% |  44.1% |  +31.4pp
    MG   | Madagascar           | afrinic  | 7      |  73.3% |  42.2% |  +31.1pp
    TL   | Timor-Leste          | apnic    | 21     |  96.3% |  69.4% |  +26.9pp
    SL   | Sierra Leone         | afrinic  | 22     |  81.0% |  55.1% |  +25.9pp
    SS   | South Sudan          | afrinic  | 20     |  72.6% |  47.4% |  +25.2pp
    SO   | Somalia              | afrinic  | 22     |  84.5% |  59.9% |  +24.6pp
    AS   | American Samoa       | apnic    | 2      |  42.5% |  19.7% |  +22.8pp
    Decliners:
    GT   | Guatemala            | lacnic   | 79     |  53.0% |  82.8% |  -29.8pp
    YT   | Mayotte              | afrinic  | 1      |  65.0% |  76.7% |  -11.7pp
    SD   | Sudan                | afrinic  | 11     |  36.0% |  45.2% |   -9.2pp
    KY   | Cayman Islands       | arin     | 18     |  47.7% |  54.7% |   -7.0pp
    MK   | North Macedonia      | ripencc  | 69     |  45.2% |  51.8% |   -6.6pp
    SC   | Seychelles           | ripencc  | 88     |  81.0% |  87.2% |   -6.2pp
    MD   | Moldova              | ripencc  | 207    |  85.5% |  91.7% |   -6.2pp
    DK   | Denmark              | ripencc  | 468    |  55.3% |  61.2% |   -5.9pp
    VE   | Venezuela            | lacnic   | 266    |  89.8% |  95.0% |   -5.2pp
    UZ   | Uzbekistan           | ripencc  | 133    |  72.6% |  77.6% |   -5.0pp
    MU   | Mauritius            | afrinic  | 42     |  77.3% |  82.1% |   -4.8pp
    KM   | Comoros              | afrinic  | 4      |  74.3% |  78.6% |   -4.3pp
    DJ   | Djibouti             | afrinic  | 4      |  93.7% |  97.2% |   -3.5pp
    BQ   | Bonaire, Sint Eustat | lacnic   | 6      |  80.4% |  83.8% |   -3.4pp
    BH   | Bahrain              | ripencc  | 25     |  84.6% |  87.8% |   -3.2pp

    ====================================================================================================
     BIGGEST MOVERS — 12mo WINDOW (IPv4, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 12mo    | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    DJ   | Djibouti             | afrinic  | 4      |  93.7% |   2.9% |  +90.8pp
    CN   | China                | apnic    | 6496   |  88.5% |   4.0% |  +84.5pp
    ST   | Sao Tome and Princip | afrinic  | 2      |  76.2% |   3.1% |  +73.1pp
    BJ   | Benin                | afrinic  | 16     |  72.9% |   5.5% |  +67.4pp
    SO   | Somalia              | afrinic  | 22     |  84.5% |  19.1% |  +65.4pp
    CM   | Cameroon             | afrinic  | 30     |  94.7% |  34.7% |  +60.0pp
    EG   | Egypt                | afrinic  | 87     |  95.7% |  37.3% |  +58.4pp
    HT   | Haiti                | lacnic   | 11     |  59.8% |   3.3% |  +56.5pp
    JE   | Jersey               | ripencc  | 13     |  92.2% |  42.0% |  +50.2pp
    TJ   | Tajikistan           | ripencc  | 45     |  84.3% |  34.8% |  +49.5pp
    KI   | Kiribati             | apnic    | 6      | 100.0% |  53.3% |  +46.7pp
    BS   | Bahamas              | arin     | 14     |  72.3% |  26.4% |  +45.9pp
    TT   | Trinidad and Tobago  | lacnic   | 16     |  91.5% |  54.5% |  +37.0pp
    MX   | Mexico               | lacnic   | 675    |  75.5% |  41.4% |  +34.1pp
    VG   | Virgin Islands, Brit | ripencc  | 51     |  79.3% |  47.3% |  +32.0pp
    Decliners:
    CV   | Cabo Verde           | afrinic  | 8      |  35.4% |  85.5% |  -50.1pp
    GT   | Guatemala            | lacnic   | 79     |  53.0% |  90.6% |  -37.6pp
    IE   | Ireland              | ripencc  | 287    |  63.4% |  78.0% |  -14.6pp
    AO   | Angola               | afrinic  | 70     |  50.4% |  61.0% |  -10.6pp
    KY   | Cayman Islands       | arin     | 18     |  47.7% |  57.1% |   -9.4pp
    BF   | Burkina Faso         | afrinic  | 30     |  81.6% |  90.5% |   -8.9pp
    DK   | Denmark              | ripencc  | 468    |  55.3% |  63.5% |   -8.2pp
    PY   | Paraguay             | lacnic   | 118    |  75.8% |  83.8% |   -8.0pp
    MU   | Mauritius            | afrinic  | 42     |  77.3% |  84.3% |   -7.0pp
    GL   | Greenland            | ripencc  | 1      |  76.5% |  83.3% |   -6.8pp
    KM   | Comoros              | afrinic  | 4      |  74.3% |  80.8% |   -6.5pp
    MP   | Northern Mariana Isl | apnic    | 2      |  92.7% |  98.1% |   -5.4pp
    TG   | Togo                 | afrinic  | 11     |  59.2% |  64.1% |   -4.9pp
    MD   | Moldova              | ripencc  | 207    |  85.5% |  89.5% |   -4.0pp
    UZ   | Uzbekistan           | ripencc  | 133    |  72.6% |  76.6% |   -4.0pp

    ====================================================================================================
     BIGGEST MOVERS — 24mo WINDOW (IPv4, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 24mo    | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    CK   | Cook Islands         | apnic    | 2      | 100.0% |   5.3% |  +94.7pp
    DJ   | Djibouti             | afrinic  | 4      |  93.7% |   1.0% |  +92.7pp
    EG   | Egypt                | afrinic  | 87     |  95.7% |   7.5% |  +88.2pp
    CN   | China                | apnic    | 6496   |  88.5% |   3.0% |  +85.5pp
    ST   | Sao Tome and Princip | afrinic  | 2      |  76.2% |   0.0% |  +76.2pp
    IS   | Iceland              | ripencc  | 87     |  75.5% |   1.7% |  +73.8pp
    CI   | Côte d'Ivoire        | afrinic  | 26     |  95.0% |  21.4% |  +73.6pp
    SO   | Somalia              | afrinic  | 22     |  84.5% |  13.0% |  +71.5pp
    BJ   | Benin                | afrinic  | 16     |  72.9% |   3.9% |  +69.0pp
    JE   | Jersey               | ripencc  | 13     |  92.2% |  25.3% |  +66.9pp
    ZA   | South Africa         | afrinic  | 751    |  73.6% |  10.5% |  +63.1pp
    TJ   | Tajikistan           | ripencc  | 45     |  84.3% |  23.6% |  +60.7pp
    ML   | Mali                 | afrinic  | 8      |  83.3% |  24.6% |  +58.7pp
    HT   | Haiti                | lacnic   | 11     |  59.8% |   2.3% |  +57.5pp
    LR   | Liberia              | afrinic  | 15     |  59.6% |   8.2% |  +51.4pp
    Decliners:
    CV   | Cabo Verde           | afrinic  | 8      |  35.4% |  83.0% |  -47.6pp
    GT   | Guatemala            | lacnic   | 79     |  53.0% |  83.3% |  -30.3pp
    SD   | Sudan                | afrinic  | 11     |  36.0% |  60.0% |  -24.0pp
    KM   | Comoros              | afrinic  | 4      |  74.3% |  90.5% |  -16.2pp
    PE   | Peru                 | lacnic   | 233    |  35.8% |  49.8% |  -14.0pp
    IE   | Ireland              | ripencc  | 287    |  63.4% |  75.7% |  -12.3pp
    PY   | Paraguay             | lacnic   | 118    |  75.8% |  83.6% |   -7.8pp
    AO   | Angola               | afrinic  | 70     |  50.4% |  57.7% |   -7.3pp
    ME   | Montenegro           | ripencc  | 30     |  48.8% |  55.4% |   -6.6pp
    AE   | United Arab Emirates | ripencc  | 223    |  81.6% |  87.5% |   -5.9pp
    MD   | Moldova              | ripencc  | 207    |  85.5% |  91.2% |   -5.7pp
    CG   | Congo                | afrinic  | 13     |  16.2% |  21.7% |   -5.5pp
    ZM   | Zambia               | afrinic  | 21     |  47.7% |  52.6% |   -4.9pp
    BF   | Burkina Faso         | afrinic  | 30     |  81.6% |  86.3% |   -4.7pp
    VU   | Vanuatu              | apnic    | 14     |  91.5% |  95.8% |   -4.3pp

    ====================================================================================================
     BIGGEST MOVERS — 3mo WINDOW (IPv6, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 3mo     | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    BS   | Bahamas              | arin     | 14     | 100.0% |   6.2% |  +93.8pp
    ZW   | Zimbabwe             | afrinic  | 27     |  58.8% |  11.0% |  +47.8pp
    AE   | United Arab Emirates | ripencc  | 223    |  94.5% |  49.9% |  +44.6pp
    CL   | Chile                | lacnic   | 405    |  92.9% |  64.5% |  +28.4pp
    TJ   | Tajikistan           | ripencc  | 45     |  81.2% |  55.6% |  +25.6pp
    ZA   | South Africa         | afrinic  | 751    |  54.9% |  34.5% |  +20.4pp
    MX   | Mexico               | lacnic   | 675    |  81.3% |  63.4% |  +17.9pp
    PH   | Philippines          | apnic    | 676    |  85.3% |  73.4% |  +11.9pp
    KH   | Cambodia             | apnic    | 142    |  96.5% |  84.8% |  +11.7pp
    SD   | Sudan                | afrinic  | 11     |  80.0% |  68.4% |  +11.6pp
    RO   | Romania              | ripencc  | 1087   |  82.1% |  70.5% |  +11.6pp
    OM   | Oman                 | ripencc  | 25     |  59.3% |  50.8% |   +8.5pp
    MM   | Myanmar              | apnic    | 172    |  99.0% |  90.7% |   +8.3pp
    SA   | Saudi Arabia         | ripencc  | 201    |  94.4% |  86.1% |   +8.3pp
    PS   | Palestine, State of  | ripencc  | 69     |  95.2% |  87.0% |   +8.2pp
    Decliners:
    VI   | Virgin Islands, U.S. | arin     | 12     |  45.9% |  71.9% |  -26.0pp
    TK   | Tokelau              | ripencc  | 3      |   7.7% |  33.3% |  -25.6pp
    AL   | Albania              | ripencc  | 133    |  79.7% |  97.3% |  -17.6pp
    LA   | Laos                 | apnic    | 42     |  77.3% |  94.4% |  -17.1pp
    VG   | Virgin Islands, Brit | ripencc  | 51     |  74.4% |  88.8% |  -14.4pp
    PT   | Portugal             | ripencc  | 166    |  86.3% |  94.0% |   -7.7pp
    MW   | Malawi               | afrinic  | 30     |  76.7% |  83.9% |   -7.2pp
    GE   | Georgia              | ripencc  | 176    |  83.9% |  91.0% |   -7.1pp
    KG   | Kyrgyzstan           | ripencc  | 72     |  86.4% |  91.3% |   -4.9pp
    MA   | Morocco              | afrinic  | 33     |  38.7% |  43.5% |   -4.8pp
    MC   | Monaco               | ripencc  | 5      |  87.0% |  91.7% |   -4.7pp
    BB   | Barbados             | arin     | 10     |  13.6% |  18.2% |   -4.6pp
    UZ   | Uzbekistan           | ripencc  | 133    |  82.0% |  86.4% |   -4.4pp
    MP   | Northern Mariana Isl | apnic    | 2      |  15.0% |  19.0% |   -4.0pp
    HN   | Honduras             | lacnic   | 111    |  91.2% |  95.0% |   -3.8pp

    ====================================================================================================
     BIGGEST MOVERS — 6mo WINDOW (IPv6, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 6mo     | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    BS   | Bahamas              | arin     | 14     | 100.0% |   6.2% |  +93.8pp
    RO   | Romania              | ripencc  | 1087   |  82.1% |  30.9% |  +51.2pp
    ZW   | Zimbabwe             | afrinic  | 27     |  58.8% |   9.4% |  +49.4pp
    TJ   | Tajikistan           | ripencc  | 45     |  81.2% |  47.8% |  +33.4pp
    TH   | Thailand             | apnic    | 621    |  92.4% |  59.3% |  +33.1pp
    CL   | Chile                | lacnic   | 405    |  92.9% |  64.6% |  +28.3pp
    ZA   | South Africa         | afrinic  | 751    |  54.9% |  29.4% |  +25.5pp
    MX   | Mexico               | lacnic   | 675    |  81.3% |  59.3% |  +22.0pp
    MA   | Morocco              | afrinic  | 33     |  38.7% |  21.6% |  +17.1pp
    SD   | Sudan                | afrinic  | 11     |  80.0% |  63.6% |  +16.4pp
    AZ   | Azerbaijan           | ripencc  | 123    |  89.2% |  73.8% |  +15.4pp
    UG   | Uganda               | afrinic  | 59     |  90.1% |  75.5% |  +14.6pp
    CN   | China                | apnic    | 6496   |  97.0% |  82.7% |  +14.3pp
    AO   | Angola               | afrinic  | 70     |  89.0% |  76.5% |  +12.5pp
    KH   | Cambodia             | apnic    | 142    |  96.5% |  84.0% |  +12.5pp
    Decliners:
    TK   | Tokelau              | ripencc  | 3      |   7.7% |  33.3% |  -25.6pp
    VI   | Virgin Islands, U.S. | arin     | 12     |  45.9% |  66.7% |  -20.8pp
    AL   | Albania              | ripencc  | 133    |  79.7% |  96.9% |  -17.2pp
    PR   | Puerto Rico          | arin     | 124    |  31.2% |  45.5% |  -14.3pp
    LA   | Laos                 | apnic    | 42     |  77.3% |  91.2% |  -13.9pp
    FJ   | Fiji                 | apnic    | 20     |  87.0% | 100.0% |  -13.0pp
    SC   | Seychelles           | ripencc  | 88     |  80.9% |  93.6% |  -12.7pp
    MO   | Macao                | apnic    | 14     |  64.5% |  75.0% |  -10.5pp
    UZ   | Uzbekistan           | ripencc  | 133    |  82.0% |  89.1% |   -7.1pp
    ES   | Spain                | ripencc  | 1168   |  79.3% |  86.1% |   -6.8pp
    PT   | Portugal             | ripencc  | 166    |  86.3% |  92.9% |   -6.6pp
    LI   | Liechtenstein        | ripencc  | 29     |  78.2% |  84.7% |   -6.5pp
    GE   | Georgia              | ripencc  | 176    |  83.9% |  89.6% |   -5.7pp
    UY   | Uruguay              | lacnic   | 45     |  44.2% |  49.3% |   -5.1pp
    PY   | Paraguay             | lacnic   | 118    |  53.3% |  58.1% |   -4.8pp

    ====================================================================================================
     BIGGEST MOVERS — 12mo WINDOW (IPv6, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 12mo    | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    BS   | Bahamas              | arin     | 14     | 100.0% |   4.5% |  +95.5pp
    CN   | China                | apnic    | 6496   |  97.0% |   2.3% |  +94.7pp
    SO   | Somalia              | afrinic  | 22     |  85.2% |  21.4% |  +63.8pp
    SD   | Sudan                | afrinic  | 11     |  80.0% |  27.3% |  +52.7pp
    JM   | Jamaica              | arin     | 15     |  66.7% |  28.1% |  +38.6pp
    TJ   | Tajikistan           | ripencc  | 45     |  81.2% |  52.2% |  +29.0pp
    CL   | Chile                | lacnic   | 405    |  92.9% |  65.8% |  +27.1pp
    MX   | Mexico               | lacnic   | 675    |  81.3% |  59.4% |  +21.9pp
    AO   | Angola               | afrinic  | 70     |  89.0% |  67.6% |  +21.4pp
    MA   | Morocco              | afrinic  | 33     |  38.7% |  17.8% |  +20.9pp
    PH   | Philippines          | apnic    | 676    |  85.3% |  65.0% |  +20.3pp
    AZ   | Azerbaijan           | ripencc  | 123    |  89.2% |  70.3% |  +18.9pp
    SC   | Seychelles           | ripencc  | 88     |  80.9% |  64.2% |  +16.7pp
    BM   | Bermuda              | arin     | 23     |  78.3% |  61.9% |  +16.4pp
    ZM   | Zambia               | afrinic  | 21     | 100.0% |  84.6% |  +15.4pp
    Decliners:
    KE   | Kenya                | afrinic  | 250    |  32.7% |  80.2% |  -47.5pp
    TK   | Tokelau              | ripencc  | 3      |   7.7% |  42.9% |  -35.2pp
    BT   | Bhutan               | apnic    | 43     |  72.7% |  98.9% |  -26.2pp
    VI   | Virgin Islands, U.S. | arin     | 12     |  45.9% |  69.0% |  -23.1pp
    AL   | Albania              | ripencc  | 133    |  79.7% |  98.4% |  -18.7pp
    IE   | Ireland              | ripencc  | 287    |  71.1% |  89.6% |  -18.5pp
    PR   | Puerto Rico          | arin     | 124    |  31.2% |  44.7% |  -13.5pp
    FJ   | Fiji                 | apnic    | 20     |  87.0% | 100.0% |  -13.0pp
    ES   | Spain                | ripencc  | 1168   |  79.3% |  91.7% |  -12.4pp
    MO   | Macao                | apnic    | 14     |  64.5% |  76.9% |  -12.4pp
    RO   | Romania              | ripencc  | 1087   |  82.1% |  94.4% |  -12.3pp
    LA   | Laos                 | apnic    | 42     |  77.3% |  89.4% |  -12.1pp
    NG   | Nigeria              | afrinic  | 266    |  43.7% |  54.5% |  -10.8pp
    LI   | Liechtenstein        | ripencc  | 29     |  78.2% |  88.3% |  -10.1pp
    KR   | South Korea          | apnic    | 1092   |  10.5% |  19.9% |   -9.4pp

    ====================================================================================================
     BIGGEST MOVERS — 24mo WINDOW (IPv6, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 24mo    | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    BS   | Bahamas              | arin     | 14     | 100.0% |   0.7% |  +99.3pp
    CN   | China                | apnic    | 6496   |  97.0% |   1.6% |  +95.4pp
    IS   | Iceland              | ripencc  | 87     |  91.1% |  24.3% |  +66.8pp
    SD   | Sudan                | afrinic  | 11     |  80.0% |  14.3% |  +65.7pp
    JP   | Japan                | apnic    | 980    |  82.6% |  17.3% |  +65.3pp
    JM   | Jamaica              | arin     | 15     |  66.7% |  10.7% |  +56.0pp
    FJ   | Fiji                 | apnic    | 20     |  87.0% |  33.3% |  +53.7pp
    GH   | Ghana                | afrinic  | 103    |  91.1% |  37.7% |  +53.4pp
    MC   | Monaco               | ripencc  | 5      |  87.0% |  43.8% |  +43.2pp
    UZ   | Uzbekistan           | ripencc  | 133    |  82.0% |  42.2% |  +39.8pp
    SC   | Seychelles           | ripencc  | 88     |  80.9% |  42.7% |  +38.2pp
    BM   | Bermuda              | arin     | 23     |  78.3% |  41.7% |  +36.6pp
    AZ   | Azerbaijan           | ripencc  | 123    |  89.2% |  52.9% |  +36.3pp
    SO   | Somalia              | afrinic  | 22     |  85.2% |  50.0% |  +35.2pp
    TT   | Trinidad and Tobago  | lacnic   | 16     |  65.8% |  31.2% |  +34.6pp
    Decliners:
    CD   | Congo, The Democrati | afrinic  | 51     |  26.6% |  83.9% |  -57.3pp
    KE   | Kenya                | afrinic  | 250    |  32.7% |  84.6% |  -51.9pp
    TK   | Tokelau              | ripencc  | 3      |   7.7% |  50.0% |  -42.3pp
    VI   | Virgin Islands, U.S. | arin     | 12     |  45.9% |  85.7% |  -39.8pp
    MU   | Mauritius            | afrinic  | 42     |   1.8% |  40.0% |  -38.2pp
    MA   | Morocco              | afrinic  | 33     |  38.7% |  72.1% |  -33.4pp
    PR   | Puerto Rico          | arin     | 124    |  31.2% |  57.4% |  -26.2pp
    BT   | Bhutan               | apnic    | 43     |  72.7% |  98.6% |  -25.9pp
    MO   | Macao                | apnic    | 14     |  64.5% |  89.3% |  -24.8pp
    TZ   | Tanzania             | afrinic  | 116    |  31.6% |  51.9% |  -20.3pp
    AL   | Albania              | ripencc  | 133    |  79.7% |  97.6% |  -17.9pp
    MZ   | Mozambique           | afrinic  | 31     |  47.8% |  63.6% |  -15.8pp
    LA   | Laos                 | apnic    | 42     |  77.3% |  92.9% |  -15.6pp
    IL   | Israel               | ripencc  | 387    |  72.4% |  86.1% |  -13.7pp
    NG   | Nigeria              | afrinic  | 266    |  43.7% |  57.3% |  -13.6pp

    ====================================================================================================
     SPOTLIGHT: CHINA (CN)
    ====================================================================================================
    ASNs: 6496  |  RIR: apnic
    IPv4:
      Now  : 88.5% of IPv4 route objects covered by a valid ROA
      3mo  : 89.3% of IPv4 route objects covered by a valid ROA
      6mo  : 70.8% of IPv4 route objects covered by a valid ROA
      12mo : 4.0% of IPv4 route objects covered by a valid ROA
      24mo : 3.0% of IPv4 route objects covered by a valid ROA
    IPv6:
      Now  : 97.0% of IPv6 route objects covered by a valid ROA
      3mo  : 97.2% of IPv6 route objects covered by a valid ROA
      6mo  : 82.7% of IPv6 route objects covered by a valid ROA
      12mo : 2.3% of IPv6 route objects covered by a valid ROA
      24mo : 1.6% of IPv6 route objects covered by a valid ROA
