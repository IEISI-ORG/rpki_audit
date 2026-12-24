# NZ networks without RPKI ROAs

Generated 2026-12-06 00:53 UTC by `analyze_unsigned_asns.py --cc NZ`.

- Routes: RIPE RIS dumps from rrc00, rrc14, rrc19, rrc23 and rrc24 (2026-12-05). A prefix counts when at least 2 RIS peers carry it with this origin (61 pairs seen by fewer were left out).
- ROAs: rpki-client VRP export, built 2026-12-06T00:29:59Z (1,043,848 VRPs, five RIR trust anchors).
- Each route is checked with RFC 6811. **No ROA** means every prefix the network originates is NotFound.
- Order: customer cone (all customers below the network in the project's inferred topology), then announced IPv4 space, then IPv6 space.
- Space is the announced address space with overlaps removed, in IPv4 /24s and IPv6 /48s.
- Verdict is the audit's ROV verdict for the network (whether it filters invalid routes), which is separate from signing.

## Summary

- NZ networks in the audit: 699
- Originating routes in RIS: 422; not seen originating anything: 277
- **No ROA: 131** (31% of routed networks), 1,069 IPv4 /24s and 995,369 IPv6 /48s
- Partly signed: 44; fully signed: 247

## Networks with no ROA

| # | ASN | Network | Cone | IPv4 space | IPv6 space | Prefixes (v4/v6) | ROV verdict |
|---:|---|---|---:|---|---|---|---|
| 1 | AS18400 | Xtreme Networks Limited | 17 | 37 x /24 | 8,192 x /48 | 5/2 | VULNERABLE |
| 2 | AS9245 | COMPASS NZ | 3 | 100 x /24 | 65,536 x /48 | 12/1 | ACTIVE LOCAL ROV |
| 3 | AS18015 | Fastcom Limited | 3 | 61 x /24 | 65,536 x /48 | 21/1 | UNRELIABLE |
| 4 | AS132255 | PrimoWireless Ltd | 1 | 31 x /24 | none | 15/0 | STUB: PASSIVE (Clean Pipe) |
| 5 | AS24398 | Auckland University of Technology | 0 | 256 x /24 | 65,536 x /48 | 3/1 | STUB: VOLATILE |
| 6 | AS45138 | Christchurch Polytechnic Institute | 0 | 64 x /24 | none | 1/0 | STUB: VULNERABLE |
| 7 | AS45179 | SiteHost New Zealand | 0 | 51 x /24 | 65,536 x /48 | 13/4 | STUB: VULNERABLE |
| 8 | AS4667 | GNS Science New Zealand | 0 | 32 x /24 | none | 1/0 | STUB: VULNERABLE |
| 9 | AS2570 | Spark New Zealand Trading Ltd | 0 | 25 x /24 | 1 x /48 | 23/1 | STUB: VULNERABLE |
| 10 | AS18353 | Spark New Zealand Trading Ltd | 0 | 19 x /24 | 7 x /48 | 19/7 | STUB: VULNERABLE |
| 11 | AS24111 | nzwireless LTD | 0 | 16 x /24 | none | 1/0 | STUB: VULNERABLE |
| 12 | AS55454 | Two Degrees Mobile Limited | 0 | 16 x /24 | none | 1/0 | STUB: VULNERABLE |
| 13 | AS131272 | The Open Polytechnic of New Zealand | 0 | 16 x /24 | none | 8/0 | STUB: VULNERABLE |
| 14 | AS133928 | Manukau Institute of Technology and Unitec | 0 | 12 x /24 | none | 2/0 | STUB: VULNERABLE |
| 15 | AS4830 | Westpac New Zealand Ltd | 0 | 11 x /24 | none | 11/0 | STUB: VULNERABLE |
| 16 | AS24318 | Ministry of Education | 0 | 11 x /24 | none | 11/0 | STUB: PASSIVE (Clean Pipe) |
| 17 | AS45249 | Waikato Institute of Technology, | 0 | 11 x /24 | none | 11/0 | STUB: VULNERABLE |
| 18 | AS38437 | Wicked Networks | 0 | 10 x /24 | 65,536 x /48 | 4/1 | STUB: VULNERABLE |
| 19 | AS45641 | Advantage Limited | 0 | 10 x /24 | 65,536 x /48 | 12/1 | STUB: VULNERABLE |
| 20 | AS55936 | Spark Digital New Zealand Ltd | 0 | 10 x /24 | none | 8/0 | STUB: VULNERABLE |
| 21 | AS133399 | HI-TECH SOLUTIONS LIMITED | 0 | 9 x /24 | 65,536 x /48 | 3/1 | STUB: VULNERABLE |
| 22 | AS56068 | Lightspeed Technology Group Limited | 0 | 8 x /24 | 65,537 x /48 | 3/2 | STUB: VULNERABLE |
| 23 | AS38626 | NEW ZEALAND INSTITUTE FOR PUBLIC HEALTH AND FORENSIC SCIENCE LIMITED | 0 | 8 x /24 | none | 6/0 | STUB: VULNERABLE |
| 24 | AS38906 | Otago Polytechnic. | 0 | 8 x /24 | none | 8/0 | STUB: VULNERABLE |
| 25 | AS45787 | Whitireia and Weltec Institute of Technology | 0 | 8 x /24 | none | 4/0 | STUB: VULNERABLE |
| 26 | AS132744 | The Virus Centre Ltd | 0 | 8 x /24 | none | 8/0 | STUB: VULNERABLE |
| 27 | AS132881 | OmniNet Ltd | 0 | 8 x /24 | none | 5/0 | STUB: VULNERABLE |
| 28 | AS133887 | CyberHub Ltd | 0 | 8 x /24 | none | 2/0 | STUB: PASSIVE (Clean Pipe) |
| 29 | AS132692 | GlobiCom Limited | 0 | 7 x /24 | 65,536 x /48 | 7/1 | STUB: VULNERABLE |
| 30 | AS136990 | Inland Revenue Department | 0 | 7 x /24 | none | 4/0 | STUB: PASSIVE (Clean Pipe) |
| 31 | AS134429 | GREENFIELDS INTERNET (2019) LTD | 0 | 5 x /24 | none | 3/0 | STUB: VULNERABLE |
| 32 | AS131198 | Mediatribe Limited | 0 | 4 x /24 | 65,536 x /48 | 3/1 | STUB: VULNERABLE |
| 33 | AS136524 | Zylex Computers Limited | 0 | 4 x /24 | 65,536 x /48 | 3/1 | STUB: UNRELIABLE |
| 34 | AS137262 | InTune Technologies Limited | 0 | 4 x /24 | 65,536 x /48 | 1/1 | STUB: VULNERABLE |
| 35 | AS38064 | InternetNZ (.nz tld) | 0 | 4 x /24 | 9 x /48 | 4/9 | STUB: VULNERABLE |
| 36 | AS133188 | MWH Sydney POP | 0 | 4 x /24 | 1 x /48 | 1/1 | STUB: VULNERABLE |
| 37 | AS38294 | Serverworks Content Provider | 0 | 4 x /24 | none | 1/0 | STUB: VULNERABLE |
| 38 | AS55524 | Toi Ohomai Institute of Technology | 0 | 4 x /24 | none | 1/0 | STUB: VULNERABLE |
| 39 | AS55729 | Pacific Technology Solutions Ltd | 0 | 4 x /24 | none | 4/0 | STUB: VULNERABLE |
| 40 | AS58444 | Weta Digital Ltd | 0 | 4 x /24 | none | 1/0 | STUB: VULNERABLE |
| 41 | AS131168 | Windcave Limited | 0 | 4 x /24 | none | 2/0 | STUB: PASSIVE (Clean Pipe) |
| 42 | AS132534 | Healthlink Limited | 0 | 4 x /24 | none | 3/0 | STUB: VULNERABLE |
| 43 | AS132840 | Neos Systems Limited | 0 | 4 x /24 | none | 3/0 | STUB: VULNERABLE |
| 44 | AS136595 | EXCELLENT SOFTWARE LIMITED | 0 | 4 x /24 | none | 1/0 | STUB: VULNERABLE |
| 45 | AS138187 | AYONE COMPUTERS LIMITED | 0 | 4 x /24 | none | 4/0 | STUB: VULNERABLE |
| 46 | AS139828 | Ministry of Social Development | 0 | 4 x /24 | none | 4/0 | STUB: VULNERABLE |
| 47 | AS153350 | Orbit Broadband Limited | 0 | 4 x /24 | none | 2/0 | STUB: VULNERABLE |
| 48 | AS45285 | InternetNZ (.nz tld) | 0 | 3 x /24 | 9 x /48 | 3/9 | STUB: VULNERABLE |
| 49 | AS133532 | ASN for .nz InternetNZ Registry Content | 0 | 3 x /24 | 2 x /48 | 3/2 | STUB: VULNERABLE |
| 50 | AS10110 | Manukau Institute of Technology and Unitec | 0 | 3 x /24 | none | 3/0 | STUB: VULNERABLE |
| 51 | AS23916 | House of Travel Holdings Ltd | 0 | 3 x /24 | none | 3/0 | STUB: VULNERABLE |
| 52 | AS55516 | Universal College of Learning | 0 | 3 x /24 | none | 2/0 | STUB: VULNERABLE |
| 53 | AS55759 | Ministry of Foreign Affairs and Trade | 0 | 3 x /24 | none | 3/0 | STUB: VULNERABLE |
| 54 | AS133636 | Fisheye Limited | 0 | 3 x /24 | none | 3/0 | STUB: VULNERABLE |
| 55 | AS134118 | Beca Corporate Holdings Limited | 0 | 3 x /24 | none | 3/0 | STUB: VULNERABLE |
| 56 | AS137920 | Suncorp Group New Zealand Ltd | 0 | 3 x /24 | none | 3/0 | STUB: VULNERABLE |
| 57 | AS135021 | TMG Cloudland Limited | 0 | 2 x /24 | 65,536 x /48 | 1/1 | STUB: VULNERABLE |
| 58 | AS136559 | Omega Networks | 0 | 2 x /24 | 65,536 x /48 | 1/1 | STUB: VULNERABLE |
| 59 | AS140602 | Enable Services Limited | 0 | 2 x /24 | 65,536 x /48 | 3/3 | STUB: PASSIVE (Clean Pipe) |
| 60 | AS23869 | InternetNZ infrastructure for NZ TLD SRS and DNS servers | 0 | 2 x /24 | 4,096 x /48 | 2/1 | STUB: VULNERABLE |
| 61 | AS149479 | TANK. Webservices Limited | 0 | 2 x /24 | 1 x /48 | 3/1 | STUB: VULNERABLE |
| 62 | AS4831 | Melco Sales (NZ) Ltd | 0 | 2 x /24 | none | 2/0 | STUB: VULNERABLE |
| 63 | AS55719 | Reserve Bank of New Zealand | 0 | 2 x /24 | none | 2/0 | STUB: PASSIVE (Clean Pipe) |
| 64 | AS55746 | Western Institute of Technology at Taranaki, | 0 | 2 x /24 | none | 1/0 | STUB: VULNERABLE |
| 65 | AS55926 | Mercury NZ Limited | 0 | 2 x /24 | none | 3/0 | STUB: VULNERABLE |
| 66 | AS132143 | Harbour City Security Limited | 0 | 2 x /24 | none | 2/0 | STUB: VULNERABLE |
| 67 | AS132450 | New Era IT Ltd | 0 | 2 x /24 | none | 2/0 | STUB: VULNERABLE |
| 68 | AS133857 | Callaghan Innovation | 0 | 2 x /24 | none | 2/0 | STUB: VULNERABLE |
| 69 | AS134436 | The Instillery Group Limited | 0 | 2 x /24 | none | 2/0 | STUB: VULNERABLE |
| 70 | AS134746 | Z Energy Ltd | 0 | 2 x /24 | none | 2/0 | STUB: VULNERABLE |
| 71 | AS135154 | Genesis Energy Limited | 0 | 2 x /24 | none | 3/0 | STUB: VULNERABLE |
| 72 | AS137052 | NZX Limited | 0 | 2 x /24 | none | 2/0 | STUB: VULNERABLE |
| 73 | AS137495 | Skyline Networks NZ Ltd | 0 | 2 x /24 | none | 3/0 | STUB: VULNERABLE |
| 74 | AS138355 | Warner Telecommunication LTD | 0 | 2 x /24 | none | 2/0 | STUB: VULNERABLE |
| 75 | AS140055 | Timaru District Council | 0 | 2 x /24 | none | 2/0 | STUB: VULNERABLE |
| 76 | AS140548 | Reserve Bank of New Zealand | 0 | 2 x /24 | none | 2/0 | STUB: PASSIVE (Clean Pipe) |
| 77 | AS140680 | NRG Automation Ltd | 0 | 2 x /24 | none | 1/0 | STUB: PASSIVE (Clean Pipe) |
| 78 | AS153389 | Tasman District Council | 0 | 2 x /24 | none | 2/0 | STUB: VULNERABLE |
| 79 | AS9325 | Spark New Zealand Trading Ltd | 0 | 1 x /24 | 1 x /48 | 1/1 | STUB: VULNERABLE |
| 80 | AS55857 | Harvest Electronics NZ Limited | 0 | 1 x /24 | 1 x /48 | 1/1 | STUB: VULNERABLE |
| 81 | AS133745 | InternetNZ | 0 | 1 x /24 | 1 x /48 | 1/1 | STUB: VULNERABLE |
| 82 | AS134156 | Cover Communications Limited | 0 | 1 x /24 | 1 x /48 | 1/1 | STUB: VULNERABLE |
| 83 | AS137217 | BLUE STAR GROUP (NEW ZEALAND) LIMITED | 0 | 1 x /24 | 1 x /48 | 1/1 | STUB: VULNERABLE |
| 84 | AS137469 | Signify Limited | 0 | 1 x /24 | 1 x /48 | 1/1 | STUB: VULNERABLE |
| 85 | AS140874 | Rapidweb Networks Limited | 0 | 1 x /24 | 1 x /48 | 1/1 | STUB: VULNERABLE |
| 86 | AS153375 | Cover Communications Limited | 0 | 1 x /24 | 1 x /48 | 1/1 | STUB: VULNERABLE |
| 87 | AS2756 | Ernst & Young | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 88 | AS45140 | Christ College Christchurch ASN | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 89 | AS45190 | International Terminal | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 90 | AS45473 | SOLNETSOLUTIONS-NZ | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 91 | AS45633 | Slush Technologies AS V4 Transit | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 92 | AS55485 | 1 Francis Street | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 93 | AS55715 | 113 Bank Street | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 94 | AS55887 | Diocesan School for Girls | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 95 | AS56174 | Eagle Technology Group Ltd | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 96 | AS63519 | 73 Sydney St | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 97 | AS131187 | Teritary Education Commission | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 98 | AS131202 | Gravity Internet Ltd | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 99 | AS131318 | Wialus Solutions Limited | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 100 | AS132083 | FOUNDATION CLOUD SERVICES LIMITED | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 101 | AS132284 | Radio New Zealand | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 102 | AS132723 | Tararua District Council | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 103 | AS132887 | Counties Energy Limited | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 104 | AS133108 | Wanganui District Council | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 105 | AS133455 | SKYCITY Entertainment Group Limited | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 106 | AS133537 | Downer New Zealand Limited | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 107 | AS133604 | MidCentral District Health Board | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 108 | AS133870 | Brand Developers Limited | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 109 | AS134131 | Whakatane District Council | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 110 | AS134845 | Wellington International Airport Limited | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 111 | AS135087 | Sweep Internet NZ Limited | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 112 | AS135288 | Auckland Museum Trust Board | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 113 | AS135385 | Gough Group Limited | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 114 | AS135626 | Electra Limited | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 115 | AS136015 | NETWORK SERVICE PROVIDERS LIMITED | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 116 | AS136157 | AFFCO New Zealand Ltd | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 117 | AS136269 | BPAC CLINICAL SOLUTIONS LP | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 118 | AS137465 | Simplyfree Limited | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 119 | AS137472 | Freightways Information Services Limited | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 120 | AS137957 | OMV NEW ZEALAND LIMITED | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 121 | AS139271 | Simpson Grierson Limited | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 122 | AS139694 | Kiwibank Limited | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 123 | AS139695 | Kiwibank Limited | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 124 | AS139748 | Health New Zealand | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 125 | AS140685 | CHAPMAN TRIPP HOLDINGS LIMITED | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 126 | AS140851 | Ryman Healthcare Limited | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 127 | AS141183 | Kiwibank Limited | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 128 | AS141228 | Monitor New Zealand Limited | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 129 | AS150409 | Entity Communications Limited | 0 | 1 x /24 | none | 1/0 | STUB: VULNERABLE |
| 130 | AS153036 | Tait Limited | 0 | none | 1 x /48 | 0/1 | STUB: PASSIVE (Clean Pipe) |
| 131 | AS205810 | COSMIC DUCK LIMITED | 0 | none | 1 x /48 | 0/1 | STUB: PASSIVE (Clean Pipe) |

## Networks with some unsigned prefixes

Same order. Unsigned space is the NotFound part only.

| # | ASN | Network | Cone | Unsigned IPv4 | Unsigned IPv6 | Valid / Invalid / NotFound | ROV verdict |
|---:|---|---|---:|---|---|---|---|
| 1 | AS9790 | Two Degrees Networks Limited | 266 | 53 x /24 | none | 50 / 2 / 18 | INCONSISTENT |
| 2 | AS45177 | Devoli | 146 | 11 x /24 | none | 191 / 0 / 5 | REGRESSED |
| 3 | AS135069 | Feenix Communications Limited | 141 | 10 x /24 | none | 16 / 0 / 5 | PASSIVE (Clean Pipe) |
| 4 | AS4648 | Spark New Zealand | 135 | 245 x /24 | 65,537 x /48 | 18 / 0 / 154 | PASSIVE (Clean Pipe) |
| 5 | AS56030 | Voyager Internet Ltd. | 34 | 48 x /24 | 16 x /48 | 27 / 0 / 13 | VULNERABLE |
| 6 | AS23838 | Solarix Networks Limited | 25 | 3 x /24 | none | 29 / 0 / 3 | VULNERABLE (Atlas Verified) |
| 7 | AS24324 | Kordia Limited | 18 | 3 x /24 | none | 21 / 0 / 3 | PARTIAL: VULNERABLE (Mixed) |
| 8 | AS4771 | Spark New Zealand Trading Ltd. | 17 | 2,914 x /24 | 6,902 x /48 | 4 / 0 / 471 | VULNERABLE (Atlas Verified) |
| 9 | AS64073 | Vetta Group | 14 | none | 4,096 x /48 | 68 / 0 / 1 | PASSIVE (Clean Pipe) |
| 10 | AS4049 | CELLO GROUP LIMITED | 13 | 12 x /24 | 65,536 x /48 | 36 / 0 / 7 | VULNERABLE (Atlas Verified) |
| 11 | AS23655 | 2degrees Networks Limited | 12 | 60 x /24 | 524,288 x /48 | 66 / 0 / 19 | ACTIVE LOCAL ROV |
| 12 | AS45267 | Lightwire LTD | 8 | 4 x /24 | none | 18 / 0 / 3 | PARTIAL: VULNERABLE (Mixed) |
| 13 | AS17705 | InSPire Net Ltd | 7 | 2 x /24 | none | 30 / 0 / 2 | PARTIAL: VULNERABLE (Mixed) |
| 14 | AS24183 | DTS LTD | 6 | 1 x /24 | none | 12 / 0 / 1 | PASSIVE (Clean Pipe) |
| 15 | AS17492 | Vector Communications LTD. | 5 | 2 x /24 | none | 18 / 0 / 2 | VULNERABLE |
| 16 | AS132040 | Vital Data Ltd | 4 | 1 x /24 | none | 21 / 0 / 1 | VULNERABLE |
| 17 | AS18119 | ACSData | 3 | 2 x /24 | none | 13 / 0 / 2 | PARTIAL: VULNERABLE (Mixed) |
| 18 | AS9303 | The Digital Lab 2007 Limited | 2 | 17 x /24 | none | 34 / 0 / 4 | PARTIAL: VULNERABLE (Mixed) |
| 19 | AS10022 | Datacom Systems Ltd | 1 | 7 x /24 | none | 25 / 0 / 7 | STUB: VULNERABLE |
| 20 | AS23905 | Victoria University of Wellington | 1 | 43 x /24 | none | 2 / 0 / 8 | STUB: VOLATILE |
| 21 | AS132347 | MikiPro Ltd | 1 | 1 x /24 | none | 13 / 0 / 1 | STUB: VULNERABLE |
| 22 | AS133878 | UNICOM NEW ZEALAND LIMITED | 1 | 12 x /24 | none | 1 / 0 / 10 | STUB: VULNERABLE |
| 23 | AS135047 | NTT NEW ZEALAND LIMITED | 1 | 7 x /24 | none | 2 / 0 / 7 | STUB: VULNERABLE |
| 24 | AS133090 | Fusion Networks | 1 | 1 x /24 | none | 6 / 0 / 1 | STUB: VULNERABLE |
| 25 | AS45809 | ASN for .nz registry content | 1 | 1 x /24 | none | 10 / 0 / 1 | STUB: VULNERABLE |
| 26 | AS9431 | The University of Auckland | 0 | 258 x /24 | 1 x /48 | 1 / 0 / 4 | STUB: VULNERABLE |
| 27 | AS45946 | Air New Zealand Limited | 0 | 256 x /24 | none | 3 / 0 / 6 | STUB: VULNERABLE |
| 28 | AS133499 | HostRoyale Technologies Pvt Ltd | 0 | 11 x /24 | none | 59 / 0 / 5 | STUB: VULNERABLE |
| 29 | AS9889 | Two Degrees Mobile Limited | 0 | 2 x /24 | none | 12 / 0 / 2 | STUB: VULNERABLE |
| 30 | AS139656 | ANZ BANK NEW ZEALAND LIMITED | 0 | 67 x /24 | none | 1 / 0 / 15 | STUB: VULNERABLE |
| 31 | AS140869 | Turing Group Limited | 0 | 18 x /24 | none | 47 / 0 / 15 | STUB: VULNERABLE |
| 32 | AS133124 | Spark Ventures | 0 | 27 x /24 | 16 x /48 | 0 / 1 / 10 | STUB: VULNERABLE |
| 33 | AS45475 | Amuri Net | 0 | 25 x /24 | none | 1 / 0 / 22 | STUB: VOLATILE |
| 34 | AS56304 | The Total Team Limited | 0 | 4 x /24 | none | 22 / 0 / 5 | STUB: VULNERABLE |
| 35 | AS134692 | IAG New Zealand | 0 | 12 x /24 | none | 3 / 0 / 3 | STUB: VULNERABLE |
| 36 | AS132264 | Callaghan Innovation | 0 | 1 x /24 | none | 2 / 0 / 1 | STUB: VULNERABLE |
| 37 | AS137267 | Sharp ICT | 0 | 2 x /24 | 65,537 x /48 | 3 / 0 / 4 | STUB: VULNERABLE |
| 38 | AS38900 | Unison Networks Limited | 0 | 2 x /24 | none | 5 / 0 / 1 | STUB: VULNERABLE |
| 39 | AS134099 | CASS - NZ Central Government | 0 | 2 x /24 | none | 1 / 0 / 2 | STUB: VULNERABLE |
| 40 | AS140870 | Accelerate Wireless Limited | 0 | 2 x /24 | none | 1 / 0 / 1 | STUB: VULNERABLE |
| 41 | AS199243 | Alex Smith | 0 | 2 x /24 | none | 11 / 0 / 2 | STUB: VULNERABLE |
| 42 | AS132305 | PTT NZ Limited | 0 | 1 x /24 | none | 2 / 0 / 1 | STUB: VULNERABLE |
| 43 | AS55747 | Southern Institute of Technology, | 0 | 1 x /24 | none | 1 / 0 / 1 | STUB: VULNERABLE |
| 44 | AS136499 | TMG Cloudland Limited | 0 | 1 x /24 | none | 1 / 0 / 1 | STUB: VULNERABLE |

Network names and tags: [bgp.tools](https://bgp.tools).
