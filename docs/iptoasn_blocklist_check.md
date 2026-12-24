# Why iptoasn.com stopped resolving on the audit host

Checked 2026-12-24 (UTC). Passive sources only: nothing connected to iptoasn.com, and nothing was submitted to a scanner.

## Finding

iptoasn.com is listed on one third-party blocklist, in its "malware" category. That list was added to the audit host's
DNS filter (Pi-hole) on 2026-12-12, and the pipeline's downloads have failed since. No independent source checked
here rates the domain as malicious. The listing is **most likely a false positive** (confidence: medium-high). The
blocklist gives no reason per entry, so the cause is not proven.

## Evidence

**1. The local block.** One exact entry, `iptoasn.com`, from one list:
`https://raw.githubusercontent.com/Tempest-Solutions-Company/pihole_blocklists/main/all_malicious.txt`.
Subdomains are not listed. The list was added to the filter on 2026-12-12 07:16 UTC. `logs/cron.log` shows the last
good fetch of `ip2asn-v4.tsv.gz` at 06:00 on 12 Dec (host time, UTC+10) and the first "connection refused" on 13 Dec.

**2. The list.** [Tempest-Solutions-Company/pihole_blocklists](https://github.com/Tempest-Solutions-Company/pihole_blocklists)
is generated daily by the publisher's "ML Domain Collector". Its README names no upstream feeds (the changelog
mentions Proofpoint ET) and claims a false-positive rate under 0.01%.
- The entry sits in `malware.txt` ("Malware hosting & distribution sites") and so in `all_malicious.txt`.
- It first appeared in commit `03153d4` (2026-07-31 17:56 UTC) and has stayed since. The commit message is the
  automatic domain count. Five other domains joined `malware.txt` in the same commit; no reason is recorded.
- No issue in that repository mentions iptoasn.com. Its tracker has earlier false-positive reports for
  youtube.com, accounts.google.com, raw.githubusercontent.com, www.linkedin.com, bitbucket.org and
  awsglobalaccelerator.com.
- The string "iptoasn" is absent from the Emerging Threats open ruleset (`emerging-all.rules`, 2026-12-23).

**3. Independent reputation sources.**

| Source | Result (2026-12-23/24) |
|---|---|
| Quad9 (`api.quad9.net/search/iptoasn.com`) | `blocked: false` |
| Google Safe Browsing site status | status 1, every flag false (data dated 2026-12-11) |
| Spamhaus DBL (`iptoasn.com.dbl.spamhaus.org`) | not listed; the `dbltest.com` control answered |
| SURBL (`iptoasn.com.multi.surbl.org`) | not listed |
| OISD big, HaGeZi TIF and Ultimate, Block List Project malware, StevenBlack hosts, Phishing Army, urlhaus-filter (online hosts) | absent from all seven |
| urlscan.io | one public scan (2026-12-21) of the combined data file: HTTP 200, a gzip file, no verdict or label |
| URLhaus per-ASN feed for AS13335, where the site is hosted | no iptoasn.com URL (feed covers 2018 to 2026) |
| iptoasn-webservice issue tracker | no report of blocking or abuse |

One unverified lead: a web search summary said URLhaus has a host page for iptoasn.com whose only URL is the
`ip2asn-v4` data file, marked offline, with a Spamhaus DBL "abused domain" note. The page itself sits behind a
browser check and could not be read, a second search did not repeat it, and the DBL does not list the domain today.
If that entry exists, it describes someone reporting the public data file as a malware URL. That would explain how
an automated collector picked the domain up.

**4. The local copy.** `data/atlas/ip2asn/ip2asn-combined.tsv.gz` (15 Oct 2026, SHA-256 `63b505a3...7dd8a50`) is a
valid gzip of 723,079 lines. Every line has five tab-separated fields: two IP addresses that parse, an integer ASN,
a two-letter country code or `None`, and an AS name. No control characters, URLs or script markers. The few names
that start with `-`, `+` or `@` are AS names. It is a plain data table.

## Not checked

- URLhaus and ThreatFox records: their exports and APIs have needed an Auth-Key since 2026-10-21.
- VirusTotal (needs a login or API key) and the Internet Archive (offline at the time).
- Why the collector chose the domain: the list publishes no per-entry source.
- The live site and its current files: not contacted, by design.

## Side observation

The pipeline logged the same row count (458,958 IPv4 rows) every day from 30 Nov to 12 Dec, and the urlscan record
shows the combined file's gzip timestamp as 1 Nov 2026. The dataset may not have changed since early November. This
is separate from the block and is not verified against the site.

## Reproduce

```sh
# 1. Which list blocks it (read-only)
sqlite3 'file:/etc/pihole/gravity.db?mode=ro' "SELECT g.domain, a.address, datetime(a.date_added,'unixepoch')
  FROM gravity g JOIN adlist a ON a.id = g.adlist_id WHERE g.domain LIKE '%iptoasn%';"
zgrep -h -B14 'Fetching IPv4 Geo' logs/cron.log.2026-12-13-0800.log.gz | grep -E '^\[2026|IPv4 Geo'
# 2. Category and first appearance
R=https://raw.githubusercontent.com/Tempest-Solutions-Company/pihole_blocklists
for f in malware phishing c2_servers banking_trojan; do curl -s $R/main/$f.txt | grep -c -x iptoasn.com; done
curl -s $R/03153d450158570b3877685ce4ef5e5201ad3aa7/malware.txt | grep -c -x iptoasn.com   # 1
curl -s $R/f18c5bf80f1a0b1776cb69d750751887ab84b77a/malware.txt | grep -c -x iptoasn.com   # 0 (previous commit)
gh api 'search/issues?q=iptoasn+repo:Tempest-Solutions-Company/pihole_blocklists' --jq .total_count   # 0
# 3. Reputation
curl -s https://api.quad9.net/search/iptoasn.com
curl -s 'https://transparencyreport.google.com/transparencyreport/api/v3/safebrowsing/status?site=iptoasn.com'
dig +short iptoasn.com.dbl.spamhaus.org; dig +short dbltest.com.dbl.spamhaus.org   # empty; 127.0.1.2
curl -s 'https://urlscan.io/api/v1/search/?q=domain:iptoasn.com'
# 4. Local file
gzip -t data/atlas/ip2asn/ip2asn-combined.tsv.gz && zcat data/atlas/ip2asn/ip2asn-combined.tsv.gz | awk -F'\t' '{print NF}' | sort | uniq -c
```

## Reported upstream

Filed as a false positive on 2026-12-24, after the checks above:
https://github.com/Tempest-Solutions-Company/pihole_blocklists/issues/27

## Options (not applied)

Allowlist `iptoasn.com` in the DNS filter, or leave the block and keep using cached copies. Changing the filter is a
host decision and was not done here.
