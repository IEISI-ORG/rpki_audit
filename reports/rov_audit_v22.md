    [1] Loading Metadata & Geography...
        - Fetching BGP.Tools ASN Names... OK (5491 KB)
        - Fetching IPv4 Geo... OK (458,958 rows)
        - Fetching IPv6 Geo... OK (119,743 rows)
        - Cymru Fallback: resolving 919 ASNs... Fixed 0.
        - Total ASNs: 123,405, Unique Countries: 243
    [Sync] APNIC RPKI Data (243 Countries)...
        - Result: 0 Fetched, 243 Cached.
    [2] Loading Security Data...
        - Fetching BGP.Tools ROV Tags... OK (44 KB)
        - Fetching Cloudflare Safe List... OK (20 KB)
        - Security Data: 1467 ROV Tags, 470 CF-Safe, 18399 APNIC scores
    [3] Loading Atlas Verification Results...
        - Atlas Data: 25 Secure, 175 Vulnerable, 482 Stale (queued for re-test)
    [Sync] APNIC Time Series (14055 ASNs)...
        - Result: 13043 Analysed, 0 Sparse/skipped, 1012 No data.
        - Loading Cones from final_as_rank.csv... OK (88082 ASNs)
        - Loading Graph from data/downstream_graph.json... OK
        - Loading Graph from data/downstream_graph_v6.json... OK
    [4] Generating Global Audit...

    ================================================================================
    AUDIT COMPLETE: 123,885 ASNs
    File Saved: rov_audit_v22_final.csv
    ================================================================================
