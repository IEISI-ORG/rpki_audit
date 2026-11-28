    [*] Fetching APNIC Labs ROA-coverage snapshots...
        - Now   (reported date 28/11/2026): 278 countries/regions
        - 3mo   (reported date 29/08/2026): 278 countries/regions
        - 6mo   (reported date 29/05/2026): 279 countries/regions
        - 12mo  (reported date 29/11/2025): 279 countries/regions
        - 24mo  (reported date 29/11/2024): 279 countries/regions

    ====================================================================================================
     GLOBAL ROA COVERAGE TREND (IPv4 Route Objects, % Valid)
    ====================================================================================================
    Period   | Reported Date  | % Valid  | Total Route Objects
    ------------------------------------------------------------
    Now      | 28/11/2026     |   69.2% |  1,317,027
    3mo      | 29/08/2026     |   67.7% |  1,268,687
    6mo      | 29/05/2026     |   62.5% |  1,274,131
    12mo     | 29/11/2025     |   56.6% |  1,222,816
    24mo     | 29/11/2024     |   48.6% |  1,201,046

    ====================================================================================================
     GLOBAL ROA COVERAGE TREND (IPv6 Route Objects, % Valid)
    ====================================================================================================
    Period   | Reported Date  | % Valid  | Total Route Objects
    ------------------------------------------------------------
    Now      | 28/11/2026     |   76.5% |    324,584
    3mo      | 29/08/2026     |   76.0% |    308,184
    6mo      | 29/05/2026     |   70.7% |    308,203
    12mo     | 29/11/2025     |   60.5% |    293,800
    24mo     | 29/11/2024     |   55.4% |    264,255

    NOTE: IPv4 and IPv6 are reported separately because they are measured
    separately by APNIC and can diverge significantly per network — do not
    average or add them into one 'global ROA coverage' number.

    ====================================================================================================
     RIR ROA COVERAGE TREND (IPv4 Route Objects, % Valid, weighted by route-object count)
    ====================================================================================================
    RIR        | ASNs (now) |     Now |     3mo |     6mo |    12mo |    24mo
    -------------------------------------------------------------------------
    afrinic    | 2,475      |   67.7% |   63.6% |   61.5% |   38.6% |   17.2%
    apnic      | 31,527     |   77.5% |   76.3% |   64.8% |   54.3% |   51.3%
    arin       | 35,741     |   54.9% |   53.1% |   49.6% |   46.4% |   34.8%
    lacnic     | 13,903     |   69.3% |   68.0% |   60.9% |   59.9% |   54.8%
    ripencc    | 38,610     |   75.9% |   74.2% |   74.4% |   69.3% |   63.5%

    ====================================================================================================
     RIR ROA COVERAGE TREND (IPv6 Route Objects, % Valid, weighted by route-object count)
    ====================================================================================================
    RIR        | ASNs (now) |     Now |     3mo |     6mo |    12mo |    24mo
    -------------------------------------------------------------------------
    afrinic    | 2,475      |   46.6% |   41.6% |   38.5% |   35.7% |   55.1%
    apnic      | 31,527     |   84.0% |   84.8% |   72.4% |   49.2% |   40.4%
    arin       | 35,741     |   74.2% |   76.7% |   76.2% |   69.6% |   61.1%
    lacnic     | 13,903     |   68.0% |   62.7% |   60.6% |   57.4% |   54.4%
    ripencc    | 38,610     |   79.3% |   79.9% |   78.3% |   77.5% |   76.4%

    [+] Full per-country trend data (IPv4 + IPv6) saved to roa_signing_trends.csv

    ====================================================================================================
     BIGGEST MOVERS — 3mo WINDOW (IPv4, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 3mo     | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    BS   | Bahamas              | arin     | 14     |  72.3% |  26.2% |  +46.1pp
    TJ   | Tajikistan           | ripencc  | 44     |  84.3% |  40.3% |  +44.0pp
    VG   | Virgin Islands, Brit | ripencc  | 51     |  79.3% |  45.9% |  +33.4pp
    MG   | Madagascar           | afrinic  | 7      |  73.3% |  46.1% |  +27.2pp
    TL   | Timor-Leste          | apnic    | 21     |  96.3% |  70.6% |  +25.7pp
    AS   | American Samoa       | apnic    | 2      |  42.5% |  18.9% |  +23.6pp
    SL   | Sierra Leone         | afrinic  | 22     |  81.0% |  58.3% |  +22.7pp
    SK   | Slovakia             | ripencc  | 228    |  64.1% |  43.4% |  +20.7pp
    IT   | Italy                | ripencc  | 1321   |  69.9% |  50.8% |  +19.1pp
    KE   | Kenya                | afrinic  | 250    |  77.9% |  60.4% |  +17.5pp
    LR   | Liberia              | afrinic  | 15     |  59.6% |  42.9% |  +16.7pp
    CD   | Congo, The Democrati | afrinic  | 51     |  55.4% |  39.6% |  +15.8pp
    SS   | South Sudan          | afrinic  | 20     |  72.6% |  57.3% |  +15.3pp
    CK   | Cook Islands         | apnic    | 2      | 100.0% |  85.7% |  +14.3pp
    MA   | Morocco              | afrinic  | 33     |  15.0% |   3.8% |  +11.2pp
    Decliners:
    GT   | Guatemala            | lacnic   | 79     |  53.0% |  81.3% |  -28.3pp
    BQ   | Bonaire, Sint Eustat | lacnic   | 6      |  80.4% |  97.2% |  -16.8pp
    ST   | Sao Tome and Princip | afrinic  | 2      |  76.2% |  83.3% |   -7.1pp
    SD   | Sudan                | afrinic  | 11     |  36.0% |  42.7% |   -6.7pp
    DK   | Denmark              | ripencc  | 468    |  55.3% |  61.2% |   -5.9pp
    VE   | Venezuela            | lacnic   | 266    |  89.8% |  95.1% |   -5.3pp
    MU   | Mauritius            | afrinic  | 42     |  77.3% |  81.8% |   -4.5pp
    MD   | Moldova              | ripencc  | 207    |  85.5% |  90.0% |   -4.5pp
    TG   | Togo                 | afrinic  | 11     |  59.2% |  63.3% |   -4.1pp
    VC   | Saint Vincent and th | arin     | 6      |  38.2% |  42.0% |   -3.8pp
    DJ   | Djibouti             | afrinic  | 4      |  93.7% |  97.3% |   -3.6pp
    AE   | United Arab Emirates | ripencc  | 220    |  81.6% |  85.1% |   -3.5pp
    AG   | Antigua and Barbuda  | arin     | 18     |  20.0% |  23.3% |   -3.3pp
    SC   | Seychelles           | ripencc  | 88     |  81.0% |  83.8% |   -2.8pp
    AW   | Aruba                | lacnic   | 3      |  97.8% | 100.0% |   -2.2pp

    ====================================================================================================
     BIGGEST MOVERS — 6mo WINDOW (IPv4, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 6mo     | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    ST   | Sao Tome and Princip | afrinic  | 2      |  76.2% |   5.9% |  +70.3pp
    TG   | Togo                 | afrinic  | 11     |  59.2% |   9.8% |  +49.4pp
    BS   | Bahamas              | arin     | 14     |  72.3% |  26.4% |  +45.9pp
    TJ   | Tajikistan           | ripencc  | 44     |  84.3% |  41.6% |  +42.7pp
    JE   | Jersey               | ripencc  | 13     |  92.2% |  54.1% |  +38.1pp
    CN   | China                | apnic    | 6493   |  88.5% |  50.7% |  +37.8pp
    TT   | Trinidad and Tobago  | lacnic   | 16     |  91.5% |  54.6% |  +36.9pp
    KI   | Kiribati             | apnic    | 6      | 100.0% |  63.2% |  +36.8pp
    VG   | Virgin Islands, Brit | ripencc  | 51     |  79.3% |  45.5% |  +33.8pp
    MX   | Mexico               | lacnic   | 671    |  75.5% |  44.0% |  +31.5pp
    MT   | Malta                | ripencc  | 52     |  56.2% |  25.7% |  +30.5pp
    MG   | Madagascar           | afrinic  | 7      |  73.3% |  46.2% |  +27.1pp
    TL   | Timor-Leste          | apnic    | 21     |  96.3% |  70.1% |  +26.2pp
    SL   | Sierra Leone         | afrinic  | 22     |  81.0% |  55.7% |  +25.3pp
    SO   | Somalia              | afrinic  | 22     |  84.5% |  59.9% |  +24.6pp
    Decliners:
    ME   | Montenegro           | ripencc  | 30     |  48.8% |  84.2% |  -35.4pp
    GT   | Guatemala            | lacnic   | 79     |  53.0% |  82.8% |  -29.8pp
    YT   | Mayotte              | afrinic  | 1      |  65.0% |  76.7% |  -11.7pp
    SD   | Sudan                | afrinic  | 11     |  36.0% |  45.6% |   -9.6pp
    MP   | Northern Mariana Isl | apnic    | 2      |  92.7% | 100.0% |   -7.3pp
    SC   | Seychelles           | ripencc  | 88     |  81.0% |  87.6% |   -6.6pp
    KY   | Cayman Islands       | arin     | 18     |  47.7% |  54.2% |   -6.5pp
    MK   | North Macedonia      | ripencc  | 69     |  45.2% |  51.7% |   -6.5pp
    UZ   | Uzbekistan           | ripencc  | 133    |  72.6% |  79.0% |   -6.4pp
    DK   | Denmark              | ripencc  | 468    |  55.3% |  61.4% |   -6.1pp
    MU   | Mauritius            | afrinic  | 42     |  77.3% |  82.5% |   -5.2pp
    VE   | Venezuela            | lacnic   | 266    |  89.8% |  94.5% |   -4.7pp
    KM   | Comoros              | afrinic  | 4      |  74.3% |  78.6% |   -4.3pp
    AE   | United Arab Emirates | ripencc  | 220    |  81.6% |  85.9% |   -4.3pp
    MD   | Moldova              | ripencc  | 207    |  85.5% |  89.6% |   -4.1pp

    ====================================================================================================
     BIGGEST MOVERS — 12mo WINDOW (IPv4, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 12mo    | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    DJ   | Djibouti             | afrinic  | 4      |  93.7% |   2.9% |  +90.8pp
    EG   | Egypt                | afrinic  | 87     |  95.7% |   9.7% |  +86.0pp
    CN   | China                | apnic    | 6493   |  88.5% |   3.9% |  +84.6pp
    ST   | Sao Tome and Princip | afrinic  | 2      |  76.2% |   3.1% |  +73.1pp
    BJ   | Benin                | afrinic  | 16     |  72.9% |   5.5% |  +67.4pp
    SO   | Somalia              | afrinic  | 22     |  84.5% |  19.1% |  +65.4pp
    CM   | Cameroon             | afrinic  | 30     |  94.7% |  34.6% |  +60.1pp
    HT   | Haiti                | lacnic   | 11     |  59.8% |   3.0% |  +56.8pp
    TJ   | Tajikistan           | ripencc  | 44     |  84.3% |  30.8% |  +53.5pp
    JE   | Jersey               | ripencc  | 13     |  92.2% |  42.0% |  +50.2pp
    BS   | Bahamas              | arin     | 14     |  72.3% |  27.0% |  +45.3pp
    KI   | Kiribati             | apnic    | 6      | 100.0% |  56.2% |  +43.8pp
    TT   | Trinidad and Tobago  | lacnic   | 16     |  91.5% |  55.0% |  +36.5pp
    MX   | Mexico               | lacnic   | 671    |  75.5% |  41.3% |  +34.2pp
    VG   | Virgin Islands, Brit | ripencc  | 51     |  79.3% |  46.1% |  +33.2pp
    Decliners:
    CV   | Cabo Verde           | afrinic  | 8      |  35.4% |  85.5% |  -50.1pp
    GT   | Guatemala            | lacnic   | 79     |  53.0% |  90.6% |  -37.6pp
    IE   | Ireland              | ripencc  | 287    |  63.4% |  78.1% |  -14.7pp
    AO   | Angola               | afrinic  | 70     |  50.4% |  60.8% |  -10.4pp
    BF   | Burkina Faso         | afrinic  | 30     |  81.6% |  90.4% |   -8.8pp
    KY   | Cayman Islands       | arin     | 18     |  47.7% |  55.9% |   -8.2pp
    PY   | Paraguay             | lacnic   | 118    |  75.8% |  83.9% |   -8.1pp
    DK   | Denmark              | ripencc  | 468    |  55.3% |  63.1% |   -7.8pp
    MU   | Mauritius            | afrinic  | 42     |  77.3% |  84.1% |   -6.8pp
    GL   | Greenland            | ripencc  | 1      |  76.5% |  83.3% |   -6.8pp
    KM   | Comoros              | afrinic  | 4      |  74.3% |  80.8% |   -6.5pp
    MP   | Northern Mariana Isl | apnic    | 2      |  92.7% |  98.1% |   -5.4pp
    TG   | Togo                 | afrinic  | 11     |  59.2% |  64.1% |   -4.9pp
    MD   | Moldova              | ripencc  | 207    |  85.5% |  90.3% |   -4.8pp
    AE   | United Arab Emirates | ripencc  | 220    |  81.6% |  85.6% |   -4.0pp

    ====================================================================================================
     BIGGEST MOVERS — 24mo WINDOW (IPv4, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 24mo    | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    CK   | Cook Islands         | apnic    | 2      | 100.0% |   5.3% |  +94.7pp
    DJ   | Djibouti             | afrinic  | 4      |  93.7% |   1.0% |  +92.7pp
    EG   | Egypt                | afrinic  | 87     |  95.7% |   7.4% |  +88.3pp
    CN   | China                | apnic    | 6493   |  88.5% |   3.0% |  +85.5pp
    ST   | Sao Tome and Princip | afrinic  | 2      |  76.2% |   0.0% |  +76.2pp
    IS   | Iceland              | ripencc  | 87     |  75.5% |   1.8% |  +73.7pp
    CI   | Côte d'Ivoire        | afrinic  | 26     |  95.0% |  21.3% |  +73.7pp
    SO   | Somalia              | afrinic  | 22     |  84.5% |  13.0% |  +71.5pp
    BJ   | Benin                | afrinic  | 16     |  72.9% |   3.4% |  +69.5pp
    JE   | Jersey               | ripencc  | 13     |  92.2% |  25.3% |  +66.9pp
    ZA   | South Africa         | afrinic  | 751    |  73.6% |  10.5% |  +63.1pp
    TJ   | Tajikistan           | ripencc  | 44     |  84.3% |  23.4% |  +60.9pp
    ML   | Mali                 | afrinic  | 8      |  83.3% |  24.5% |  +58.8pp
    HT   | Haiti                | lacnic   | 11     |  59.8% |   2.3% |  +57.5pp
    LR   | Liberia              | afrinic  | 15     |  59.6% |   8.3% |  +51.3pp
    Decliners:
    CV   | Cabo Verde           | afrinic  | 8      |  35.4% |  83.0% |  -47.6pp
    GT   | Guatemala            | lacnic   | 79     |  53.0% |  83.1% |  -30.1pp
    SD   | Sudan                | afrinic  | 11     |  36.0% |  62.3% |  -26.3pp
    KM   | Comoros              | afrinic  | 4      |  74.3% |  90.5% |  -16.2pp
    PE   | Peru                 | lacnic   | 231    |  35.8% |  50.0% |  -14.2pp
    IE   | Ireland              | ripencc  | 287    |  63.4% |  75.8% |  -12.4pp
    PY   | Paraguay             | lacnic   | 118    |  75.8% |  83.6% |   -7.8pp
    AO   | Angola               | afrinic  | 70     |  50.4% |  57.7% |   -7.3pp
    ME   | Montenegro           | ripencc  | 30     |  48.8% |  55.4% |   -6.6pp
    AE   | United Arab Emirates | ripencc  | 220    |  81.6% |  87.7% |   -6.1pp
    MD   | Moldova              | ripencc  | 207    |  85.5% |  91.2% |   -5.7pp
    CG   | Congo                | afrinic  | 13     |  16.2% |  21.6% |   -5.4pp
    ZM   | Zambia               | afrinic  | 21     |  47.7% |  52.8% |   -5.1pp
    BF   | Burkina Faso         | afrinic  | 30     |  81.6% |  86.2% |   -4.6pp
    VU   | Vanuatu              | apnic    | 14     |  91.5% |  95.8% |   -4.3pp

    ====================================================================================================
     BIGGEST MOVERS — 3mo WINDOW (IPv6, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 3mo     | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    BS   | Bahamas              | arin     | 14     | 100.0% |   6.2% |  +93.8pp
    ZW   | Zimbabwe             | afrinic  | 27     |  58.8% |  15.5% |  +43.3pp
    CL   | Chile                | lacnic   | 405    |  92.9% |  65.5% |  +27.4pp
    TJ   | Tajikistan           | ripencc  | 44     |  81.2% |  55.6% |  +25.6pp
    ZA   | South Africa         | afrinic  | 751    |  54.9% |  34.4% |  +20.5pp
    AZ   | Azerbaijan           | ripencc  | 122    |  89.2% |  70.8% |  +18.4pp
    MX   | Mexico               | lacnic   | 671    |  81.3% |  63.4% |  +17.9pp
    PH   | Philippines          | apnic    | 676    |  85.3% |  73.5% |  +11.8pp
    KH   | Cambodia             | apnic    | 142    |  96.5% |  85.7% |  +10.8pp
    RO   | Romania              | ripencc  | 1087   |  82.1% |  71.7% |  +10.4pp
    MM   | Myanmar              | apnic    | 172    |  99.0% |  90.1% |   +8.9pp
    MY   | Malaysia             | apnic    | 406    |  55.2% |  46.3% |   +8.9pp
    OM   | Oman                 | ripencc  | 26     |  59.3% |  50.8% |   +8.5pp
    AO   | Angola               | afrinic  | 70     |  89.0% |  81.1% |   +7.9pp
    NZ   | New Zealand          | apnic    | 699    |  72.4% |  65.9% |   +6.5pp
    Decliners:
    HK   | Hong Kong            | apnic    | 1404   |  47.7% |  80.8% |  -33.1pp
    TK   | Tokelau              | ripencc  | 3      |   7.7% |  33.3% |  -25.6pp
    AL   | Albania              | ripencc  | 133    |  79.7% |  97.8% |  -18.1pp
    LA   | Laos                 | apnic    | 42     |  77.3% |  94.4% |  -17.1pp
    VG   | Virgin Islands, Brit | ripencc  | 51     |  74.4% |  88.8% |  -14.4pp
    VI   | Virgin Islands, U.S. | arin     | 12     |  45.9% |  59.1% |  -13.2pp
    KZ   | Kazakhstan           | ripencc  | 274    |  39.0% |  49.6% |  -10.6pp
    PT   | Portugal             | ripencc  | 166    |  86.3% |  93.6% |   -7.3pp
    GE   | Georgia              | ripencc  | 177    |  83.9% |  90.9% |   -7.0pp
    MW   | Malawi               | afrinic  | 30     |  76.7% |  82.4% |   -5.7pp
    KG   | Kyrgyzstan           | ripencc  | 72     |  86.4% |  91.3% |   -4.9pp
    MC   | Monaco               | ripencc  | 5      |  87.0% |  91.7% |   -4.7pp
    BB   | Barbados             | arin     | 10     |  13.6% |  18.2% |   -4.6pp
    HN   | Honduras             | lacnic   | 111    |  91.2% |  95.6% |   -4.4pp
    MA   | Morocco              | afrinic  | 33     |  38.7% |  43.1% |   -4.4pp

    ====================================================================================================
     BIGGEST MOVERS — 6mo WINDOW (IPv6, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 6mo     | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    BS   | Bahamas              | arin     | 14     | 100.0% |   6.2% |  +93.8pp
    RO   | Romania              | ripencc  | 1087   |  82.1% |  31.9% |  +50.2pp
    ZW   | Zimbabwe             | afrinic  | 27     |  58.8% |   9.5% |  +49.3pp
    TH   | Thailand             | apnic    | 622    |  92.4% |  58.8% |  +33.6pp
    TJ   | Tajikistan           | ripencc  | 44     |  81.2% |  47.8% |  +33.4pp
    CL   | Chile                | lacnic   | 405    |  92.9% |  65.7% |  +27.2pp
    ZA   | South Africa         | afrinic  | 751    |  54.9% |  30.2% |  +24.7pp
    BD   | Bangladesh           | apnic    | 2042   |  87.5% |  64.5% |  +23.0pp
    CN   | China                | apnic    | 6493   |  97.0% |  75.0% |  +22.0pp
    MX   | Mexico               | lacnic   | 671    |  81.3% |  59.4% |  +21.9pp
    MA   | Morocco              | afrinic  | 33     |  38.7% |  21.6% |  +17.1pp
    SD   | Sudan                | afrinic  | 11     |  80.0% |  63.6% |  +16.4pp
    AZ   | Azerbaijan           | ripencc  | 122    |  89.2% |  73.4% |  +15.8pp
    UG   | Uganda               | afrinic  | 59     |  90.1% |  75.5% |  +14.6pp
    KH   | Cambodia             | apnic    | 142    |  96.5% |  83.5% |  +13.0pp
    Decliners:
    OM   | Oman                 | ripencc  | 26     |  59.3% |  90.9% |  -31.6pp
    MT   | Malta                | ripencc  | 52     |  44.8% |  72.7% |  -27.9pp
    TK   | Tokelau              | ripencc  | 3      |   7.7% |  33.3% |  -25.6pp
    VI   | Virgin Islands, U.S. | arin     | 12     |  45.9% |  66.7% |  -20.8pp
    AL   | Albania              | ripencc  | 133    |  79.7% |  97.3% |  -17.6pp
    PR   | Puerto Rico          | arin     | 124    |  31.2% |  45.7% |  -14.5pp
    LA   | Laos                 | apnic    | 42     |  77.3% |  91.2% |  -13.9pp
    FJ   | Fiji                 | apnic    | 20     |  87.0% | 100.0% |  -13.0pp
    MC   | Monaco               | ripencc  | 5      |  87.0% | 100.0% |  -13.0pp
    SC   | Seychelles           | ripencc  | 88     |  80.9% |  93.9% |  -13.0pp
    MO   | Macao                | apnic    | 15     |  64.5% |  74.7% |  -10.2pp
    KG   | Kyrgyzstan           | ripencc  | 72     |  86.4% |  95.0% |   -8.6pp
    KZ   | Kazakhstan           | ripencc  | 274    |  39.0% |  46.8% |   -7.8pp
    PT   | Portugal             | ripencc  | 166    |  86.3% |  93.3% |   -7.0pp
    UZ   | Uzbekistan           | ripencc  | 133    |  82.0% |  88.9% |   -6.9pp

    ====================================================================================================
     BIGGEST MOVERS — 12mo WINDOW (IPv6, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 12mo    | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    BS   | Bahamas              | arin     | 14     | 100.0% |   4.5% |  +95.5pp
    CN   | China                | apnic    | 6493   |  97.0% |   2.3% |  +94.7pp
    SO   | Somalia              | afrinic  | 22     |  85.2% |  21.4% |  +63.8pp
    SD   | Sudan                | afrinic  | 11     |  80.0% |  27.3% |  +52.7pp
    JM   | Jamaica              | arin     | 15     |  66.7% |  28.1% |  +38.6pp
    TJ   | Tajikistan           | ripencc  | 44     |  81.2% |  43.5% |  +37.7pp
    CL   | Chile                | lacnic   | 405    |  92.9% |  65.9% |  +27.0pp
    MX   | Mexico               | lacnic   | 671    |  81.3% |  59.6% |  +21.7pp
    AO   | Angola               | afrinic  | 70     |  89.0% |  67.6% |  +21.4pp
    MA   | Morocco              | afrinic  | 33     |  38.7% |  17.8% |  +20.9pp
    PH   | Philippines          | apnic    | 676    |  85.3% |  64.6% |  +20.7pp
    AZ   | Azerbaijan           | ripencc  | 122    |  89.2% |  70.3% |  +18.9pp
    SC   | Seychelles           | ripencc  | 88     |  80.9% |  62.7% |  +18.2pp
    BM   | Bermuda              | arin     | 23     |  78.3% |  61.9% |  +16.4pp
    ZM   | Zambia               | afrinic  | 21     | 100.0% |  84.6% |  +15.4pp
    Decliners:
    KE   | Kenya                | afrinic  | 250    |  32.7% |  80.1% |  -47.4pp
    TK   | Tokelau              | ripencc  | 3      |   7.7% |  42.9% |  -35.2pp
    BT   | Bhutan               | apnic    | 43     |  72.7% |  98.9% |  -26.2pp
    VI   | Virgin Islands, U.S. | arin     | 12     |  45.9% |  69.0% |  -23.1pp
    AL   | Albania              | ripencc  | 133    |  79.7% |  98.4% |  -18.7pp
    IE   | Ireland              | ripencc  | 287    |  71.1% |  88.6% |  -17.5pp
    FJ   | Fiji                 | apnic    | 20     |  87.0% | 100.0% |  -13.0pp
    ES   | Spain                | ripencc  | 1169   |  79.3% |  91.7% |  -12.4pp
    MO   | Macao                | apnic    | 15     |  64.5% |  76.7% |  -12.2pp
    RO   | Romania              | ripencc  | 1087   |  82.1% |  94.3% |  -12.2pp
    LA   | Laos                 | apnic    | 42     |  77.3% |  89.4% |  -12.1pp
    NG   | Nigeria              | afrinic  | 266    |  43.7% |  53.8% |  -10.1pp
    LI   | Liechtenstein        | ripencc  | 29     |  78.2% |  88.0% |   -9.8pp
    KR   | South Korea          | apnic    | 1089   |  10.5% |  19.8% |   -9.3pp
    HK   | Hong Kong            | apnic    | 1404   |  47.7% |  56.6% |   -8.9pp

    ====================================================================================================
     BIGGEST MOVERS — 24mo WINDOW (IPv6, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 24mo    | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    BS   | Bahamas              | arin     | 14     | 100.0% |   0.7% |  +99.3pp
    CN   | China                | apnic    | 6493   |  97.0% |   1.6% |  +95.4pp
    IS   | Iceland              | ripencc  | 87     |  91.1% |  24.8% |  +66.3pp
    SD   | Sudan                | afrinic  | 11     |  80.0% |  14.3% |  +65.7pp
    JP   | Japan                | apnic    | 980    |  82.6% |  17.2% |  +65.4pp
    JM   | Jamaica              | arin     | 15     |  66.7% |  10.7% |  +56.0pp
    FJ   | Fiji                 | apnic    | 20     |  87.0% |  33.3% |  +53.7pp
    GH   | Ghana                | afrinic  | 103    |  91.1% |  37.7% |  +53.4pp
    UZ   | Uzbekistan           | ripencc  | 133    |  82.0% |  42.2% |  +39.8pp
    AZ   | Azerbaijan           | ripencc  | 122    |  89.2% |  50.9% |  +38.3pp
    MC   | Monaco               | ripencc  | 5      |  87.0% |  50.0% |  +37.0pp
    BM   | Bermuda              | arin     | 23     |  78.3% |  41.7% |  +36.6pp
    SC   | Seychelles           | ripencc  | 88     |  80.9% |  45.0% |  +35.9pp
    SO   | Somalia              | afrinic  | 22     |  85.2% |  50.0% |  +35.2pp
    CL   | Chile                | lacnic   | 405    |  92.9% |  58.6% |  +34.3pp
    Decliners:
    CD   | Congo, The Democrati | afrinic  | 51     |  26.6% |  83.9% |  -57.3pp
    KE   | Kenya                | afrinic  | 250    |  32.7% |  85.0% |  -52.3pp
    TK   | Tokelau              | ripencc  | 3      |   7.7% |  50.0% |  -42.3pp
    VI   | Virgin Islands, U.S. | arin     | 12     |  45.9% |  85.7% |  -39.8pp
    MU   | Mauritius            | afrinic  | 42     |   1.8% |  38.2% |  -36.4pp
    MA   | Morocco              | afrinic  | 33     |  38.7% |  75.0% |  -36.3pp
    MO   | Macao                | apnic    | 15     |  64.5% |  92.6% |  -28.1pp
    BT   | Bhutan               | apnic    | 43     |  72.7% |  98.6% |  -25.9pp
    PR   | Puerto Rico          | arin     | 124    |  31.2% |  53.8% |  -22.6pp
    MT   | Malta                | ripencc  | 52     |  44.8% |  66.7% |  -21.9pp
    TZ   | Tanzania             | afrinic  | 116    |  31.6% |  50.0% |  -18.4pp
    AL   | Albania              | ripencc  | 133    |  79.7% |  97.6% |  -17.9pp
    MZ   | Mozambique           | afrinic  | 31     |  47.8% |  63.6% |  -15.8pp
    LA   | Laos                 | apnic    | 42     |  77.3% |  92.9% |  -15.6pp
    NG   | Nigeria              | afrinic  | 266    |  43.7% |  58.1% |  -14.4pp

    ====================================================================================================
     SPOTLIGHT: CHINA (CN)
    ====================================================================================================
    ASNs: 6493  |  RIR: apnic
    IPv4:
      Now  : 88.5% of IPv4 route objects covered by a valid ROA
      3mo  : 89.1% of IPv4 route objects covered by a valid ROA
      6mo  : 50.7% of IPv4 route objects covered by a valid ROA
      12mo : 3.9% of IPv4 route objects covered by a valid ROA
      24mo : 3.0% of IPv4 route objects covered by a valid ROA
    IPv6:
      Now  : 97.0% of IPv6 route objects covered by a valid ROA
      3mo  : 97.5% of IPv6 route objects covered by a valid ROA
      6mo  : 75.0% of IPv6 route objects covered by a valid ROA
      12mo : 2.3% of IPv6 route objects covered by a valid ROA
      24mo : 1.6% of IPv6 route objects covered by a valid ROA
