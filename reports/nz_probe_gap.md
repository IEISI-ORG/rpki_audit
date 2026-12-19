        - Loading Cones from final_as_rank.csv... OK (88136 ASNs)
        - Loading Graph from data/downstream_graph.json... OK
    [*] Fetching connected RIPE Atlas probes for NZ...

    ====================================================================================================
     RIPE ATLAS PROBE COVERAGE: NZ (New Zealand)
    ====================================================================================================
    Connected probes:              116
    Distinct IPv4 / IPv6 ASNs:     36 / 28
    Networks in audit:             678
      with a probe inside (v4):    29
      with a probe inside (v6):    19
      testable via direct customer:   10
      NOT testable (IPv4):         639
    Probe ASNs not in NZ audit:   7 (probe registered in country, network registered elsewhere)

    ====================================================================================================
     TOP 30 UNTESTABLE NETWORKS (no IPv4 probe inside or in a direct customer)
    ====================================================================================================
    ASN        |  Cone |  APNIC n | Verdict                        | Name
    ----------------------------------------------------------------------------------------------------
    AS18400    |    16 |       49 | VULNERABLE                     | Xtreme Networks Limited
    AS17705    |     5 |      652 | REGRESSED                      | InSPire Net Ltd
    AS17492    |     4 |      122 | PARTIAL: VULNERABLE (Mixed)    | Vector Communications LTD.
    AS24183    |     4 |       56 | PASSIVE (Clean Pipe)           | DTS LTD
    AS55561    |     3 |      154 | PASSIVE (Clean Pipe)           | 2talk Global IP Network
    AS132040   |     2 |       77 | VULNERABLE                     | Vital Data Ltd
    AS135889   |     1 |       59 | VULNERABLE                     | Softsource Ltd
    AS9303     |     1 |       55 | PARTIAL: VULNERABLE (Mixed)    | The Digital Lab 2007 Limited
    AS18015    |     1 |       48 | PASSIVE (Clean Pipe)           | Fastcom Limited
    AS132449   |     0 |      594 | STUB: VULNERABLE               | Wireless Nation
    AS55872    |     0 |      593 | STUB: VULNERABLE               | ASN for Trusted Partner Peering
    AS132231   |     0 |      230 | STUB: FORTUITOUS ROV           | Network For Learning Limited
    AS681      |     0 |      224 | STUB: VULNERABLE               | University of Waikato
    AS133043   |     0 |      219 | STUB: VULNERABLE               | Enhanced Solutions Ltd
    AS134673   |     0 |      212 | STUB: VULNERABLE               | Gisborne/Eastcoast Internet Service
    AS45230    |     0 |      182 | STUB: PASSIVE (Clean Pipe)     | UberGroup Limited
    AS18159    |     0 |      162 | STUB: VULNERABLE               | Netspeed Data Ltd
    AS45179    |     0 |      149 | STUB: VULNERABLE               | SiteHost New Zealand
    AS133192   |     0 |      121 | STUB: VULNERABLE               | Ultimate Mobile limited
    AS58610    |     0 |      116 | STUB: VULNERABLE               | Telnet Telecommunication Limited
    AS132815   |     0 |       97 | STUB: FORTUITOUS ROV           | Evolution Wireless Ltd
    AS133451   |     0 |       83 | STUB: UNRELIABLE               | PC Soft Limited
    AS9432     |     0 |       75 | STUB: UNRELIABLE               | University of Canterbury
    AS132881   |     0 |       72 | STUB: VULNERABLE               | OmniNet Ltd
    AS134359   |     0 |       72 | STUB: VULNERABLE               | PURELINK LIMITED
    AS133187   |     0 |       69 | STUB: VULNERABLE               | ASHNET LIMITED
    AS152596   |     0 |       65 | STUB: UNRELIABLE               | Rodney Broadband Limited
    AS56068    |     0 |       65 | STUB: VULNERABLE               | Lightspeed Technology Group Limited
    AS133878   |     0 |       64 | STUB: PASSIVE (Clean Pipe)     | UNICOM NEW ZEALAND LIMITED
    AS131198   |     0 |       56 | STUB: VULNERABLE               | Mediatribe Limited

    [*] Full table: reports/nz_probe_gap.csv
