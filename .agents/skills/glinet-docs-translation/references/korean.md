# Korean Translation Rules {#korean-translation-rules}

Use language code `ko` and display name `한국어`. The language root is `docs/ko/`, with site path `/router/ko/4/`. Documentation localization does not establish that the router firmware UI or downloadable manuals support Korean.

## Maintenance Boundaries {#maintenance-boundaries}

Korean is an active translation target. Maintain it in routine syncs, default reports/checks, `mark --lang all`, automated patch validation, scheduled builds, deployment configuration, and the public language selector alongside the other localized languages. The public-launch integration enables this infrastructure on merge; do not infer a live deployment from configuration, a successful build, or merge alone. A deployment claim requires a deployment receipt, and browser acceptance is recorded separately.

- Use current English sources only, including navigation, redirects, templates, and visible JavaScript strings. Record the English baseline for each translation batch; do not use another translation as the source.
- Maintain all eligible English articles in reviewed incremental batches, including new pages and their dependencies.
- Keep the whole Downloads page outside the Korean translation scope and point the homepage Manuals card and other relevant entry points explicitly to `/router/en/4/downloads/`. Do not create a Korean download list or infer Korean PDF URLs. Change this policy only with a separate request supported by actual manual availability.
- Keep the English-only trailing Regulatory Statements exclusion. Do not copy localized-only legal declarations from other languages or generate new Korean declarations.
- Record only reviewed Korean translations that pass the checks below. Do not manually edit `.translation-cache.json` or fabricate cache records to hide pending work.
- The user explicitly authorized public launch without a mandatory Korean-reader review and assigned browser acceptance to the user after deployment. This waiver is not human approval of the translation or evidence that browser acceptance passed.

## Translation Workflow {#translation-workflow}

- Translate complete dependency chains in one reviewed batch, or wait until prerequisite translations have merged. Preserve source-relative article links; do not introduce English-site fallbacks in new translations.
- Update Markdown, `docs/ko/mkdocs.yml`, navigation, and source redirects together when an English change requires them. Keep navigation and redirects complete and resolving; do not defer routine configuration maintenance to a separate final integration. Verify generated search and source-relative links for affected pages.
- When translating a target referenced by an existing English fallback, replace that fallback with the corresponding local link and refresh its translation-cache record.
- Keep article inventories, coverage counts and per-batch progress out of this reference and the README; use PR descriptions for task-specific reporting.
- Submit translation batches serially. Start the next branch from fetched current master only after the preceding batch has merged. Record genuine cache updates for all changed Korean files, including navigation/configuration, and retain applicable regression tests.

Preview with `..\Scripts\mkdocs.exe serve -f docs/ko/mkdocs.fast.yml`. Use `docs/ko/mkdocs.yml --strict` for final builds. Automated checks establish structural and build results, not human translation approval or browser/mobile acceptance.

## Maintenance Checks {#maintenance-checks}

Run from the repository root, using the actual changed pages:

```bash
python scripts/anchors.py check --lang ko
python scripts/i18n_check.py interface_guide/example.md --lang ko
python scripts/translation_delta.py --langs ko
python scripts/translation_delta.py mark docs/en/docs/interface_guide/example.md --lang ko --model <actual-model>
python scripts/translation_delta.py diff docs/en/docs/interface_guide/example.md --lang ko
```

Replace `interface_guide/example.md` with a real reviewed page. Scoped i18n checks fail when a requested page or translation is missing. Also run `python scripts/i18n_check.py --lang ko` to enforce whole-site coverage and complete redirect parity, and follow the skill's all-language final validation. Do not rely on bootstrap exceptions for missing pages or redirects. `mark` refuses missing or invalid targets. Stage each changed Korean file together with its valid cache record. Downloads remains excluded from marking and translation. Korean is included in default checks, all-language cache operations, and scheduled patch validation.

## Style and Spacing {#style-and-spacing}

- Use concise, professional Korean. Use `-합니다` for explanations and `-하세요` for instructions consistently; avoid switching to casual endings such as `-해요` or terse informal commands.
- Prefer direct instructions such as `선택하세요`, `클릭하세요`, `입력하세요`, and `연결하세요`. Avoid unnecessary `당신` or repeated references to the user.
- Use natural Korean word order rather than following English syntax. Keep warnings and conditions explicit; do not soften requirements into suggestions.
- Separate English abbreviations and Korean nouns where appropriate, for example `IP 주소`, `VPN 클라이언트`, and `DNS 서버`. Attach particles directly, for example `VPN을` and `Wi-Fi에`. Do not alter literal values or identifiers to improve spacing.
- Use Korean punctuation and normal sentence spacing; do not import Japanese punctuation or Chinese word choices. Do not leave English sentences in prose except intentional quotations or literal UI text.

## Terminology {#terminology}

These preferred translations apply to explanatory prose and documentation navigation, not unverified firmware UI labels. Keep terminology corrections consistent across the Korean content.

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
- Translate website navigation, homepage cards, feedback prompts, consent text, and accessibility labels, except the generic YouTube iframe title, which stays `YouTube video player` in English under `common.md`. Preserve existing titles describing specific video content. Keep consent categories, callbacks, analytics behavior, identifiers, and non-text resource URLs equivalent to English.
- Follow `common.md` for Markdown and shared heading IDs. Translate the visible title only; copy its full explicit English-derived ID, including any section-context prefix, and preserve matching anchor links.
- Distinguish the router, device, client, server, and remote peer. Do not interchange traffic sources and destinations, or matched and excluded traffic.
- Preserve whether unmatched traffic is blocked, allowed, or sent over local WAN; whether failover uses another tunnel or All Other Traffic; and whether a setting is global or per-tunnel. Do not describe failover as load balancing.
- Review `only`, `all`, `must`, negation, defaults, and enabled/disabled states carefully. Translate the stated behavior without adding inferred security guarantees or Korean-specific compatibility claims.

## Review and Acceptance {#review-and-acceptance}

- Do not label automated translation or review as human-approved. Korean-reader review is not a mandatory launch gate under the user's explicit waiver; record any actual human review only with its evidence.
- Verify that Korean reads naturally and that remaining English is intentional UI text, a proper name, a technical identifier, or a quotation.
- Verify heading IDs, Markdown structure, images, links, code, warnings, limits, and technical values against English.
- Browser acceptance belongs to the user after deployment and is separate from translation review, repository checks, strict builds, and the deployment receipt. Its scope includes Korean fonts and wrapping on desktop and phone, real Korean search results, navigation and deep links, homepage and consent dialogs, and image-viewer accessibility labels. Record results only when supplied or observed; do not invent completion or turn this post-deployment acceptance into a mandatory prelaunch gate.
- Run Korean repository checks and normal strict builds as part of all-active-language validation. Report unavailable checks or unresolved issues; do not bypass errors with fabricated cache records or unexplained allowlist entries.
