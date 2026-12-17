# Korean Translation Rules {#korean-translation-rules}

Use language code `ko` and display name `한국어`. The planned language root is `docs/ko/`, with site path `/router/ko/4/`. Documentation localization does not establish that the router firmware UI or downloadable manuals support Korean.

## Rollout Boundaries {#rollout-boundaries}

A local-only Korean pilot exists under `docs/ko/`; Korean is not yet a published site or scheduled translation target. Explicit validation and cache commands support Korean, and staged/PR checks recognize changed Korean files. Default reports/checks, `mark --lang all`, the automated patch guard, scheduled translation builds, deployment, and the public selector still cover only the active sites. A partial Korean directory does not activate it.

- Use current English sources only, including navigation, redirects, templates, and visible JavaScript strings. Record the English baseline for each translation batch; do not use another translation as the source.
- Plan to cover all eligible English articles in reviewed batches. Confirm the launch scope before creating content, and do not expose a partial public site implicitly.
- For the initial rollout, keep Downloads outside the Korean translation scope and point the homepage Manuals card and other relevant entry points explicitly to `/router/en/4/downloads/`. Do not create a Korean download list or infer Korean PDF URLs. Revisit this policy separately if Korean manuals become available.
- Keep the English-only trailing Regulatory Statements exclusion. Do not copy localized-only legal declarations from other languages or generate new Korean declarations.
- Record only reviewed Korean translations that pass the explicit checks below. Do not manually edit `.translation-cache.json` or enable scheduled Korean translation while the site is incomplete.
- Review a small pilot before scaling up. Use the normal strict build and test actual Korean search, phone layout, navigation, and deep links before enabling deployment or public language switching.

## Local Pilot {#local-pilot}

The pilot contains the homepage, first-time setup, OpenVPN TCP/UDP comparison, admin password, time zone, WireGuard server setup, public IP checking, primary-router port forwarding, network storage, GL.iNet app, Security, Advanced Settings, WireGuard server-to-client-LAN access, LED indicator status, U-Boot version upgrade, Reset Firmware, OpenVPN TAP-S2S, online domain/IP filtering rules, U-Boot recovery, network repair/factory reset, web Admin Panel troubleshooting, Firewall, Port Forwarding, IPv6, Clients, Network Acceleration, Plug-ins, Network Mode, Mesh, Wi-Fi coverage/access points/transmit power, NAT Settings, UPnP, IGMP Snooping, Network Quality, Upgrade, manual firmware upgrade/downgrade, Log, mobile app log retrieval, Scheduled Tasks, Display Management, USB & Power, Toggle Button Settings, ACL, Security Scan, AdGuard Home, client blocking, Admin Access, UI Languages, Help, QoS, SQM, Data Statistics, DPI Engine, Content Filter, Tor, System Overview, Hardware Acceleration, Tailscale, and ZeroTier pages. The latest batch covers Tailscale and ZeroTier setup, WAN/LAN subnet access, exit-node and source-address behavior, and current/legacy service management workflows; it adds no cross-article dependency. Help preserves its source-relative homepage link. This documentation does not imply that a Korean firmware UI language pack is available. The manual upgrade/downgrade tutorial preserves its source-relative link to the existing Korean U-Boot recovery page. UPnP's source-relative Port Forwarding and DMZ links also resolve to the existing Korean article. The Network Mode reading chain includes its Mesh comparison and Wi-Fi deployment prerequisites. Dependency-first batches include the complete recovery/troubleshooting chain and the mutually linked legacy Firewall/current Port Forwarding pair. Existing WireGuard IPv6 and prerequisite port-forwarding entries link to their Korean targets. Add independent pages in separate PRs before translating pages that depend on them, or include a complete dependency chain in one reviewed batch. Preserve source-relative article links in new translations and do not introduce English-site fallbacks. WireGuard setup links to its translated prerequisite articles, and network storage exercises model tables and multi-platform tabs. Its navigation and redirect map include only translated targets. Untranslated article and homepage links explicitly use the matching English documentation URLs; the homepage identifies this as a local preview. When translating a linked target later, replace its English fallback with the corresponding local link and record the changed source baseline again. Do not copy the full English navigation or redirect map until their Korean targets exist.

Preview from the repository root with the parent virtual environment:

```powershell
..\Scripts\mkdocs.exe serve -f docs/ko/mkdocs.fast.yml
```

Use `docs/ko/mkdocs.yml --strict` for final builds, not the fast preview configuration. Korean search and revision-date locale are explicitly configured as `ko`. The pilot does not add a Korean public language-selector entry or change scheduled translation/deployment. It is an automated draft awaiting Korean-reader and full browser review, not an approved release.

## Explicit Bootstrap Checks {#explicit-bootstrap-checks}

Once the relevant Korean files exist, run from the repository root:

```bash
python scripts/anchors.py check --lang ko
python scripts/i18n_check.py interface_guide/example.md --lang ko
python scripts/translation_delta.py --langs ko
python scripts/translation_delta.py mark docs/en/docs/interface_guide/example.md --lang ko --model <actual-model>
python scripts/translation_delta.py diff docs/en/docs/interface_guide/example.md --lang ko
```

Replace `interface_guide/example.md` with a real reviewed page. Scoped i18n checks fail when a requested page or translation is missing. Changed-file checks and configuration marking permit not-yet-translated pages and not-yet-added English redirects during bootstrap, but still reject orphan pages and invalid or mismatched redirects already present in Korean. Before launch, run `python scripts/i18n_check.py --lang ko` to enforce whole-site coverage and complete redirect parity. `mark` refuses missing or invalid targets. Stage each changed Korean file together with its valid cache record; changed-file checks enforce this even while Korean is inactive. Downloads remains excluded from marking and bootstrap translation. The scheduled patch guard deliberately rejects Korean until a later, reviewed activation change.

## Style and Spacing {#style-and-spacing}

- Use concise, professional Korean. Use `-합니다` for explanations and `-하세요` for instructions consistently; avoid switching to casual endings such as `-해요` or terse informal commands.
- Prefer direct instructions such as `선택하세요`, `클릭하세요`, `입력하세요`, and `연결하세요`. Avoid unnecessary `당신` or repeated references to the user.
- Use natural Korean word order rather than following English syntax. Keep warnings and conditions explicit; do not soften requirements into suggestions.
- Separate English abbreviations and Korean nouns where appropriate, for example `IP 주소`, `VPN 클라이언트`, and `DNS 서버`. Attach particles directly, for example `VPN을` and `Wi-Fi에`. Do not alter literal values or identifiers to improve spacing.
- Use Korean punctuation and normal sentence spacing; do not import Japanese punctuation or Chinese word choices. Do not leave English sentences in prose except intentional quotations or literal UI text.

## Terminology {#terminology}

These preferred translations apply to explanatory prose and documentation navigation, not unverified firmware UI labels. Review them with the pilot and keep later terminology corrections consistent across the Korean content.

| English | Korean |
| --- | --- |
| router | 라우터 |
| firmware | 펌웨어 |
| web Admin Panel | 웹 관리 패널 |
| subnet / subnet mask | 서브넷 / 서브넷 마스크 |
| gateway / default gateway | 게이트웨이 / 기본 게이트웨이 |
| tunnel | 터널 |
| port forwarding | 포트 포워딩 |
| firewall | 방화벽 |
| IP address / MAC address | IP 주소 / MAC 주소 |
| wireless network / guest network | 무선 네트워크 / 게스트 네트워크 |
| access point | 액세스 포인트 |
| repeater | 리피터 |
| tethering | 테더링 |
| VPN client / VPN server | VPN 클라이언트 / VPN 서버 |
| remote access / remote peer | 원격 액세스 / 원격 피어 |
| listening port | 수신 대기 포트 |
| client virtual IP | 클라이언트 가상 IP |
| IP Masquerading | IP 마스커레이딩 |
| Global Mode / Policy Mode | 전역 모드 / 정책 모드 |
| All Other Traffic | 기타 모든 트래픽 |
| traffic source / traffic destination | 트래픽 출발지 / 트래픽 목적지 |
| routing / routing method | 라우팅 / 라우팅 방식 |
| failover | 장애 조치 |
| load balancing | 부하 분산 |
| site-to-site | 사이트 간 연결 (site-to-site) |
| Kill Switch | 킬 스위치 |
| port role / negotiated speed | 포트 역할 / 협상된 속도 |
| enabled / disabled | 활성화됨 / 비활성화됨 |
| enable / disable | 활성화 / 비활성화 |
| by default | 기본적으로 |
| upstream DNS server | 업스트림 DNS 서버 |
| cookie / cookie preferences | 쿠키 / 쿠키 설정 |

Keep brands, model names, protocols, and standards unchanged, including `GL.iNet`, `GoodCloud`, `GoodPAS`, `AstroWarp`, `OpenVPN`, `WireGuard`, `AdGuard Home`, `DDNS`, `WAN`, `LAN`, `MTU`, `DNS`, `SSID`, `TCP`, `UDP`, and `Wi-Fi`.

## UI and Technical Accuracy {#ui-and-technical-accuracy}

- Preserve literal product UI paths such as `**VPN** -> **VPN Dashboard**` when the source and screenshots show English. Use a Korean firmware label only when verified in the actual UI; do not substitute glossary terms as invented menu labels.
- Translate website navigation, homepage cards, feedback prompts, consent text, and accessibility labels. Keep consent categories, callbacks, analytics behavior, identifiers, and non-text resource URLs equivalent to English.
- Follow `common.md` for Markdown and shared heading IDs. Translate the visible title only; copy its full explicit English-derived ID, including any section-context prefix, and preserve matching anchor links.
- Distinguish the router, device, client, server, and remote peer. Do not interchange traffic sources and destinations, or matched and excluded traffic.
- Preserve whether unmatched traffic is blocked, allowed, or sent over local WAN; whether failover uses another tunnel or All Other Traffic; and whether a setting is global or per-tunnel. Do not describe failover as load balancing.
- Review `only`, `all`, `must`, negation, defaults, and enabled/disabled states carefully. Translate the stated behavior without adding inferred security guarantees or Korean-specific compatibility claims.

## Korean Review Before Launch {#korean-review-before-launch}

- Review the pilot with a Korean reader before expanding; do not label an automated draft as human-approved.
- Verify that Korean reads naturally and that remaining English is intentional UI text, a proper name, a technical identifier, or a quotation.
- Verify heading IDs, Markdown structure, images, links, code, warnings, limits, and technical values against English.
- Verify Korean fonts and wrapping on desktop and phone, real Korean search results, homepage and consent dialogs, and image-viewer accessibility labels.
- Run explicit Korean repository checks and normal strict builds when the site exists, in addition to the active-language checks. Report unavailable checks or unresolved issues; do not bypass errors with fabricated cache records or unexplained allowlist entries.
