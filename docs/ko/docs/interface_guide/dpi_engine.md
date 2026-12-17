# DPI 엔진 {#dpi-engine}

**참고**: 이 페이지는 펌웨어 v4.9부터 v4.10까지 적용됩니다. 펌웨어 v4.11부터는 DPI Engine 페이지가 제거되었으며, [Upgrade](upgrade.md) 페이지에서 DPI 데이터베이스 버전을 확인할 수 있습니다. Data Statistics, Content Filter, QoS와 같은 각 트래픽 제어 기능은 계속해서 별도의 페이지를 제공하며, 해당 페이지에서 기능을 활성화하고 관리할 수 있습니다.

---

DPI(Deep Packet Inspection)는 지능형 네트워크 관리의 핵심 기술입니다. 기존 라우터가 출발지와 목적지 주소만 식별하는 것과 달리, DPI는 패킷 페이로드를 심층적으로 분석하고 특징 매칭 라이브러리를 사용하여 애플리케이션과 웹사이트를 정확하게 식별하므로 트래픽을 세밀하게 분류하고 제어할 수 있습니다.

GL.iNet DPI Engine은 라우터에서 로컬로 실행되어 완전한 개인정보 보호와 함께 지능형 네트워크 관리를 제공합니다. 트래픽 통계, 콘텐츠 필터링, QoS에 모두 액세스하여 트래픽을 종합적으로 제어할 수 있습니다.

[Netify](https://www.netify.ai/){target="_blank"}와 통합된 GL.iNet DPI는 효율적인 배포를 위해 경량 임베디드 플러그인을 사용합니다. Netify에서 온라인으로 업데이트하는 시그니처 데이터베이스를 통해 신뢰성 있는 관리가 가능하므로 네트워크를 더욱 정확하고 효율적으로 제어할 수 있습니다.

**참고**:

1. 라우터가 Drop-in Gateway 모드인 경우 DPI 기능(Data Statistics, Content Filter, QoS 포함)과 SQM이 적용되지 않습니다.
2. DPI가 활성화되면 안정적인 성능을 보장하기 위해 Network Acceleration이 자동으로 비활성화됩니다.

3. Mango 2(GL-MG1300)와 같은 일부 모델은 펌웨어 v4.9 이상을 실행하더라도 메모리 부족으로 DPI Engine을 지원하지 않습니다. 자세한 내용은 [지원 모델](#supported-models)를 참조하세요.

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

웹 관리 패널 왼쪽에서 **FLOW CONTROL** -> **DPI Engine**으로 이동한 다음 **Enable DPI Engine**을 클릭하세요.

![DPI 엔진 초기 화면](https://static.gl-inet.com/docs/router/en/4/interface_guide/dpi_engine/dpi_engine_initial.png){class="glboxshadow"}

팝업 창에서 Terms of Service & Privacy Policy를 읽고 동의한 다음 **Apply**를 클릭하세요.

![활성화 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/dpi_engine/activate1.png){class="glboxshadow"}

라우터가 시스템 작업을 수행하는 동안 기다리세요. Network Acceleration이 비활성화되고 Data Statistics와 Content Filter가 활성화됩니다.

![활성화 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/dpi_engine/activate2.png){class="glboxshadow"}

활성화가 완료되면 **Done**을 클릭하세요.

![활성화 완료](https://static.gl-inet.com/docs/router/en/4/interface_guide/dpi_engine/activated_success.png){class="glboxshadow"}

**DPI Engine Version Center**로 이동하며, 여기에서 DPI Program 버전과 Database 버전을 확인할 수 있습니다.

![DPI 버전 센터](https://static.gl-inet.com/docs/router/en/4/interface_guide/dpi_engine/dpi_version_center.png){class="glboxshadow"}

**참고**: 이 페이지에는 핵심 시스템 상태 지표만 표시됩니다. 관련 기능을 활성화하면 트래픽 처리가 시작됩니다.

## 데이터베이스 업그레이드 {#database-upgrade}

새로운 데이터베이스 버전을 사용할 수 있는 경우 **Upgrade**를 클릭하여 데이터베이스를 업데이트하세요.

![데이터베이스 업그레이드](https://static.gl-inet.com/docs/router/en/4/interface_guide/dpi_engine/database_upgrade.png){class="glboxshadow"}

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
