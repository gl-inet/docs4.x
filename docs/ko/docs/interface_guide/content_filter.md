# 콘텐츠 필터 {#content-filter}

**참고**: 이 기능은 펌웨어 v4.9에서 도입되었습니다.

Mango 2 (GL-MG1300)와 같은 일부 모델은 펌웨어 v4.9 이상을 실행하더라도 메모리 부족으로 인해 Content Filter를 지원하지 않습니다. 자세한 내용은 [지원 모델](#supported-models)을 참조하세요.

---

Content Filter는 DPI 분류를 기반으로 작동하는 지능형 온라인 안전 기능입니다. 유해하거나 악성인 웹사이트를 자동으로 차단하여 네트워크를 깨끗하고 안전하게 유지하며, 특정 앱, 도메인 또는 IP 주소를 차단하는 사용자 지정 규칙도 지원합니다.

**참고**:

1. 라우터가 Drop-in Gateway 모드일 때는 Content Filter가 적용되지 않습니다.
2. Content Filter는 Network Acceleration과 함께 사용할 수 없습니다. Content Filter를 활성화하면 안정적인 성능을 유지하기 위해 Network Acceleration이 자동으로 비활성화됩니다.

## 지원 모델 {#supported-models}

??? "지원 모델"
    - GL-MT6000 (Fortify)
    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-E5800 (Mudi 7)
    - GL-MT5000 (Brume 3)
    - GL-MT3600BE (Beryl 7)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-MT6000 (Flint 2)
    - GL-MT3000 (Beryl AX)

??? "지원되지 않는 모델"
    - GL-MG1300 (Mango 2)
    - GL-X2000 (Spitz Plus)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-B3000 (Marble)
    - GL-AX1800 (Flint)
    - GL-AXT1800 (Slate AX)
    - GL-SFT1200 (Opal)
    - GL-MT1300 (Beryl)
    - GL-E750/E750V2 (Mudi)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-X750 (Spitz)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-X300B (Collie)
    - GL-A1300 (Slate Plus)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-AP1300 (Cirrus)
    - GL-S1300 (Convexa-S)

## 빠른 설정 {#quick-setup}

웹 관리 패널 왼쪽에서 **FLOW CONTROL** -> **Content Filter**로 이동하세요.

오른쪽 위의 스위치를 켜고 차단할 콘텐츠(예: 앱, 도메인 또는 IP 주소)를 설정한 다음 **Apply**를 클릭하세요.

![콘텐츠 필터](https://static.gl-inet.com/docs/router/en/4/interface_guide/content_filter/content-filter.png){class="glboxshadow"}

이 페이지는 두 부분으로 구성됩니다.

- **Blocked Apps List**: 이 섹션에는 Gambling, Adult, Malware의 세 가지 카테고리가 미리 선택되어 있습니다. 활성화하면 이 세 카테고리와 관련된 웹사이트, 서비스 또는 앱이 차단됩니다.

    **Edit App**을 클릭하여 필요에 따라 더 많은 카테고리(예: Game, Social Media)를 추가할 수도 있습니다.

    ![앱 편집 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/content_filter/edit_app1.jpg){class="glboxshadow"}

    팝업 창에서 차단할 카테고리를 선택하세요. 기본 세 카테고리는 비어 있으며, 그 외의 모든 카테고리에는 앱 목록이 포함되어 있습니다.

    ![앱 편집 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/content_filter/edit_app2.png){class="glboxshadow" width="667"}

    카테고리를 클릭하여 차단할 앱을 확인하고 선택하거나, 오른쪽 위의 **Select All**을 클릭하여 해당 카테고리의 모든 앱을 한 번에 차단한 다음 **Confirm**을 클릭하세요.

    ![앱 편집 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/content_filter/edit_app3.png){class="glboxshadow" width="667"}

    그러면 선택한 앱이 Blocked App List에 표시됩니다.

    ![차단된 앱 목록](https://static.gl-inet.com/docs/router/en/4/interface_guide/content_filter/blocked_app_list.jpg){class="glboxshadow"}

- **Blocked Domain / IP List**: 이 섹션에서는 특정 도메인(예: google.com), CIDR 범위(예: 192.168.8.0/24) 또는 IP 주소(예: 192.168.10.10)를 직접 입력하여 해당 주소에 대한 액세스를 차단할 수 있습니다. 이 목록은 최대 10000개의 항목을 지원합니다.

    차단할 도메인 또는 IP 주소를 입력한 다음 **Apply**를 클릭하세요.

    ![도메인 및 IP 목록](https://static.gl-inet.com/docs/router/en/4/interface_guide/content_filter/blocked_domain_ip.jpg){class="glboxshadow"}

## 콘텐츠 필터 테스트 {#content-filter-test}

예를 들어 Nintendo가 포함된 **Game** 카테고리를 선택했습니다.

![필터 테스트 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/content_filter/nintendo_test1.png){class="glboxshadow"}

라우터에 연결된 노트북에서 `nintendo.com` 사이트에 더 이상 액세스할 수 없습니다. Content Filter를 활성화하기 전에는 해당 사이트에 액세스할 수 있었습니다.

![필터 테스트 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/content_filter/nintendo_test2.png){class="glboxshadow"}

라우터의 웹 관리 패널에서 차단된 액세스 요청 수를 확인할 수 있습니다.

![필터 테스트 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/content_filter/nintendo_test3.png){class="glboxshadow"}

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
