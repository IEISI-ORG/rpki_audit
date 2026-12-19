    [1] Loading Metadata & Geography...
        - Fetching BGP.Tools ASN Names... OK (5499 KB)
        - Fetching IPv4 Geo... FAIL (ConnectionError: HTTPSConnectionPool(host='iptoasn.com', port=443): Max retries exceeded with url: /data/ip2asn-v4.tsv.gz (Caused by NewConnectionError('<urllib3.connection.HTTPSConnection object at 0x7fe756c6ae90>: Failed to establish a new connection: [Errno 111] Connection refused')))
        - Fetching IPv6 Geo... FAIL (ConnectionError: HTTPSConnectionPool(host='iptoasn.com', port=443): Max retries exceeded with url: /data/ip2asn-v6.tsv.gz (Caused by NewConnectionError('<urllib3.connection.HTTPSConnection object at 0x7fe756c6a710>: Failed to establish a new connection: [Errno 111] Connection refused')))
        - Cymru Fallback: resolving 908 ASNs... Fixed 0.
        - Total ASNs: 123,527, Unique Countries: 238
    [Sync] APNIC RPKI Data (238 Countries)...
        - Result: 0 Fetched, 238 Cached.
    [2] Loading Security Data...
        - Fetching BGP.Tools ROV Tags... OK (43 KB)
        - Fetching Cloudflare Safe List... OK (20 KB)
        - Security Data: 1435 ROV Tags, 470 CF-Safe, 19359 APNIC scores
    [3] Loading Atlas Verification Results...
        - Atlas Data: 22 Secure, 184 Vulnerable, 478 Stale (queued for re-test)
    [Sync] APNIC Time Series (14247 ASNs)...
        - Result: 12984 Analysed, 0 Sparse/skipped, 1263 No data.
        - Loading Cones from final_as_rank.csv... OK (88136 ASNs)
        - Loading Graph from data/downstream_graph.json... OK
        - Loading Graph from data/downstream_graph_v6.json... OK
    [4] Generating Global Audit...

    ================================================================================
    AUDIT COMPLETE: 124,075 ASNs
    File Saved: rov_audit_v22_final.csv
    ================================================================================
