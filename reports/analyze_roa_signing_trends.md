    [*] Fetching APNIC Labs ROA-coverage snapshots...
        - Now   (reported date 06/12/2026): 278 countries/regions
        - 3mo   (reported date 13/09/2026): 278 countries/regions
        - 6mo   (reported date 13/06/2026): 279 countries/regions
        - 12mo  (reported date 13/12/2025): 0 countries/regions
        - 24mo  (reported date 13/12/2024): 279 countries/regions

    ====================================================================================================
     GLOBAL ROA COVERAGE TREND (IPv4 Route Objects, % Valid)
    ====================================================================================================
    Period   | Reported Date  | % Valid  | Total Route Objects
    ------------------------------------------------------------
    Now      | 06/12/2026     |   69.4% |  1,319,710
    3mo      | 13/09/2026     |   67.8% |  1,282,289
    6mo      | 13/06/2026     |   64.7% |  1,268,999
    12mo     | 13/12/2025     |     n/a |        n/a
    24mo     | 13/12/2024     |   48.8% |  1,199,899

    ====================================================================================================
     GLOBAL ROA COVERAGE TREND (IPv6 Route Objects, % Valid)
    ====================================================================================================
    Period   | Reported Date  | % Valid  | Total Route Objects
    ------------------------------------------------------------
    Now      | 06/12/2026     |   77.1% |    327,103
    3mo      | 13/09/2026     |   75.1% |    310,286
    6mo      | 13/06/2026     |   73.6% |    309,007
    12mo     | 13/12/2025     |     n/a |        n/a
    24mo     | 13/12/2024     |   54.9% |    266,291

    NOTE: IPv4 and IPv6 are reported separately because they are measured
    separately by APNIC and can diverge significantly per network — do not
    average or add them into one 'global ROA coverage' number.

    ====================================================================================================
     RIR ROA COVERAGE TREND (IPv4 Route Objects, % Valid, weighted by route-object count)
    ====================================================================================================
    RIR        | ASNs (now) |     Now |     3mo |     6mo |    12mo |    24mo
    -------------------------------------------------------------------------
    afrinic    | 2,405      |   67.6% |   65.3% |   61.2% |     n/a |   17.2%
    apnic      | 31,193     |   77.4% |   76.1% |   71.3% |     n/a |   52.4%
    arin       | 36,792     |   55.2% |   53.3% |   50.9% |     n/a |   35.3%
    lacnic     | 13,814     |   69.3% |   68.3% |   61.0% |     n/a |   54.5%
    ripencc    | 38,180     |   76.2% |   74.4% |   74.3% |     n/a |   63.2%

    ====================================================================================================
     RIR ROA COVERAGE TREND (IPv6 Route Objects, % Valid, weighted by route-object count)
    ====================================================================================================
    RIR        | ASNs (now) |     Now |     3mo |     6mo |    12mo |    24mo
    -------------------------------------------------------------------------
    afrinic    | 2,405      |   46.5% |   41.2% |   38.2% |     n/a |   43.2%
    apnic      | 31,193     |   84.0% |   83.4% |   80.7% |     n/a |   40.5%
    arin       | 36,792     |   76.4% |   77.0% |   76.3% |     n/a |   60.9%
    lacnic     | 13,814     |   68.2% |   62.9% |   61.2% |     n/a |   54.0%
    ripencc    | 38,180     |   80.1% |   77.6% |   77.4% |     n/a |   75.2%

    [+] Full per-country trend data (IPv4 + IPv6) saved to roa_signing_trends.csv

    ====================================================================================================
     BIGGEST MOVERS — 3mo WINDOW (IPv4, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 3mo     | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    BS   | Bahamas              | arin     | 13     |  73.1% |  26.2% |  +46.9pp
    TJ   | Tajikistan           | ripencc  | 44     |  84.4% |  40.4% |  +44.0pp
    VG   | Virgin Islands, Brit | ripencc  | 27     |  80.3% |  44.8% |  +35.5pp
    MG   | Madagascar           | afrinic  | 7      |  73.3% |  45.3% |  +28.0pp
    TL   | Timor-Leste          | apnic    | 18     |  96.3% |  70.6% |  +25.7pp
    AS   | American Samoa       | apnic    | 0      |  42.5% |  18.7% |  +23.8pp
    SL   | Sierra Leone         | afrinic  | 20     |  81.0% |  57.7% |  +23.3pp
    LY   | Libya                | afrinic  | 22     |  80.5% |  58.5% |  +22.0pp
    SK   | Slovakia             | ripencc  | 227    |  65.5% |  45.7% |  +19.8pp
    IT   | Italy                | ripencc  | 1286   |  70.1% |  51.2% |  +18.9pp
    LR   | Liberia              | afrinic  | 10     |  59.6% |  42.9% |  +16.7pp
    SS   | South Sudan          | afrinic  | 17     |  72.6% |  57.7% |  +14.9pp
    CK   | Cook Islands         | apnic    | 1      | 100.0% |  85.7% |  +14.3pp
    TH   | Thailand             | apnic    | 614    |  91.3% |  79.0% |  +12.3pp
    KI   | Kiribati             | apnic    | 6      | 100.0% |  89.5% |  +10.5pp
    Decliners:
    GT   | Guatemala            | lacnic   | 75     |  53.1% |  82.2% |  -29.1pp
    BQ   | Bonaire, Sint Eustat | lacnic   | 5      |  80.4% |  97.2% |  -16.8pp
    YT   | Mayotte              | afrinic  | 1      |  65.0% |  73.1% |   -8.1pp
    ST   | Sao Tome and Princip | afrinic  | 2      |  76.2% |  83.3% |   -7.1pp
    AZ   | Azerbaijan           | ripencc  | 120    |  84.1% |  90.6% |   -6.5pp
    SD   | Sudan                | afrinic  | 10     |  36.1% |  42.4% |   -6.3pp
    DK   | Denmark              | ripencc  | 427    |  55.1% |  60.9% |   -5.8pp
    MU   | Mauritius            | afrinic  | 193    |  76.0% |  81.1% |   -5.1pp
    VE   | Venezuela            | lacnic   | 260    |  90.7% |  95.0% |   -4.3pp
    VC   | Saint Vincent and th | arin     | 5      |  38.2% |  42.0% |   -3.8pp
    DJ   | Djibouti             | afrinic  | 4      |  93.7% |  97.3% |   -3.6pp
    TG   | Togo                 | afrinic  | 7      |  59.2% |  62.8% |   -3.6pp
    AG   | Antigua and Barbuda  | arin     | 14     |  19.4% |  22.6% |   -3.2pp
    VN   | Vietnam              | apnic    | 1039   |  84.3% |  87.3% |   -3.0pp
    MD   | Moldova              | ripencc  | 202    |  87.1% |  90.0% |   -2.9pp

    ====================================================================================================
     BIGGEST MOVERS — 6mo WINDOW (IPv4, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 6mo     | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    ST   | Sao Tome and Princip | afrinic  | 2      |  76.2% |   5.4% |  +70.8pp
    TG   | Togo                 | afrinic  | 7      |  59.2% |  10.3% |  +48.9pp
    TJ   | Tajikistan           | ripencc  | 44     |  84.4% |  36.9% |  +47.5pp
    BS   | Bahamas              | arin     | 13     |  73.1% |  27.1% |  +46.0pp
    TT   | Trinidad and Tobago  | lacnic   | 16     |  91.7% |  53.6% |  +38.1pp
    VG   | Virgin Islands, Brit | ripencc  | 27     |  80.3% |  43.1% |  +37.2pp
    KI   | Kiribati             | apnic    | 6      | 100.0% |  63.2% |  +36.8pp
    JE   | Jersey               | ripencc  | 7      |  92.2% |  55.6% |  +36.6pp
    MX   | Mexico               | lacnic   | 639    |  75.7% |  44.2% |  +31.5pp
    MG   | Madagascar           | afrinic  | 7      |  73.3% |  42.2% |  +31.1pp
    TL   | Timor-Leste          | apnic    | 18     |  96.3% |  70.1% |  +26.2pp
    SL   | Sierra Leone         | afrinic  | 20     |  81.0% |  55.1% |  +25.9pp
    SS   | South Sudan          | afrinic  | 17     |  72.6% |  47.9% |  +24.7pp
    SO   | Somalia              | afrinic  | 22     |  84.5% |  60.1% |  +24.4pp
    AS   | American Samoa       | apnic    | 0      |  42.5% |  19.7% |  +22.8pp
    Decliners:
    GT   | Guatemala            | lacnic   | 75     |  53.1% |  82.8% |  -29.7pp
    YT   | Mayotte              | afrinic  | 1      |  65.0% |  72.7% |   -7.7pp
    MK   | North Macedonia      | ripencc  | 69     |  43.6% |  51.2% |   -7.6pp
    KY   | Cayman Islands       | arin     | 15     |  47.7% |  55.2% |   -7.5pp
    MU   | Mauritius            | afrinic  | 193    |  76.0% |  82.9% |   -6.9pp
    SD   | Sudan                | afrinic  | 10     |  36.1% |  43.0% |   -6.9pp
    SC   | Seychelles           | ripencc  | 85     |  81.9% |  88.4% |   -6.5pp
    DK   | Denmark              | ripencc  | 427    |  55.1% |  61.0% |   -5.9pp
    KM   | Comoros              | afrinic  | 3      |  74.3% |  79.3% |   -5.0pp
    VE   | Venezuela            | lacnic   | 260    |  90.7% |  95.2% |   -4.5pp
    IE   | Ireland              | ripencc  | 232    |  62.4% |  66.8% |   -4.4pp
    UZ   | Uzbekistan           | ripencc  | 129    |  73.8% |  77.7% |   -3.9pp
    DJ   | Djibouti             | afrinic  | 4      |  93.7% |  97.2% |   -3.5pp
    BQ   | Bonaire, Sint Eustat | lacnic   | 5      |  80.4% |  83.8% |   -3.4pp
    MD   | Moldova              | ripencc  | 202    |  87.1% |  90.4% |   -3.3pp

    ====================================================================================================
     BIGGEST MOVERS — 12mo WINDOW (IPv4, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 12mo    | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    Decliners:

    ====================================================================================================
     BIGGEST MOVERS — 24mo WINDOW (IPv4, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 24mo    | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    CK   | Cook Islands         | apnic    | 1      | 100.0% |   5.3% |  +94.7pp
    DJ   | Djibouti             | afrinic  | 4      |  93.7% |   1.0% |  +92.7pp
    EG   | Egypt                | afrinic  | 86     |  95.7% |   7.5% |  +88.2pp
    CN   | China                | apnic    | 6472   |  88.5% |   3.0% |  +85.5pp
    CM   | Cameroon             | afrinic  | 26     |  94.5% |  13.7% |  +80.8pp
    ST   | Sao Tome and Princip | afrinic  | 2      |  76.2% |   0.0% |  +76.2pp
    IS   | Iceland              | ripencc  | 84     |  76.3% |   1.7% |  +74.6pp
    CI   | Côte d'Ivoire        | afrinic  | 22     |  95.0% |  21.4% |  +73.6pp
    SO   | Somalia              | afrinic  | 22     |  84.5% |  13.0% |  +71.5pp
    JE   | Jersey               | ripencc  | 7      |  92.2% |  25.3% |  +66.9pp
    BJ   | Benin                | afrinic  | 16     |  73.0% |   6.1% |  +66.9pp
    ZA   | South Africa         | afrinic  | 724    |  73.3% |  10.8% |  +62.5pp
    TJ   | Tajikistan           | ripencc  | 44     |  84.4% |  23.6% |  +60.8pp
    ML   | Mali                 | afrinic  | 7      |  83.3% |  24.8% |  +58.5pp
    HT   | Haiti                | lacnic   | 11     |  58.4% |   2.3% |  +56.1pp
    Decliners:
    CV   | Cabo Verde           | afrinic  | 7      |  35.4% |  83.0% |  -47.6pp
    GT   | Guatemala            | lacnic   | 75     |  53.1% |  83.3% |  -30.2pp
    SD   | Sudan                | afrinic  | 10     |  36.1% |  59.1% |  -23.0pp
    PE   | Peru                 | lacnic   | 224    |  35.7% |  56.6% |  -20.9pp
    KM   | Comoros              | afrinic  | 3      |  74.3% |  90.5% |  -16.2pp
    IE   | Ireland              | ripencc  | 232    |  62.4% |  75.7% |  -13.3pp
    PY   | Paraguay             | lacnic   | 114    |  75.2% |  85.2% |  -10.0pp
    AO   | Angola               | afrinic  | 56     |  49.9% |  57.6% |   -7.7pp
    VN   | Vietnam              | apnic    | 1039   |  84.3% |  91.2% |   -6.9pp
    ME   | Montenegro           | ripencc  | 31     |  48.6% |  54.9% |   -6.3pp
    CG   | Congo                | afrinic  | 14     |  16.2% |  21.7% |   -5.5pp
    LK   | Sri Lanka            | apnic    | 31     |  93.0% |  98.1% |   -5.1pp
    AE   | United Arab Emirates | ripencc  | 193    |  82.2% |  87.2% |   -5.0pp
    ZM   | Zambia               | afrinic  | 19     |  47.8% |  52.6% |   -4.8pp
    MD   | Moldova              | ripencc  | 202    |  87.1% |  91.7% |   -4.6pp

    ====================================================================================================
     BIGGEST MOVERS — 3mo WINDOW (IPv6, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 3mo     | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    BS   | Bahamas              | arin     | 13     | 100.0% |   5.2% |  +94.8pp
    AE   | United Arab Emirates | ripencc  | 193    |  94.5% |  49.8% |  +44.7pp
    ZW   | Zimbabwe             | afrinic  | 23     |  57.1% |  13.4% |  +43.7pp
    CL   | Chile                | lacnic   | 385    |  93.1% |  64.5% |  +28.6pp
    TJ   | Tajikistan           | ripencc  | 44     |  81.2% |  53.6% |  +27.6pp
    AL   | Albania              | ripencc  | 131    |  95.8% |  71.4% |  +24.4pp
    ZA   | South Africa         | afrinic  | 724    |  53.7% |  34.4% |  +19.3pp
    MX   | Mexico               | lacnic   | 639    |  81.2% |  63.3% |  +17.9pp
    VI   | Virgin Islands, U.S. | arin     | 11     |  73.0% |  60.0% |  +13.0pp
    PH   | Philippines          | apnic    | 664    |  85.6% |  73.2% |  +12.4pp
    KH   | Cambodia             | apnic    | 137    |  96.5% |  84.8% |  +11.7pp
    SD   | Sudan                | afrinic  | 10     |  80.0% |  70.0% |  +10.0pp
    RO   | Romania              | ripencc  | 1059   |  80.2% |  70.7% |   +9.5pp
    AM   | Armenia              | ripencc  | 153    |  94.5% |  85.2% |   +9.3pp
    SA   | Saudi Arabia         | ripencc  | 197    |  94.6% |  85.5% |   +9.1pp
    Decliners:
    ME   | Montenegro           | ripencc  | 31     |  53.8% |  84.6% |  -30.8pp
    TK   | Tokelau              | ripencc  | 2      |   7.7% |  33.3% |  -25.6pp
    LA   | Laos                 | apnic    | 38     |  77.3% |  94.4% |  -17.1pp
    GE   | Georgia              | ripencc  | 162    |  83.6% |  90.9% |   -7.3pp
    CM   | Cameroon             | afrinic  | 26     |  88.9% |  95.7% |   -6.8pp
    PT   | Portugal             | ripencc  | 151    |  88.9% |  94.0% |   -5.1pp
    MA   | Morocco              | afrinic  | 33     |  38.5% |  43.5% |   -5.0pp
    IM   | Isle of Man          | ripencc  | 17     |  71.0% |  75.9% |   -4.9pp
    IE   | Ireland              | ripencc  | 232    |  68.4% |  73.2% |   -4.8pp
    MC   | Monaco               | ripencc  | 4      |  87.0% |  91.3% |   -4.3pp
    KG   | Kyrgyzstan           | ripencc  | 72     |  87.0% |  90.9% |   -3.9pp
    HN   | Honduras             | lacnic   | 102    |  91.4% |  95.0% |   -3.6pp
    PY   | Paraguay             | lacnic   | 114    |  53.4% |  56.9% |   -3.5pp
    SC   | Seychelles           | ripencc  | 85     |  81.0% |  84.0% |   -3.0pp
    IL   | Israel               | ripencc  | 387    |  73.4% |  76.4% |   -3.0pp

    ====================================================================================================
     BIGGEST MOVERS — 6mo WINDOW (IPv6, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 6mo     | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    BS   | Bahamas              | arin     | 13     | 100.0% |   6.2% |  +93.8pp
    ZW   | Zimbabwe             | afrinic  | 23     |  57.1% |   9.4% |  +47.7pp
    RO   | Romania              | ripencc  | 1059   |  80.2% |  37.9% |  +42.3pp
    TJ   | Tajikistan           | ripencc  | 44     |  81.2% |  47.8% |  +33.4pp
    TH   | Thailand             | apnic    | 614    |  92.4% |  59.1% |  +33.3pp
    CL   | Chile                | lacnic   | 385    |  93.1% |  64.3% |  +28.8pp
    ZA   | South Africa         | afrinic  | 724    |  53.7% |  29.6% |  +24.1pp
    MX   | Mexico               | lacnic   | 639    |  81.2% |  59.3% |  +21.9pp
    MA   | Morocco              | afrinic  | 33     |  38.5% |  21.6% |  +16.9pp
    SD   | Sudan                | afrinic  | 10     |  80.0% |  63.6% |  +16.4pp
    UG   | Uganda               | afrinic  | 50     |  90.1% |  75.5% |  +14.6pp
    AZ   | Azerbaijan           | ripencc  | 120    |  87.1% |  73.8% |  +13.3pp
    KH   | Cambodia             | apnic    | 137    |  96.5% |  83.5% |  +13.0pp
    AO   | Angola               | afrinic  | 56     |  89.0% |  76.5% |  +12.5pp
    MZ   | Mozambique           | afrinic  | 25     |  47.8% |  37.0% |  +10.8pp
    Decliners:
    ME   | Montenegro           | ripencc  | 31     |  53.8% |  85.2% |  -31.4pp
    TK   | Tokelau              | ripencc  | 2      |   7.7% |  33.3% |  -25.6pp
    PR   | Puerto Rico          | arin     | 119    |  31.4% |  47.1% |  -15.7pp
    LA   | Laos                 | apnic    | 38     |  77.3% |  91.2% |  -13.9pp
    FJ   | Fiji                 | apnic    | 18     |  87.0% | 100.0% |  -13.0pp
    SC   | Seychelles           | ripencc  | 85     |  81.0% |  91.4% |  -10.4pp
    MO   | Macao                | apnic    | 13     |  67.0% |  75.0% |   -8.0pp
    GE   | Georgia              | ripencc  | 162    |  83.6% |  91.2% |   -7.6pp
    ES   | Spain                | ripencc  | 1132   |  79.6% |  86.0% |   -6.4pp
    PY   | Paraguay             | lacnic   | 114    |  53.4% |  58.1% |   -4.7pp
    BB   | Barbados             | arin     | 9      |  13.6% |  18.2% |   -4.6pp
    HN   | Honduras             | lacnic   | 102    |  91.4% |  95.5% |   -4.1pp
    MP   | Northern Mariana Isl | apnic    | 1      |  15.0% |  19.0% |   -4.0pp
    PT   | Portugal             | ripencc  | 151    |  88.9% |  92.9% |   -4.0pp
    MC   | Monaco               | ripencc  | 4      |  87.0% |  90.9% |   -3.9pp

    ====================================================================================================
     BIGGEST MOVERS — 12mo WINDOW (IPv6, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 12mo    | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    Decliners:

    ====================================================================================================
     BIGGEST MOVERS — 24mo WINDOW (IPv6, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 24mo    | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    BS   | Bahamas              | arin     | 13     | 100.0% |   0.7% |  +99.3pp
    CN   | China                | apnic    | 6472   |  97.0% |   1.6% |  +95.4pp
    IS   | Iceland              | ripencc  | 84     |  92.5% |  24.3% |  +68.2pp
    JP   | Japan                | apnic    | 969    |  84.4% |  17.4% |  +67.0pp
    SD   | Sudan                | afrinic  | 10     |  80.0% |  14.3% |  +65.7pp
    JM   | Jamaica              | arin     | 19     |  66.7% |  10.7% |  +56.0pp
    FJ   | Fiji                 | apnic    | 18     |  87.0% |  33.3% |  +53.7pp
    GH   | Ghana                | afrinic  | 88     |  91.1% |  40.7% |  +50.4pp
    SC   | Seychelles           | ripencc  | 85     |  81.0% |  36.1% |  +44.9pp
    UZ   | Uzbekistan           | ripencc  | 129    |  85.5% |  42.2% |  +43.3pp
    MC   | Monaco               | ripencc  | 4      |  87.0% |  43.8% |  +43.2pp
    BM   | Bermuda              | arin     | 25     |  79.2% |  41.7% |  +37.5pp
    SO   | Somalia              | afrinic  | 22     |  85.2% |  50.0% |  +35.2pp
    CL   | Chile                | lacnic   | 385    |  93.1% |  58.4% |  +34.7pp
    AZ   | Azerbaijan           | ripencc  | 120    |  87.1% |  52.9% |  +34.2pp
    Decliners:
    CD   | Congo, The Democrati | afrinic  | 45     |  26.6% |  83.9% |  -57.3pp
    KE   | Kenya                | afrinic  | 200    |  33.4% |  84.9% |  -51.5pp
    TK   | Tokelau              | ripencc  | 2      |   7.7% |  50.0% |  -42.3pp
    MU   | Mauritius            | afrinic  | 193    |   1.8% |  37.7% |  -35.9pp
    MA   | Morocco              | afrinic  | 33     |  38.5% |  73.2% |  -34.7pp
    BT   | Bhutan               | apnic    | 43     |  72.7% |  98.6% |  -25.9pp
    PR   | Puerto Rico          | arin     | 119    |  31.4% |  56.7% |  -25.3pp
    MO   | Macao                | apnic    | 13     |  67.0% |  89.3% |  -22.3pp
    TZ   | Tanzania             | afrinic  | 110    |  31.6% |  51.9% |  -20.3pp
    MZ   | Mozambique           | afrinic  | 25     |  47.8% |  63.6% |  -15.8pp
    LA   | Laos                 | apnic    | 38     |  77.3% |  92.9% |  -15.6pp
    NG   | Nigeria              | afrinic  | 248    |  44.0% |  57.8% |  -13.8pp
    IL   | Israel               | ripencc  | 387    |  73.4% |  86.1% |  -12.7pp
    VI   | Virgin Islands, U.S. | arin     | 11     |  73.0% |  85.7% |  -12.7pp
    ME   | Montenegro           | ripencc  | 31     |  53.8% |  64.3% |  -10.5pp

    ====================================================================================================
     SPOTLIGHT: CHINA (CN)
    ====================================================================================================
    ASNs: 6472  |  RIR: apnic
    IPv4:
      Now  : 88.5% of IPv4 route objects covered by a valid ROA
      3mo  : 89.4% of IPv4 route objects covered by a valid ROA
      6mo  : 80.8% of IPv4 route objects covered by a valid ROA
      12mo : no data
      24mo : 3.0% of IPv4 route objects covered by a valid ROA
    IPv6:
      Now  : 97.0% of IPv6 route objects covered by a valid ROA
      3mo  : 97.5% of IPv6 route objects covered by a valid ROA
      6mo  : 93.1% of IPv6 route objects covered by a valid ROA
      12mo : no data
      24mo : 1.6% of IPv6 route objects covered by a valid ROA
