    [*] Fetching APNIC Labs ROA-coverage snapshots...
        - Now   (reported date 14/12/2026): 278 countries/regions
        - 3mo   (reported date 20/09/2026): 278 countries/regions
        - 6mo   (reported date 20/06/2026): 279 countries/regions
        - 12mo  (reported date 20/12/2025): 279 countries/regions
        - 24mo  (reported date 20/12/2024): 275 countries/regions

    ====================================================================================================
     GLOBAL ROA COVERAGE TREND (IPv4 Route Objects, % Valid)
    ====================================================================================================
    Period   | Reported Date  | % Valid  | Total Route Objects
    ------------------------------------------------------------
    Now      | 14/12/2026     |   69.2% |  1,323,336
    3mo      | 20/09/2026     |   68.1% |  1,285,083
    6mo      | 20/06/2026     |   64.9% |  1,272,682
    12mo     | 20/12/2025     |   57.5% |  1,222,478
    24mo     | 20/12/2024     |   48.5% |  1,216,776

    ====================================================================================================
     GLOBAL ROA COVERAGE TREND (IPv6 Route Objects, % Valid)
    ====================================================================================================
    Period   | Reported Date  | % Valid  | Total Route Objects
    ------------------------------------------------------------
    Now      | 14/12/2026     |   76.8% |    331,821
    3mo      | 20/09/2026     |   75.3% |    311,369
    6mo      | 20/06/2026     |   73.6% |    311,011
    12mo     | 20/12/2025     |   60.1% |    292,209
    24mo     | 20/12/2024     |   52.0% |    165,572

    NOTE: IPv4 and IPv6 are reported separately because they are measured
    separately by APNIC and can diverge significantly per network — do not
    average or add them into one 'global ROA coverage' number.

    ====================================================================================================
     RIR ROA COVERAGE TREND (IPv4 Route Objects, % Valid, weighted by route-object count)
    ====================================================================================================
    RIR        | ASNs (now) |     Now |     3mo |     6mo |    12mo |    24mo
    -------------------------------------------------------------------------
    afrinic    | 2,405      |   67.6% |   65.4% |   61.1% |   55.1% |   17.4%
    apnic      | 31,226     |   76.7% |   76.6% |   72.1% |   54.6% |   52.5%
    arin       | 36,828     |   54.9% |   54.0% |   50.9% |   46.9% |   35.1%
    lacnic     | 13,829     |   69.4% |   68.3% |   61.4% |   60.0% |   53.9%
    ripencc    | 38,190     |   76.3% |   74.4% |   74.3% |   69.7% |   62.3%

    ====================================================================================================
     RIR ROA COVERAGE TREND (IPv6 Route Objects, % Valid, weighted by route-object count)
    ====================================================================================================
    RIR        | ASNs (now) |     Now |     3mo |     6mo |    12mo |    24mo
    -------------------------------------------------------------------------
    afrinic    | 2,405      |   46.6% |   41.3% |   38.2% |   34.7% |   48.5%
    apnic      | 31,226     |   84.6% |   83.5% |   81.4% |   47.5% |   39.8%
    arin       | 36,828     |   76.2% |   77.4% |   76.2% |   69.6% |   58.6%
    lacnic     | 13,829     |   68.2% |   63.1% |   61.5% |   57.4% |   80.0%
    ripencc    | 38,190     |   77.8% |   77.5% |   76.0% |   80.4% |   75.6%

    [+] Full per-country trend data (IPv4 + IPv6) saved to roa_signing_trends.csv

    ====================================================================================================
     BIGGEST MOVERS — 3mo WINDOW (IPv4, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 3mo     | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    BS   | Bahamas              | arin     | 13     |  73.1% |  26.2% |  +46.9pp
    TJ   | Tajikistan           | ripencc  | 44     |  84.4% |  40.6% |  +43.8pp
    VG   | Virgin Islands, Brit | ripencc  | 27     |  81.0% |  46.4% |  +34.6pp
    MG   | Madagascar           | afrinic  | 7      |  73.3% |  42.4% |  +30.9pp
    SL   | Sierra Leone         | afrinic  | 20     |  85.1% |  57.7% |  +27.4pp
    TL   | Timor-Leste          | apnic    | 18     |  96.3% |  70.0% |  +26.3pp
    AS   | American Samoa       | apnic    | 0      |  42.5% |  18.7% |  +23.8pp
    SK   | Slovakia             | ripencc  | 227    |  65.5% |  46.0% |  +19.5pp
    IT   | Italy                | ripencc  | 1284   |  70.2% |  51.3% |  +18.9pp
    LR   | Liberia              | afrinic  | 10     |  60.0% |  43.0% |  +17.0pp
    SS   | South Sudan          | afrinic  | 17     |  73.8% |  57.7% |  +16.1pp
    LY   | Libya                | afrinic  | 22     |  80.5% |  65.3% |  +15.2pp
    SB   | Solomon Islands      | apnic    | 10     |  95.7% |  83.7% |  +12.0pp
    TD   | Chad                 | afrinic  | 15     |  65.1% |  55.1% |  +10.0pp
    KI   | Kiribati             | apnic    | 6      | 100.0% |  90.5% |   +9.5pp
    Decliners:
    GT   | Guatemala            | lacnic   | 75     |  53.2% |  82.2% |  -29.0pp
    BQ   | Bonaire, Sint Eustat | lacnic   | 5      |  80.4% |  97.2% |  -16.8pp
    BD   | Bangladesh           | apnic    | 2041   |  85.1% |  93.5% |   -8.4pp
    ST   | Sao Tome and Princip | afrinic  | 2      |  76.2% |  83.3% |   -7.1pp
    DK   | Denmark              | ripencc  | 426    |  54.3% |  60.6% |   -6.3pp
    SD   | Sudan                | afrinic  | 10     |  36.1% |  42.1% |   -6.0pp
    MU   | Mauritius            | afrinic  | 193    |  76.7% |  81.4% |   -4.7pp
    VE   | Venezuela            | lacnic   | 261    |  90.5% |  95.1% |   -4.6pp
    VN   | Vietnam              | apnic    | 1040   |  82.8% |  87.1% |   -4.3pp
    VC   | Saint Vincent and th | arin     | 5      |  38.2% |  42.0% |   -3.8pp
    DJ   | Djibouti             | afrinic  | 4      |  93.8% |  97.3% |   -3.5pp
    AZ   | Azerbaijan           | ripencc  | 121    |  84.2% |  87.7% |   -3.5pp
    PR   | Puerto Rico          | arin     | 120    |  26.7% |  30.1% |   -3.4pp
    TG   | Togo                 | afrinic  | 7      |  59.2% |  62.3% |   -3.1pp
    GN   | Guinea               | afrinic  | 15     |  20.2% |  22.9% |   -2.7pp

    ====================================================================================================
     BIGGEST MOVERS — 6mo WINDOW (IPv4, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 6mo     | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    ST   | Sao Tome and Princip | afrinic  | 2      |  76.2% |   5.4% |  +70.8pp
    TG   | Togo                 | afrinic  | 7      |  59.2% |  10.3% |  +48.9pp
    TJ   | Tajikistan           | ripencc  | 44     |  84.4% |  37.1% |  +47.3pp
    BS   | Bahamas              | arin     | 13     |  73.1% |  26.6% |  +46.5pp
    VG   | Virgin Islands, Brit | ripencc  | 27     |  81.0% |  42.5% |  +38.5pp
    TT   | Trinidad and Tobago  | lacnic   | 16     |  91.7% |  53.5% |  +38.2pp
    KI   | Kiribati             | apnic    | 6      | 100.0% |  63.2% |  +36.8pp
    JE   | Jersey               | ripencc  | 7      |  92.2% |  55.6% |  +36.6pp
    MX   | Mexico               | lacnic   | 640    |  75.7% |  44.3% |  +31.4pp
    MG   | Madagascar           | afrinic  | 7      |  73.3% |  42.2% |  +31.1pp
    SL   | Sierra Leone         | afrinic  | 20     |  85.1% |  55.2% |  +29.9pp
    SS   | South Sudan          | afrinic  | 17     |  73.8% |  47.4% |  +26.4pp
    TL   | Timor-Leste          | apnic    | 18     |  96.3% |  70.1% |  +26.2pp
    SO   | Somalia              | afrinic  | 22     |  84.5% |  60.1% |  +24.4pp
    AS   | American Samoa       | apnic    | 0      |  42.5% |  19.7% |  +22.8pp
    Decliners:
    GT   | Guatemala            | lacnic   | 75     |  53.2% |  82.8% |  -29.6pp
    BD   | Bangladesh           | apnic    | 2041   |  85.1% |  94.2% |   -9.1pp
    MK   | North Macedonia      | ripencc  | 69     |  43.2% |  51.4% |   -8.2pp
    KY   | Cayman Islands       | arin     | 15     |  47.3% |  55.2% |   -7.9pp
    DK   | Denmark              | ripencc  | 426    |  54.3% |  61.0% |   -6.7pp
    SC   | Seychelles           | ripencc  | 85     |  81.8% |  88.1% |   -6.3pp
    MU   | Mauritius            | afrinic  | 193    |  76.7% |  82.6% |   -5.9pp
    SD   | Sudan                | afrinic  | 10     |  36.1% |  41.4% |   -5.3pp
    CV   | Cabo Verde           | afrinic  | 7      |  35.4% |  40.6% |   -5.2pp
    KM   | Comoros              | afrinic  | 3      |  74.3% |  79.3% |   -5.0pp
    VE   | Venezuela            | lacnic   | 261    |  90.5% |  95.1% |   -4.6pp
    UZ   | Uzbekistan           | ripencc  | 129    |  73.9% |  77.8% |   -3.9pp
    VN   | Vietnam              | apnic    | 1040   |  82.8% |  86.6% |   -3.8pp
    DJ   | Djibouti             | afrinic  | 4      |  93.8% |  97.2% |   -3.4pp
    BQ   | Bonaire, Sint Eustat | lacnic   | 5      |  80.4% |  83.8% |   -3.4pp

    ====================================================================================================
     BIGGEST MOVERS — 12mo WINDOW (IPv4, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 12mo    | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    DJ   | Djibouti             | afrinic  | 4      |  93.8% |   2.9% |  +90.9pp
    CN   | China                | apnic    | 6468   |  87.9% |   3.9% |  +84.0pp
    ST   | Sao Tome and Princip | afrinic  | 2      |  76.2% |   3.1% |  +73.1pp
    BJ   | Benin                | afrinic  | 16     |  73.0% |   5.7% |  +67.3pp
    SO   | Somalia              | afrinic  | 22     |  84.5% |  21.8% |  +62.7pp
    TJ   | Tajikistan           | ripencc  | 44     |  84.4% |  35.6% |  +48.8pp
    BS   | Bahamas              | arin     | 13     |  73.1% |  26.4% |  +46.7pp
    KI   | Kiribati             | apnic    | 6      | 100.0% |  53.3% |  +46.7pp
    TT   | Trinidad and Tobago  | lacnic   | 16     |  91.7% |  51.4% |  +40.3pp
    JE   | Jersey               | ripencc  | 7      |  92.2% |  52.0% |  +40.2pp
    VG   | Virgin Islands, Brit | ripencc  | 27     |  81.0% |  46.0% |  +35.0pp
    MX   | Mexico               | lacnic   | 640    |  75.7% |  41.9% |  +33.8pp
    SL   | Sierra Leone         | afrinic  | 20     |  85.1% |  52.0% |  +33.1pp
    ES   | Spain                | ripencc  | 1133   |  86.2% |  55.7% |  +30.5pp
    MT   | Malta                | ripencc  | 38     |  56.2% |  27.1% |  +29.1pp
    Decliners:
    CV   | Cabo Verde           | afrinic  | 7      |  35.4% |  85.5% |  -50.1pp
    GT   | Guatemala            | lacnic   | 75     |  53.2% |  90.6% |  -37.4pp
    ME   | Montenegro           | ripencc  | 31     |  48.8% |  84.0% |  -35.2pp
    KY   | Cayman Islands       | arin     | 15     |  47.3% |  57.4% |  -10.1pp
    AO   | Angola               | afrinic  | 56     |  49.3% |  59.2% |   -9.9pp
    MU   | Mauritius            | afrinic  | 193    |  76.7% |  86.2% |   -9.5pp
    BF   | Burkina Faso         | afrinic  | 28     |  82.4% |  90.9% |   -8.5pp
    PY   | Paraguay             | lacnic   | 114    |  75.2% |  83.5% |   -8.3pp
    BA   | Bosnia and Herzegovi | ripencc  | 58     |  81.1% |  88.4% |   -7.3pp
    GL   | Greenland            | ripencc  | 1      |  76.5% |  83.3% |   -6.8pp
    KM   | Comoros              | afrinic  | 3      |  74.3% |  80.8% |   -6.5pp
    AE   | United Arab Emirates | ripencc  | 195    |  82.0% |  88.1% |   -6.1pp
    VN   | Vietnam              | apnic    | 1040   |  82.8% |  88.7% |   -5.9pp
    BD   | Bangladesh           | apnic    | 2041   |  85.1% |  90.9% |   -5.8pp
    DK   | Denmark              | ripencc  | 426    |  54.3% |  59.9% |   -5.6pp

    ====================================================================================================
     BIGGEST MOVERS — 24mo WINDOW (IPv4, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 24mo    | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    CK   | Cook Islands         | apnic    | 1      | 100.0% |   5.3% |  +94.7pp
    DJ   | Djibouti             | afrinic  | 4      |  93.8% |   1.0% |  +92.8pp
    EG   | Egypt                | afrinic  | 86     |  95.7% |   7.4% |  +88.3pp
    CN   | China                | apnic    | 6468   |  87.9% |   3.1% |  +84.8pp
    IS   | Iceland              | ripencc  | 84     |  82.7% |   1.7% |  +81.0pp
    CM   | Cameroon             | afrinic  | 26     |  94.5% |  13.9% |  +80.6pp
    ST   | Sao Tome and Princip | afrinic  | 2      |  76.2% |   0.0% |  +76.2pp
    CI   | Côte d'Ivoire        | afrinic  | 22     |  95.1% |  21.3% |  +73.8pp
    SO   | Somalia              | afrinic  | 22     |  84.5% |  13.0% |  +71.5pp
    JE   | Jersey               | ripencc  | 7      |  92.2% |  24.7% |  +67.5pp
    BJ   | Benin                | afrinic  | 16     |  73.0% |   6.1% |  +66.9pp
    ZA   | South Africa         | afrinic  | 724    |  73.2% |  10.9% |  +62.3pp
    TJ   | Tajikistan           | ripencc  | 44     |  84.4% |  23.4% |  +61.0pp
    ML   | Mali                 | afrinic  | 7      |  83.4% |  24.6% |  +58.8pp
    HT   | Haiti                | lacnic   | 11     |  58.4% |   2.3% |  +56.1pp
    Decliners:
    CV   | Cabo Verde           | afrinic  | 7      |  35.4% |  83.0% |  -47.6pp
    GT   | Guatemala            | lacnic   | 75     |  53.2% |  83.3% |  -30.1pp
    SD   | Sudan                | afrinic  | 10     |  36.1% |  54.0% |  -17.9pp
    KM   | Comoros              | afrinic  | 3      |  74.3% |  90.5% |  -16.2pp
    PE   | Peru                 | lacnic   | 225    |  36.1% |  49.3% |  -13.2pp
    IE   | Ireland              | ripencc  | 232    |  64.5% |  75.7% |  -11.2pp
    PY   | Paraguay             | lacnic   | 114    |  75.2% |  84.8% |   -9.6pp
    AO   | Angola               | afrinic  | 56     |  49.3% |  57.6% |   -8.3pp
    VN   | Vietnam              | apnic    | 1040   |  82.8% |  91.1% |   -8.3pp
    ZM   | Zambia               | afrinic  | 19     |  46.9% |  53.3% |   -6.4pp
    BD   | Bangladesh           | apnic    | 2041   |  85.1% |  91.4% |   -6.3pp
    ME   | Montenegro           | ripencc  | 31     |  48.8% |  54.5% |   -5.7pp
    VU   | Vanuatu              | apnic    | 11     |  91.7% |  97.2% |   -5.5pp
    CG   | Congo                | afrinic  | 14     |  16.2% |  21.7% |   -5.5pp
    LK   | Sri Lanka            | apnic    | 31     |  93.4% |  98.3% |   -4.9pp

    ====================================================================================================
     BIGGEST MOVERS — 3mo WINDOW (IPv6, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 3mo     | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    BS   | Bahamas              | arin     | 13     | 100.0% |   4.9% |  +95.1pp
    ZW   | Zimbabwe             | afrinic  | 23     |  57.1% |  12.8% |  +44.3pp
    CL   | Chile                | lacnic   | 385    |  93.2% |  64.4% |  +28.8pp
    TJ   | Tajikistan           | ripencc  | 44     |  81.8% |  60.7% |  +21.1pp
    ZA   | South Africa         | afrinic  | 724    |  53.9% |  34.1% |  +19.8pp
    ID   | Indonesia            | apnic    | 4175   |  75.4% |  57.3% |  +18.1pp
    MX   | Mexico               | lacnic   | 640    |  81.2% |  63.4% |  +17.8pp
    RO   | Romania              | ripencc  | 1057   |  78.2% |  64.0% |  +14.2pp
    PH   | Philippines          | apnic    | 666    |  85.4% |  73.2% |  +12.2pp
    KH   | Cambodia             | apnic    | 137    |  95.5% |  84.8% |  +10.7pp
    AM   | Armenia              | ripencc  | 153    |  94.6% |  84.1% |  +10.5pp
    VE   | Venezuela            | lacnic   | 261    |  96.5% |  86.1% |  +10.4pp
    SD   | Sudan                | afrinic  | 10     |  80.0% |  71.4% |   +8.6pp
    MM   | Myanmar              | apnic    | 175    |  99.0% |  90.6% |   +8.4pp
    VI   | Virgin Islands, U.S. | arin     | 11     |  73.7% |  65.4% |   +8.3pp
    Decliners:
    TK   | Tokelau              | ripencc  | 2      |   7.7% |  33.3% |  -25.6pp
    ME   | Montenegro           | ripencc  | 31     |  53.8% |  77.8% |  -24.0pp
    LA   | Laos                 | apnic    | 38     |  77.3% |  94.4% |  -17.1pp
    HR   | Croatia              | ripencc  | 179    |  67.2% |  83.3% |  -16.1pp
    IL   | Israel               | ripencc  | 387    |  67.6% |  75.4% |   -7.8pp
    CM   | Cameroon             | afrinic  | 26     |  88.9% |  95.5% |   -6.6pp
    GE   | Georgia              | ripencc  | 162    |  83.3% |  89.7% |   -6.4pp
    HK   | Hong Kong            | apnic    | 1339   |  45.0% |  50.0% |   -5.0pp
    AL   | Albania              | ripencc  | 130    |  66.2% |  71.2% |   -5.0pp
    PT   | Portugal             | ripencc  | 151    |  89.1% |  93.9% |   -4.8pp
    MA   | Morocco              | afrinic  | 33     |  39.2% |  43.5% |   -4.3pp
    SC   | Seychelles           | ripencc  | 85     |  80.9% |  85.1% |   -4.2pp
    SN   | Senegal              | afrinic  | 19     |  90.5% |  94.7% |   -4.2pp
    HN   | Honduras             | lacnic   | 102    |  91.1% |  95.0% |   -3.9pp
    MC   | Monaco               | ripencc  | 4      |  87.5% |  91.3% |   -3.8pp

    ====================================================================================================
     BIGGEST MOVERS — 6mo WINDOW (IPv6, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 6mo     | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    BS   | Bahamas              | arin     | 13     | 100.0% |   6.2% |  +93.8pp
    RO   | Romania              | ripencc  | 1057   |  78.2% |  25.1% |  +53.1pp
    ZW   | Zimbabwe             | afrinic  | 23     |  57.1% |  10.3% |  +46.8pp
    TJ   | Tajikistan           | ripencc  | 44     |  81.8% |  47.8% |  +34.0pp
    TH   | Thailand             | apnic    | 615    |  91.8% |  59.0% |  +32.8pp
    MD   | Moldova              | ripencc  | 202    |  98.9% |  69.8% |  +29.1pp
    CL   | Chile                | lacnic   | 385    |  93.2% |  64.4% |  +28.8pp
    ZA   | South Africa         | afrinic  | 724    |  53.9% |  29.7% |  +24.2pp
    MX   | Mexico               | lacnic   | 640    |  81.2% |  59.2% |  +22.0pp
    VI   | Virgin Islands, U.S. | arin     | 11     |  73.7% |  52.4% |  +21.3pp
    ID   | Indonesia            | apnic    | 4175   |  75.4% |  55.5% |  +19.9pp
    MA   | Morocco              | afrinic  | 33     |  39.2% |  21.6% |  +17.6pp
    SD   | Sudan                | afrinic  | 10     |  80.0% |  63.6% |  +16.4pp
    KH   | Cambodia             | apnic    | 137    |  95.5% |  82.2% |  +13.3pp
    AZ   | Azerbaijan           | ripencc  | 121    |  87.1% |  73.8% |  +13.3pp
    Decliners:
    ME   | Montenegro           | ripencc  | 31     |  53.8% |  85.2% |  -31.4pp
    AL   | Albania              | ripencc  | 130    |  66.2% |  96.5% |  -30.3pp
    TK   | Tokelau              | ripencc  | 2      |   7.7% |  33.3% |  -25.6pp
    HR   | Croatia              | ripencc  | 179    |  67.2% |  82.7% |  -15.5pp
    PR   | Puerto Rico          | arin     | 120    |  32.1% |  47.1% |  -15.0pp
    LA   | Laos                 | apnic    | 38     |  77.3% |  91.4% |  -14.1pp
    FJ   | Fiji                 | apnic    | 18     |  87.0% | 100.0% |  -13.0pp
    MO   | Macao                | apnic    | 13     |  67.0% |  75.0% |   -8.0pp
    GE   | Georgia              | ripencc  | 162    |  83.3% |  91.2% |   -7.9pp
    SA   | Saudi Arabia         | ripencc  | 197    |  82.9% |  89.2% |   -6.3pp
    ES   | Spain                | ripencc  | 1133   |  79.7% |  85.9% |   -6.2pp
    SC   | Seychelles           | ripencc  | 85     |  80.9% |  86.6% |   -5.7pp
    BB   | Barbados             | arin     | 9      |  13.6% |  18.2% |   -4.6pp
    PY   | Paraguay             | lacnic   | 114    |  53.6% |  58.2% |   -4.6pp
    HN   | Honduras             | lacnic   | 102    |  91.1% |  95.6% |   -4.5pp

    ====================================================================================================
     BIGGEST MOVERS — 12mo WINDOW (IPv6, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 12mo    | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    CN   | China                | apnic    | 6468   |  97.0% |   2.2% |  +94.8pp
    BS   | Bahamas              | arin     | 13     | 100.0% |   5.5% |  +94.5pp
    SO   | Somalia              | afrinic  | 22     |  82.1% |  21.4% |  +60.7pp
    SD   | Sudan                | afrinic  | 10     |  80.0% |  29.2% |  +50.8pp
    ZW   | Zimbabwe             | afrinic  | 23     |  57.1% |  12.7% |  +44.4pp
    JM   | Jamaica              | arin     | 19     |  68.2% |  37.1% |  +31.1pp
    CL   | Chile                | lacnic   | 385    |  93.2% |  65.6% |  +27.6pp
    MX   | Mexico               | lacnic   | 640    |  81.2% |  56.9% |  +24.3pp
    MA   | Morocco              | afrinic  | 33     |  39.2% |  15.1% |  +24.1pp
    BD   | Bangladesh           | apnic    | 2041   |  87.8% |  66.6% |  +21.2pp
    ID   | Indonesia            | apnic    | 4175   |  75.4% |  54.4% |  +21.0pp
    PH   | Philippines          | apnic    | 666    |  85.4% |  64.4% |  +21.0pp
    NI   | Nicaragua            | lacnic   | 29     |  98.7% |  83.0% |  +15.7pp
    AZ   | Azerbaijan           | ripencc  | 121    |  87.1% |  71.9% |  +15.2pp
    ZM   | Zambia               | afrinic  | 19     | 100.0% |  85.7% |  +14.3pp
    Decliners:
    AE   | United Arab Emirates | ripencc  | 195    |  51.0% |  91.0% |  -40.0pp
    KE   | Kenya                | afrinic  | 200    |  33.5% |  73.2% |  -39.7pp
    OM   | Oman                 | ripencc  | 24     |  58.9% |  91.5% |  -32.6pp
    AL   | Albania              | ripencc  | 130    |  66.2% |  96.1% |  -29.9pp
    MT   | Malta                | ripencc  | 38     |  44.8% |  74.4% |  -29.6pp
    TK   | Tokelau              | ripencc  | 2      |   7.7% |  33.3% |  -25.6pp
    BT   | Bhutan               | apnic    | 43     |  72.4% |  97.7% |  -25.3pp
    ME   | Montenegro           | ripencc  | 31     |  53.8% |  76.5% |  -22.7pp
    HR   | Croatia              | ripencc  | 179    |  67.2% |  85.6% |  -18.4pp
    SA   | Saudi Arabia         | ripencc  | 197    |  82.9% |  97.3% |  -14.4pp
    LA   | Laos                 | apnic    | 38     |  77.3% |  91.1% |  -13.8pp
    FJ   | Fiji                 | apnic    | 18     |  87.0% | 100.0% |  -13.0pp
    PS   | Palestine, State of  | ripencc  | 68     |  87.0% | 100.0% |  -13.0pp
    PR   | Puerto Rico          | arin     | 120    |  32.1% |  45.0% |  -12.9pp
    MC   | Monaco               | ripencc  | 4      |  87.5% | 100.0% |  -12.5pp

    ====================================================================================================
     BIGGEST MOVERS — 24mo WINDOW (IPv6, % Valid, ROA coverage)
    ====================================================================================================
    CC   | Country              | RIR      | ASNs   | Now     | 24mo    | Delta
    -------------------------------------------------------------------------------------
    Improvers:
    SY   | Syria                | ripencc  | 17     | 100.0% |   0.0% | +100.0pp
    ZM   | Zambia               | afrinic  | 19     | 100.0% |   0.0% | +100.0pp
    BS   | Bahamas              | arin     | 13     | 100.0% |   0.4% |  +99.6pp
    CN   | China                | apnic    | 6468   |  97.0% |   1.6% |  +95.4pp
    LY   | Libya                | afrinic  | 22     |  90.4% |   0.0% |  +90.4pp
    TJ   | Tajikistan           | ripencc  | 44     |  81.8% |   0.0% |  +81.8pp
    SC   | Seychelles           | ripencc  | 85     |  80.9% |   0.0% |  +80.9pp
    SD   | Sudan                | afrinic  | 10     |  80.0% |   0.0% |  +80.0pp
    JP   | Japan                | apnic    | 969    |  84.1% |  15.1% |  +69.0pp
    BM   | Bermuda              | arin     | 25     |  79.2% |  14.3% |  +64.9pp
    JM   | Jamaica              | arin     | 19     |  68.2% |   4.0% |  +64.2pp
    EG   | Egypt                | afrinic  | 86     |  99.3% |  36.2% |  +63.1pp
    CI   | Côte d'Ivoire        | afrinic  | 22     |  80.9% |  25.0% |  +55.9pp
    FJ   | Fiji                 | apnic    | 18     |  87.0% |  32.0% |  +55.0pp
    GP   | Guadeloupe           | arin     | 10     |  91.7% |  40.0% |  +51.7pp
    Decliners:
    RW   | Rwanda               | afrinic  | 26     |  19.2% | 100.0% |  -80.8pp
    DZ   | Algeria              | afrinic  | 14     |  15.0% |  85.7% |  -70.7pp
    MU   | Mauritius            | afrinic  | 193    |   1.8% |  68.4% |  -66.6pp
    MT   | Malta                | ripencc  | 38     |  44.8% | 100.0% |  -55.2pp
    ME   | Montenegro           | ripencc  | 31     |  53.8% | 100.0% |  -46.2pp
    ZW   | Zimbabwe             | afrinic  | 23     |  57.1% | 100.0% |  -42.9pp
    MK   | North Macedonia      | ripencc  | 69     |  58.3% | 100.0% |  -41.7pp
    KE   | Kenya                | afrinic  | 200    |  33.5% |  71.4% |  -37.9pp
    TN   | Tunisia              | afrinic  | 24     |   0.2% |  33.3% |  -33.1pp
    PY   | Paraguay             | lacnic   | 114    |  53.6% |  85.9% |  -32.3pp
    UY   | Uruguay              | lacnic   | 39     |  45.9% |  75.4% |  -29.5pp
    BT   | Bhutan               | apnic    | 43     |  72.4% | 100.0% |  -27.6pp
    IM   | Isle of Man          | ripencc  | 17     |  72.7% | 100.0% |  -27.3pp
    MO   | Macao                | apnic    | 13     |  67.0% |  93.3% |  -26.3pp
    HK   | Hong Kong            | apnic    | 1339   |  45.0% |  70.9% |  -25.9pp

    ====================================================================================================
     SPOTLIGHT: CHINA (CN)
    ====================================================================================================
    ASNs: 6468  |  RIR: apnic
    IPv4:
      Now  : 87.9% of IPv4 route objects covered by a valid ROA
      3mo  : 89.3% of IPv4 route objects covered by a valid ROA
      6mo  : 84.2% of IPv4 route objects covered by a valid ROA
      12mo : 3.9% of IPv4 route objects covered by a valid ROA
      24mo : 3.1% of IPv4 route objects covered by a valid ROA
    IPv6:
      Now  : 97.0% of IPv6 route objects covered by a valid ROA
      3mo  : 97.5% of IPv6 route objects covered by a valid ROA
      6mo  : 94.7% of IPv6 route objects covered by a valid ROA
      12mo : 2.2% of IPv6 route objects covered by a valid ROA
      24mo : 1.6% of IPv6 route objects covered by a valid ROA
