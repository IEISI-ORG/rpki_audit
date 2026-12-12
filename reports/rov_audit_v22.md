    [1] Loading Metadata & Geography...
        - Fetching BGP.Tools ASN Names... OK (5496 KB)
        - Fetching IPv4 Geo... FAIL (ConnectionError: HTTPSConnectionPool(host='iptoasn.com', port=443): Max retries exceeded with url: /data/ip2asn-v4.tsv.gz (Caused by NewConnectionError('<urllib3.connection.HTTPSConnection object at 0x7f476d6bee90>: Failed to establish a new connection: [Errno 111] Connection refused')))
        - Fetching IPv6 Geo... FAIL (ConnectionError: HTTPSConnectionPool(host='iptoasn.com', port=443): Max retries exceeded with url: /data/ip2asn-v6.tsv.gz (Caused by NewConnectionError('<urllib3.connection.HTTPSConnection object at 0x7f476d6be710>: Failed to establish a new connection: [Errno 111] Connection refused')))
        - Cymru Fallback: resolving 916 ASNs... Fixed 0.
        - Total ASNs: 123,441, Unique Countries: 238
    [Sync] APNIC RPKI Data (238 Countries)...
        - Result: 0 Fetched, 238 Cached.
    [2] Loading Security Data...
        - Fetching BGP.Tools ROV Tags... OK (44 KB)
        - Fetching Cloudflare Safe List... OK (20 KB)
        - Security Data: 1469 ROV Tags, 470 CF-Safe, 19005 APNIC scores
    [3] Loading Atlas Verification Results...
        - Atlas Data: 24 Secure, 170 Vulnerable, 471 Stale (queued for re-test)
    [Sync] APNIC Time Series (14176 ASNs)...
        - Result: 13242 Analysed, 0 Sparse/skipped, 934 No data.
        - Loading Cones from final_as_rank.csv... OK (88261 ASNs)
        - Loading Graph from data/downstream_graph.json... OK
        - Loading Graph from data/downstream_graph_v6.json... OK
    [4] Generating Global Audit...

    ================================================================================
    AUDIT COMPLETE: 123,991 ASNs
    File Saved: rov_audit_v22_final.csv
    ================================================================================
