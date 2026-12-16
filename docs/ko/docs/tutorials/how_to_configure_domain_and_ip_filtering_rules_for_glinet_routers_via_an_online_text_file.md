# 온라인 텍스트 파일로 GL.iNet 라우터의 도메인 및 IP 필터링 규칙을 설정하는 방법 {#how-to-configure-domain-and-ip-filtering-rules-for-glinet-routers-via-an-online-text-file}

펌웨어 v4.7부터 다음 기능에서 온라인 텍스트 파일 URL을 통해 규칙을 가져올 수 있습니다.

- VPN Policy Based on Target Domains or IP Addresses (VPN 아래)
- Add a New Ruleset (Parental Control 아래)

이 튜토리얼에서는 온라인 텍스트 파일을 사용하여 GL.iNet 라우터의 도메인 및 IP 필터링 규칙을 가져오는 방법을 설명합니다.

## 지원되는 URL 및 파일 형식 {#supported-url-file-formats}

지원되는 URL 형식은 다음과 같습니다.

- 일반 텍스트 파일 URL (HTTP/HTTPS)
- GitHub Raw 콘텐츠 URL

지원되는 파일 유형은 `.txt`, `.conf`, `.log` 및 기타 일반 텍스트 형식입니다.

**참고**: `.exe`, `.zip`, `.jpg`, `.png` 등의 바이너리 파일은 지원되지 않습니다.

## GitHub에서 텍스트 파일 호스팅하기 {#use-github-to-host-text-file}

공개 GitHub 저장소에 텍스트 파일을 호스팅하는 경우 일반 GitHub URL이 아닌 원시 콘텐츠 URL을 사용해야 합니다.

예를 들어 다음 GitHub URL은 원시 콘텐츠가 아닌 웹 콘텐츠를 가리킵니다.

`https://github.com/SecOps-Institute/FacebookIPLists/blob/master/facebook_ipv4_cidr_blocks.lst`

라우터가 올바른 콘텐츠를 다운로드하도록 다음 형식의 원시 콘텐츠 URL을 사용하세요.

`https://raw.githubusercontent.com/SecOps-Institute/FacebookIPLists/master/facebook_ipv4_cidr_blocks.lst`

이렇게 하면 라우터가 파일의 일반 텍스트 콘텐츠를 가져올 수 있습니다.

## VPN 정책의 필터 형식 (도메인/IP) {#filter-formats-for-vpn-policy-domainip}

"VPN Policy Based on Target Domain or IP Address" 기능은 온라인 텍스트 파일에서 다음 필터 형식을 지원합니다.

* 도메인 이름: `netflix.com`과 같은 도메인 이름을 사용하세요(모든 하위 도메인과 일치).
* 하위 도메인: `www.netflix.com`과 같이 전체 하위 도메인을 지정하세요(해당 하위 도메인에만 일치).
* CIDR 범위: `192.168.10.0/24`와 같이 CIDR 표기법을 사용하여 IP 주소 범위를 지정하세요.
* IPv4 주소: `192.168.10.10`과 같이 개별 IPv4 주소를 지정하세요.

## 자녀 보호 기능의 필터 형식 (규칙 집합) {#filter-formats-for-parental-control-ruleset}

Parental Control의 "Add a New Ruleset" 기능은 온라인 텍스트 파일에서 다음 필터 형식을 지원합니다.

* 도메인 이름: `instagram.com`과 같은 도메인 이름을 사용하세요(모든 하위 도메인과 일치).
* 하위 도메인: `www.instagram.com`과 같이 전체 하위 도메인을 지정하세요(해당 하위 도메인에만 일치).

온라인 텍스트 파일을 만들 때는 한 줄에 하나의 필터를 입력하세요. 라우터는 지정된 형식에 따라 각 줄을 처리하고 VPN 또는 Parental Control 기능에 해당 규칙을 적용합니다.

이러한 필터 형식을 따르면 라우터의 VPN 및 Parental Control 기능을 설정하는 온라인 텍스트 파일을 쉽게 만들고 관리할 수 있습니다.

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
