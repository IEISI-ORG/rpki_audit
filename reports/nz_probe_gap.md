        - Loading Cones from final_as_rank.csv... OK (88136 ASNs)
        - Loading Graph from data/downstream_graph.json... OK
    [*] Fetching connected RIPE Atlas probes for NZ...

    ====================================================================================================
     RIPE ATLAS PROBE COVERAGE: NZ (New Zealand)
    ====================================================================================================
    Connected probes:              117
    Distinct IPv4 / IPv6 ASNs:     38 / 30
    Networks in audit:             700
      with a probe inside (v4):    32
      with a probe inside (v6):    22
      testable via direct customer:   11
      NOT testable (IPv4):         657
    Probe ASNs not in NZ audit:   6 (probe registered in country, network registered elsewhere)

    ====================================================================================================
     TOP 30 UNTESTABLE NETWORKS (no IPv4 probe inside or in a direct customer)
    ====================================================================================================
    ASN        |  Cone |  APNIC n | Verdict                        | Name
    ----------------------------------------------------------------------------------------------------
    AS18400    |    16 |       34 | VULNERABLE                     | Xtreme Networks Limited
    AS17705    |     5 |      657 | REGRESSED                      | InSPire Net Ltd
    AS17492    |     4 |      121 | VULNERABLE                     | Vector Communications LTD.
    AS24183    |     4 |       56 | PASSIVE (Clean Pipe)           | DTS LTD
    AS55561    |     3 |      172 | PARTIAL: VULNERABLE (Mixed)    | 2talk Global IP Network
    AS132040   |     2 |       77 | VULNERABLE                     | Vital Data Ltd
    AS18119    |     1 |       70 | PARTIAL: VULNERABLE (Mixed)    | ACSData
    AS135889   |     1 |       59 | VULNERABLE                     | Softsource Ltd
    AS9303     |     1 |       55 | PARTIAL: VULNERABLE (Mixed)    | The Digital Lab 2007 Limited
    AS18015    |     1 |       38 | VULNERABLE                     | Fastcom Limited
    AS55872    |     0 |      517 | STUB: VULNERABLE               | ASN for Trusted Partner Peering
    AS132449   |     0 |      508 | STUB: VULNERABLE               | Wireless Nation
    AS45230    |     0 |      277 | STUB: PASSIVE (Clean Pipe)     | UberGroup Limited
    AS24398    |     0 |      235 | STUB: VULNERABLE               | Auckland University of Technology
    AS141226   |     0 |      222 | STUB: VULNERABLE               | Engage Technology Limited
    AS134673   |     0 |      162 | STUB: VULNERABLE               | Gisborne/Eastcoast Internet Service
    AS152596   |     0 |      139 | REGRESSED                      | Rodney Broadband Limited
    AS132815   |     0 |      137 | STUB: VOLATILE                 | Evolution Wireless Ltd
    AS136524   |     0 |      133 | REGRESSED                      | Zylex Computers Limited
    AS45179    |     0 |      128 | STUB: VULNERABLE               | SiteHost New Zealand
    AS18159    |     0 |      106 | STUB: VULNERABLE               | Netspeed Data Ltd
    AS133043   |     0 |      105 | STUB: VULNERABLE               | Enhanced Solutions Ltd
    AS133192   |     0 |      103 | STUB: VULNERABLE               | Ultimate Mobile limited
    AS140869   |     0 |       90 | STUB: VOLATILE                 | Turing Group Limited
    AS58610    |     0 |       83 | STUB: VULNERABLE               | Telnet Telecommunication Limited
    AS56068    |     0 |       79 | STUB: VULNERABLE               | Lightspeed Technology Group Limited
    AS9432     |     0 |       77 | STUB: UNRELIABLE               | University of Canterbury
    AS132881   |     0 |       72 | STUB: VULNERABLE               | OmniNet Ltd
    AS134359   |     0 |       61 | STUB: VULNERABLE               | PURELINK LIMITED
    AS133187   |     0 |       56 | STUB: VULNERABLE               | ASHNET LIMITED

    [*] Full table: reports/nz_probe_gap.csv

Network names and tags: [bgp.tools](https://bgp.tools).
