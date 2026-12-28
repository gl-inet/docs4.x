# Velica 7 Mesh Hub (GL-VB7200BE) 사용자 가이드 {#velica-7-mesh-hub-gl-vb7200be-user-guide}

## 제품 개요 {#product-overview}

Velica 7 Mesh Hub (GL-VB7200BE)는 Velica 7 Mesh System의 메인 라우터 역할을 하는 듀얼 밴드 Wi-Fi 7 라우터입니다. 최대 7.2 Gbps의 통합 Wi-Fi 속도를 제공하며, 5개의 2.5GbE 이더넷 포트, USB 3.0 포트, 네트워크 상태 확인과 기본 Mesh 설정 관리에 사용할 수 있는 1.47인치 터치스크린을 갖추고 있습니다. 단독으로 사용하거나 Velica 7 Mesh Node와 페어링하여 Wi-Fi 범위를 확장할 수 있으며, 집 환경에 맞게 유선 또는 무선 백홀을 사용할 수 있습니다.

![gl-vb7200be 인터페이스](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/vb7200be_overview.png){class="glboxshadow"}

## 터치스크린 {#touchscreen}

가로로 스크롤하거나 스와이프하여 터치스크린 화면을 살펴보세요.

<div class="gl-touchscreen-gallery" role="region" aria-label="터치스크린 화면" tabindex="0" markdown="1">

<figure markdown="1">

![부팅 중](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/booting.png){width="200"}

<figcaption>시작 중</figcaption>
</figure>

<figure markdown="1">

![언어](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/language.png){width="200"}

<figcaption>사용할 언어를 선택하세요.</figcaption>
</figure>

<figure markdown="1">

![연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/connect.png){width="200"}

<figcaption>Wi-Fi 또는 이더넷 케이블로 장치를 허브에 연결하여 초기 설정을 완료하세요.</figcaption>
</figure>

<figure markdown="1">

![인터넷](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/internet.png){width="200"}

<figcaption>4가지 인터넷 연결의 상태</figcaption>
</figure>

<figure markdown="1">

![Mesh](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/mesh.png){width="200"}

<figcaption>이 허브에 연결된 노드 수입니다. <strong>Scan Nodes</strong>를 탭하면 주변 Mesh 노드 검색을 시작합니다.</figcaption>
</figure>

<figure markdown="1">

![속도 테스트](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/speedtest.png){width="200"}

<figcaption>속도 테스트를 실행하여 다운로드 및 업로드 속도, 핑, 버퍼블로트를 확인할 수 있습니다.</figcaption>
</figure>

<figure markdown="1">

![네트워크 품질](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/network_quality.png){width="200"}

<figcaption>Network Quality를 활성화하면 네트워크 지연 시간, DNS 및 패킷 손실을 실시간으로 모니터링할 수 있습니다.</figcaption>
</figure>

<figure markdown="1">

![추가 설정](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/more_settings.png){width="200"}

<figcaption>Wi-Fi, Client, VPN 및 Port 설정을 비롯한 추가 설정을 관리하세요.</figcaption>
</figure>

<figure markdown="1">

![화면 잠금](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/lock_screen.png){width="200"}

<figcaption>화면 상단에서 아래로 스와이프하여 화면 밝기를 조절하거나 화면을 잠그세요.</figcaption>
</figure>

<figure markdown="1">

![화면 깨우기](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/wakeup_screen.png){width="200"}

<figcaption>기본 깨우기 화면에는 요일, 날짜 및 시간이 표시됩니다. 웹 관리 패널에서 이 화면을 사용자 지정할 수 있습니다.</figcaption>
</figure>

<figure markdown="1">

![네트워크 복구](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/repair.png){width="200"}

<figcaption><strong>Reset</strong> 버튼을 4초 동안 길게 누른 다음 놓으면 네트워크를 복구합니다. 이 과정에서 허브의 전원을 끄지 마세요.</figcaption>
</figure>

<figure markdown="1">

![공장 초기화](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/reset.png){width="200"}

<figcaption><strong>Reset</strong> 버튼을 10초 동안 길게 누른 다음 놓으면 허브가 공장 설정으로 복원됩니다. 초기화 중에는 허브의 전원을 끄지 마세요.</figcaption>
</figure>

</div>

## Velica 7 Hub 설정 방법 {#how-to-set-up-velica-7-hub}

구매한 패키지에 맞는 설정 지침을 선택하세요.

- **Velica 7 Mesh Hub 단품:** [단일 허브 설정](#set-up-a-single-hub)을 따르세요.
- **Velica 7 Mesh System:** GL-VB7200BE 허브 1개와 GL-VB3600BE 노드 2개가 포함된 키트는 [Mesh System 설정](#set-up-the-mesh-system)을 따르세요.

### 단일 허브 설정 {#set-up-a-single-hub}

1. Velica 7 Mesh Hub를 인터넷 회선에 연결한 다음 전원을 켜세요.

    모뎀을 사용하는 경우 모뎀의 전원 어댑터를 분리하고 1~2분 동안 기다리세요. 전원을 다시 연결한 다음 시작될 때까지 약 2분 동안 기다리세요.

    이더넷 케이블로 모뎀의 LAN 포트와 허브의 기본 **WAN** 포트를 연결하세요. 벽면 이더넷 단자로 인터넷을 사용하는 경우 해당 단자를 허브의 기본 WAN 포트에 직접 연결하세요.

    그런 다음 동봉된 12V/3A 전원 어댑터로 허브의 전원을 켜세요.

    ![모뎀에 연결하고 전원 켜기](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/modem_connect.png){class="glboxshadow"}

2. 다음 방법 중 하나로 장치(예: 컴퓨터, 노트북 또는 스마트폰)를 허브에 연결하세요. 허브의 터치스크린에 표시되는 안내에 따라 장치를 연결할 수도 있습니다.

    - **이더넷:** 이더넷 케이블로 장치를 허브의 LAN 포트에 연결하세요.  
        ![클라이언트 이더넷 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/client_connect1.png){class="glboxshadow" width="460"}
    - **Wi-Fi QR 코드:** 허브 하단 라벨의 QR 코드를 스캔하고 메시지가 표시되면 **Join**을 탭하세요.  
        ![클라이언트 Wi-Fi QR 코드 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/client_connect2.png){class="glboxshadow" width="460"}
    - **Wi-Fi 수동 연결:** 장치의 Wi-Fi 목록에서 기본 Wi-Fi 네트워크를 찾으세요. 허브 하단 라벨에 인쇄된 Wi-Fi 비밀번호를 사용하여 연결하세요. 허브의 정확한 네트워크 이름은 라벨을 참조하세요.  
        ![클라이언트 Wi-Fi 수동 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/client_connect3.png){class="glboxshadow" width="460"}

3. 연결된 장치에서 웹 브라우저를 열고 주소 표시줄에 [http://192.168.8.1](http://192.168.8.1){target="_blank"}을 입력하여 웹 관리 패널에 접속하세요.

    오른쪽 상단에서 사용할 언어를 선택하고 관리자 비밀번호를 만드세요.

    ![관리자 비밀번호](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/web_login1.png){class="glboxshadow"}

    다음으로 Wi-Fi 네트워크를 설정한 다음 초기 구성을 완료하세요.

    ![Wi-Fi 설정](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/web_login2.png){class="glboxshadow"}

    또는 [GL.iNet 앱](https://www.gl-inet.com/app/){target="_blank"}을 설치하고 휴대폰을 허브의 Wi-Fi에 연결한 다음 계정에 로그인하세요. 새 장치를 추가하고 앱 내 설정 지침을 따르세요.

4. 인터넷 연결을 확인하세요.

    연결된 장치에서 웹사이트를 열어 인터넷에 접속할 수 있는지 확인하세요. 허브의 터치스크린이나 웹 관리 패널에서도 연결 상태를 확인할 수 있습니다.

    연결되지 않으면 모뎀과 이더넷 케이블을 확인한 다음 웹 관리 패널의 INTERNET 페이지에서 연결 설정을 검토하세요. 자세한 내용은 [이더넷 연결 설정](../../interface_guide/internet_ethernet.md)을 참조하세요.

5. (선택 사항) 리피터, 테더링 및 셀룰러와 같은 다른 인터넷 연결을 사용하려면 아래에서 해당 지침을 참조하세요.

    - [리피터 연결 설정](../../interface_guide/internet_repeater.md)

    - [테더링 연결 설정](../../interface_guide/internet_tethering.md)

    - [셀룰러 연결 설정](../../interface_guide/internet_cellular_v4.10.md#non-cellular-routers)

### Mesh System 설정 {#set-up-the-mesh-system}

Velica 7 Mesh System에는 **GL-VB7200BE 허브 1개와 GL-VB3600BE 노드 2개**가 포함되어 있습니다. 세 장치는 공장에서 페어링되어 있으므로 동봉된 노드는 허브에 자동으로 연결될 수 있습니다.

1. 먼저 위의 [단일 허브 설정](#set-up-a-single-hub)에 따라 허브의 초기 설정을 완료하세요. 노드의 전원을 켜기 전에 허브가 온라인 상태인지 확인하세요.

2. 설치 환경에 맞는 백홀 유형을 선택하세요.

    - **무선 백홀**(권장): 이더넷 케이블이 필요하지 않습니다. Wi-Fi 범위를 추가로 확장해야 하는 곳 중 허브의 Wi-Fi 범위 안에 각 노드를 배치하세요.

    - **유선 백홀**(선택 사항): Cat6/Cat6A 이상의 케이블로 허브의 LAN 포트 중 하나를 노드의 이더넷 포트 중 하나에 연결하세요. 벽면 이더넷 단자를 사용하는 경우 해당 단자가 허브의 LAN으로 연결되어 있는지 확인하세요.

3. 각 노드에 동봉된 5V/3A USB-C 전원 어댑터를 사용하여 전원을 켜세요.

    노드는 Mesh 네트워크에 자동으로 연결되고 허브의 Wi-Fi 이름과 비밀번호를 동기화합니다. 허브의 터치스크린 또는 웹 관리 패널의 MESH 페이지에서 두 노드가 모두 온라인 상태인지 확인하세요.

4. Wi-Fi 또는 이더넷 케이블로 장치를 Mesh 시스템에 연결하세요. 이제 집 전체를 아우르는 Wi-Fi 7 Mesh 네트워크를 이용할 수 있습니다.

## 웹 관리 패널에 로그인 {#log-in-to-web-admin-panel}

Velica 7의 웹 관리 패널에 로그인하여 더 많은 설정을 관리하세요.

먼저 Wi-Fi 또는 이더넷 케이블로 장치(예: 컴퓨터, 노트북 또는 스마트폰)를 Velica 7 Mesh 네트워크에 연결하세요.

다음으로 웹 브라우저를 열고 주소 표시줄에 `192.168.8.1`을 입력하여 로그인 페이지에 접속하세요. 관리자 비밀번호를 입력하면 Velica 7의 웹 관리 패널에 로그인됩니다.

다음 섹션에서는 웹 관리 패널의 왼쪽 탐색 모음에 있는 각 메뉴를 설명합니다.

## 인터넷 {#internet}

웹 관리 패널 왼쪽에서 **INTERNET**으로 이동하세요.

이 페이지에는 라우터의 인터넷 연결 상태, Wi-Fi 상태 및 연결된 장치 수가 표시됩니다. 또한 라우터 모델에 따라 이더넷, 리피터, 테더링 및 셀룰러 등 최대 4가지 인터넷 접속 방식을 구성할 수 있습니다. Setup Wizard의 안내에 따라 인터넷 접속을 구성할 수 있습니다. 자세한 내용은 [인터넷](../../interface_guide/internet.md)을 참조하세요.

## DNS {#dns}

웹 관리 패널 왼쪽에서 **DNS**로 이동하세요.

DNS(Domain Name System)는 장치가 인터넷 리소스에 접속할 수 있도록 도메인 이름을 IP 주소로 변환합니다. 라우터는 연결된 장치의 DNS 쿼리를 업스트림 리졸버로 전달하고 결과를 반환하며, 이를 로컬에 캐시할 수 있습니다.

이 페이지에서는 업스트림 네트워크가 자동으로 할당한 DNS 서버를 사용하거나 사용자 지정 DNS 서버를 지정할 수 있습니다. DNS 옵션을 구성하고 정적 호스트 항목을 추가할 수도 있습니다. 자세한 내용은 [DNS](../../interface_guide/dns_v4.11.md)를 참조하세요.

## 무선 {#wireless}

웹 관리 패널 왼쪽에서 **WIRELESS**로 이동하세요.

이 페이지에서는 MLO Wi-Fi, 메인 네트워크, 게스트 네트워크 및 IoT 네트워크를 구성할 수 있습니다. MLO Wi-Fi 네트워크를 만들 때는 2.4 GHz와 5 GHz를 모두 선택하세요. 메인, 게스트 및 IoT 네트워크에서는 각 대역을 개별적으로 구성할 수 있습니다. 자세한 내용은 [무선](../../interface_guide/wireless.md)을 참조하세요.

## Mesh {#mesh}

웹 관리 패널 왼쪽에서 **MESH**로 이동하세요.

Mesh는 Wi-Fi EasyMesh™ 표준에 기반한 기능으로, 집 전체의 Wi-Fi 범위를 확장하고 끊김 없는 로밍을 지원합니다. Velica 7 Mesh System에 포함된 노드 2개는 허브와 공장에서 페어링되어 있으며 [Mesh System 설정](#set-up-the-mesh-system) 중에 자동으로 연결됩니다. 노드 관리에 대한 일반적인 정보는 [Mesh](../../interface_guide/mesh.md#manage-nodes)를 참조하세요.

## 클라이언트 {#clients}

웹 관리 패널 왼쪽에서 **CLIENTS**로 이동하세요.

이 페이지에는 연결된 장치에 대한 정보가 표시됩니다. 각 클라이언트의 이름, IP 및 MAC 주소, 다운로드 및 업로드 속도, 총 트래픽을 표시하며, 클라이언트를 차단하거나 다른 작업을 수행할 수 있습니다. 자세한 내용은 [클라이언트](../../interface_guide/clients.md)를 참조하세요.

## 클라우드 서비스 {#cloud-services}

웹 관리 패널 왼쪽에서 **CLOUD SERVICES**로 이동하세요.

=== "GL.iNet 계정"

    GL.iNet 계정으로 장치와 클라우드 서비스를 연결하고 관리할 수 있습니다. GoodCloud와 glinet 앱에 모두 원활하게 접속하여 안전하고 향상된 사용 환경을 이용할 수 있습니다. 이를 통해 언제 어디서나 네트워크를 더욱 편리하게 관리할 수 있습니다. 자세한 내용은 [GL.iNet 계정](../../interface_guide/glinet_account.md)을 참조하세요.

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"}는 GL.iNet 라우터에 원격으로 접속하고 관리하는 쉽고 간단한 방법을 제공합니다. 자세한 내용은 [GoodCloud](../../interface_guide/cloud.md)를 참조하세요.

=== "GoodPAS"

    GoodPAS는 원활한 원격 액세스와 장치 관리를 위해 설계된 고급 네트워킹 기능입니다. GL.iNet 라우터와의 통합을 위해 특별히 구축된 GoodPAS는 트래픽 난독화가 내장된 AmneziaWG 프로토콜을 사용하여 안전하고 안정적인 연결을 보장합니다. GoodPAS를 사용하면 홈 네트워크에 원격으로 접속할 수 있습니다. 홈 라우터가 GoodPAS 출구 노드 역할을 하는 경우 GoodPAS를 통해 전송되는 인터넷 트래픽은 해당 라우터의 WAN 공인 IP 주소를 사용합니다. 자세한 내용은 [GoodPAS](../../interface_guide/goodpas.md)를 참조하세요.

## VPN {#vpn}

웹 관리 패널 왼쪽에서 **VPN**으로 이동하세요.

VPN(가상 사설망)은 장치와 VPN 서버 사이에 안전하고 암호화된 트래픽 터널을 생성합니다. VPN 클라이언트에 추가적인 개인정보 보호와 보안을 제공하고 VPN 서버 측의 원격 네트워크에 액세스할 수 있도록 합니다.

아래 탭을 클릭하여 GL.iNet 라우터의 VPN 기능을 알아보세요.

=== "VPN Dashboard"

    VPN 대시보드에는 라우팅 규칙, 연결된 서버, 트래픽 통계, 클라이언트 가상 IP 및 연결 로그 등의 VPN 연결 정보가 표시됩니다. 또한 VPN 킬 스위치, IP 마스커레이딩 및 MTU 등의 고급 설정을 구성할 수 있습니다. 자세한 내용은 [VPN 대시보드](../../interface_guide/vpn_dashboard.md)를 참조하세요.

=== "VPN Client Profile"

    VPN Client Profile 페이지에서는 VPN 클라이언트 연결을 더 간편하게 관리할 수 있습니다. 일부 통합 VPN 서비스에 로그인하여 연결용 프로필을 쉽게 다운로드하거나 다른 VPN 제공업체 웹사이트에서 내보낸 구성 파일을 수동으로 업로드할 수 있습니다. 자세한 내용은 [VPN 클라이언트 프로필](../../interface_guide/vpn_client_profile.md)을 참조하세요.

    - 라우터를 OpenVPN 클라이언트로 설정하려면 [OpenVPN Client](../../interface_guide/openvpn_client.md)를 참조하세요.
    - 라우터를 WireGuard 클라이언트로 설정하려면 [WireGuard Client](../../interface_guide/wireguard_client.md)를 참조하세요.

=== "OpenVPN Server"

    OpenVPN은 가상 사설망 기술을 사용하여 안전한 사이트 간 연결 또는 지점 간 연결을 설정하는 오픈 소스 VPN 프로토콜입니다.

    Velica 7 Mesh Hub 및 기타 GL.iNet 라우터는 OpenVPN 프로토콜을 지원하며 OpenVPN 서버로 설정할 수 있습니다. 자세한 내용은 [OpenVPN 서버](../../interface_guide/openvpn_server.md)를 참조하세요.

=== "WireGuard Server"

    WireGuard®는 최신 암호화 기술을 사용하는 매우 단순하면서도 빠르고 현대적인 VPN입니다. IPSec보다 더 빠르고, 단순하고, 가볍고, 유용하면서 복잡한 설정 부담을 줄이는 것을 목표로 합니다.

    Velica 7 Mesh Hub 및 기타 GL.iNet 라우터는 WireGuard 프로토콜을 지원하며 WireGuard 서버로 설정할 수 있습니다. 자세한 내용은 [WireGuard 서버](../../interface_guide/wireguard_server.md)를 참조하세요.

## 네트워크 {#network}

웹 관리 패널 왼쪽에서 **NETWORK**로 이동하세요.

=== "Multi-WAN"

    Multi-WAN을 사용하면 이더넷, 리피터, USB 테더링 및 셀룰러와 같은 여러 인터넷 연결을 구성할 수 있습니다. Failover 모드에서는 활성 연결에 장애가 발생하면 라우터가 사용 가능한 다른 연결로 전환합니다. Load Balance 모드에서는 이러한 여러 네트워크 링크를 동시에 사용하여 대역폭을 늘리고 전체 처리량을 향상할 수 있습니다. 자세한 내용은 [Multi-WAN](../../interface_guide/multi-wan.md)을 참조하세요.

=== "LAN"

    LAN(Local Area Network)은 집이나 사무실과 같이 제한된 지리적 영역 내의 장치를 연결하는 네트워크입니다. 고속 데이터 전송과 리소스 공유를 지원하여 장치가 서로 효율적으로 통신할 수 있게 합니다.
    
    이 페이지에서는 메인 네트워크, 게스트 네트워크, IoT 네트워크 및 사용자 지정 VLAN 네트워크의 구성과 관리를 한곳에서 수행할 수 있습니다. 여러 서브넷을 만들고 관리하여 서로 다른 유형의 장치나 트래픽을 격리할 수 있습니다. 자세한 내용은 [LAN](../../interface_guide/lan_4.11.md)을 참조하세요.

=== "이더넷 포트"

    이 페이지에서는 각 인터페이스의 연결 상태를 확인하고, 이더넷 포트 역할(WAN 또는 LAN)을 관리하며, MAC 주소, 협상된 속도 및 현재 링크 상태와 같은 포트 세부 정보를 확인할 수 있습니다. 또한 물리적 인터페이스를 생성한 서브넷 중 원하는 서브넷에 할당할 수 있습니다. 자세한 내용은 [이더넷 포트](../../interface_guide/ethernet_port_v4.10.md)를 참조하세요.

=== "IPv6"

    IPv6(Internet Protocol version 6)는 IPv4를 대체하도록 설계된 최신 인터넷 프로토콜 버전입니다. 훨씬 넓은 주소 공간을 제공하여 사실상 무제한의 고유 IP 주소를 사용할 수 있으므로 인터넷에 연결되는 장치 수의 증가에 대응하는 데 필수적입니다. 자세한 내용은 [IPv6](../../interface_guide/ipv6.md)를 참조하세요.

---

=== "IGMP 스누핑"

    IGMP 스누핑은 이더넷 스위치에서 멀티캐스트 트래픽을 관리하고 제어하는 데 사용하는 네트워크 최적화 기술입니다. 자세한 내용은 [IGMP 스누핑](../../interface_guide/igmp_snooping.md)을 참조하세요.

=== "네트워크 모드"

    네트워크 모드는 다양한 네트워크 구축 요구 사항을 충족하기 위해 라우터가 수행할 수 있는 여러 작동 역할과 기능을 의미합니다. 라우터의 일반적인 네트워크 모드에는 라우터 모드, 확장기 모드 및 액세스 포인트 모드가 있습니다. 자세한 내용은 [네트워크 모드](../../interface_guide/network_mode.md)를 참조하세요.

=== "드롭인 게이트웨이"

    드롭인 게이트웨이는 기존 메인 라우터를 교체하거나 재구성하지 않고도 기능을 확장할 수 있는 유연한 기능입니다. GL.iNet 라우터를 드롭인 게이트웨이로 설정하면 기존 네트워크 인프라에 AdGuard Home, VPN, 암호화 DNS 등의 고급 기능을 추가할 수 있습니다.

    드롭인 게이트웨이를 설정하려면 아래 링크를 참조하세요.
    
    - [드롭인 게이트웨이](../../interface_guide/drop-in_gateway.md)
    - [드롭인 게이트웨이 설정 방법](../../tutorials/how_to_set_up_drop_in_gateway.md)

=== "네트워크 가속"

    네트워크 가속은 CPU 부하를 줄이고 패킷 전달 속도를 높일 수 있습니다. 자세한 내용은 [네트워크 가속](../../interface_guide/network_acceleration.md)을 참조하세요.

## 흐름 제어 {#flow-control}

웹 관리 패널 왼쪽에서 **FLOW CONTROL**로 이동하세요.

=== "네트워크 품질"

    네트워크 품질 대시보드는 인터넷 연결 품질을 실시간으로 모니터링합니다. 응답성, 지연 시간 및 DNS 성능을 평가하면서 연결 끊김과 패킷 손실을 감지합니다. 이러한 지표는 대역폭 테스트만으로는 드러나지 않을 수 있는 네트워크 불안정과 연결 문제를 파악하는 데 도움이 됩니다. 자세한 내용은 [네트워크 품질](../../interface_guide/network_quality.md)을 참조하세요.

=== "데이터 통계"

    데이터 통계는 애플리케이션별로 네트워크 사용량을 분류하고 시각화하는 지능형 트래픽 분석 대시보드를 제공합니다. 이를 통해 실시간 및 과거 트래픽을 모니터링하여 네트워크를 더 잘 파악하고 제어할 수 있습니다. 자세한 내용은 [데이터 통계](../../interface_guide/data_statistics.md)를 참조하세요.

=== "콘텐츠 필터"

    콘텐츠 필터는 DPI 기반 분류를 활용한 지능형 온라인 안전 기능을 제공하며, 유해하거나 악성인 웹사이트를 자동으로 차단하여 네트워크를 깨끗하고 안전하게 유지합니다. 자세한 내용은 [콘텐츠 필터](../../interface_guide/content_filter.md)를 참조하세요.

---

=== "QoS"

    QoS(Quality of Service)는 네트워크 혼잡 시 중요한 활동(예: 영상 통화, 게임)에 우선순위를 부여하여 대역폭 할당을 최적화하고 지연 시간을 줄이며 전반적인 네트워크 성능을 향상합니다. 이 기능은 로컬 클라이언트 트래픽과 VPN 클라이언트 터널 트래픽에 적용되지만, 라우터가 VPN 서버로 작동할 때 수신하는 트래픽에는 적용되지 않습니다. 자세한 내용은 [QoS](../../interface_guide/qos.md)를 참조하세요.

=== "SQM"

    SQM(Smart Queue Management)은 라우터의 네트워크 트래픽을 지능적으로 관리하여 지연 시간과 "버퍼블로트"를 최소화하고 게임과 음성 통화를 더 원활하게 합니다. 자세한 내용은 [SQM](../../interface_guide/sqm.md)을 참조하세요.

=== "자녀 보호"

    자녀 보호 기능은 유연한 일정과 콘텐츠 제한을 통해 자녀의 온라인 활동을 관리하도록 설계되었습니다. 부적절한 앱과 웹사이트를 한 번의 클릭으로 차단하거나 필요에 따라 도메인을 직접 입력할 수 있습니다. 자세한 내용은 [자녀 보호](../../interface_guide/parental_control_v4.9.md)를 참조하세요.

## 보안 {#security}

웹 관리 패널 왼쪽에서 **SECURITY**로 이동하세요.

=== "보안 검사"

    보안 검사는 라우터의 보안을 점검합니다. 라우터의 보안 설정을 평가하고 위험 알림 및 최적화 제안과 함께 보안 점수를 제공합니다. 검사 결과를 바탕으로 구성을 조정하여 라우터의 보안을 강화할 수 있습니다. 자세한 내용은 [보안 검사](../../interface_guide/security_scan.md)를 참조하세요.

=== "ACL"

    ACL(Access Control List, 액세스 제어 목록)을 사용하면 연결 프로토콜, 장치 주소 및 포트를 기준으로 네트워크 트래픽을 관리하는 규칙을 만들 수 있습니다. 네트워크 액세스의 허용 또는 차단 여부를 제어합니다. 여러 ACL 규칙이 충돌하면 시스템은 우선순위가 더 높은 규칙을 적용합니다. 자세한 내용은 [ACL](../../interface_guide/acl.md)을 참조하세요.

=== "포트 포워딩"

    포트 포워딩은 인터넷상의 원격 서버와 장치가 사설 네트워크의 장치에 접속할 수 있게 합니다. 자세한 내용은 [포트 포워딩](../../interface_guide/port_forwarding.md)을 참조하세요.

---

=== "UPnP"

    UPnP(Universal Plug and Play)는 호환되는 LAN 장치와 애플리케이션이 GL.iNet 라우터에 포트 매핑을 자동으로 요청할 수 있게 합니다. 이러한 매핑은 수신 WAN 트래픽을 지정된 LAN IP 주소와 포트로 전달하므로 포트 포워딩 규칙을 수동으로 구성하지 않고도 외부 클라이언트가 로컬 서비스에 연결할 수 있습니다. 자세한 내용은 [UPnP](../../interface_guide/upnp.md)를 참조하세요.

=== "관리자 액세스"

    관리자 액세스에서는 무단 액세스로부터 네트워크와 라우터를 보호하기 위한 다양한 보안 설정을 구성할 수 있습니다. 이 페이지에는 다음 옵션이 포함됩니다.

    * Local Access Control: 로컬 네트워크에 연결된 장치에서 라우터 인터페이스에 접속하는 것을 관리하고 제한합니다.
    * Remote Access Control: 인터넷을 통한 원격 위치에서 라우터 인터페이스로의 액세스를 구성하고 제한하여 외부 위협에 대한 보안을 강화합니다.
    * Open Ports on Router: 라우터에서 열려 있는 포트를 제어하여 잠재적 취약성과 무단 액세스를 제한합니다.

    자세한 내용은 [관리자 액세스](../../interface_guide/admin_access.md) 문서를 참조하세요.

=== "NAT 모드"

    NAT 모드 페이지에서는 Full Cone NAT와 SIP ALG(Application Layer Gateway) 기능을 활성화하거나 비활성화할 수 있습니다. 자세한 내용은 [NAT 모드](../../interface_guide/nat_settings.md)를 참조하세요.

## 애플리케이션 {#applications}

웹 관리 패널 왼쪽에서 **APPLICATIONS**로 이동하세요.

=== "플러그인"

    플러그인은 기존 컴퓨터 프로그램에 특정 기능을 추가하는 소프트웨어 구성 요소로, 프로그램의 기능을 사용자 지정하고 향상할 수 있게 합니다. 자세한 내용은 [플러그인](../../interface_guide/plugins.md)을 참조하세요.

=== "동적 DNS"

    동적 DNS(DDNS)는 도메인 이름을 라우터의 변경되는 공인 IP 주소에 매핑합니다. 원격 액세스를 사용하려면 공인 IP 주소가 있어야 하고 원격 액세스 프로토콜이 활성화되어 있어야 합니다. 자세한 내용은 [동적 DNS](../../interface_guide/ddns.md)를 참조하세요.

=== "네트워크 스토리지"

    네트워크 스토리지는 여러 사용자와 장치가 네트워크를 통해 파일에 접근하고 공유할 수 있는 중앙 집중식 데이터 저장 솔루션을 의미합니다. 자세한 내용은 [네트워크 스토리지](../../interface_guide/network_storage.md)를 참조하세요.

---

=== "AdGuard Home"

    AdGuard Home은 네트워크 전체의 광고 및 추적기를 차단하는 솔루션으로, DNS 서버 역할을 하여 홈 네트워크에 연결된 모든 장치에서 원치 않는 콘텐츠를 필터링합니다. 자세한 내용은 [AdGuard Home](../../interface_guide/adguardhome.md)을 참조하세요.

=== "Tailscale"

    Tailscale은 어디서나 장치와 애플리케이션에 접속할 수 있는 VPN 서비스입니다. 자세한 내용은 [Tailscale](../../interface_guide/tailscale.md)을 참조하세요.

=== "ZeroTier"

    ZeroTier는 인터넷을 통해 안전한 가상 네트워크를 만들고 장치를 동일한 로컬 네트워크에 있는 것처럼 연결할 수 있게 하는 소프트웨어 정의 네트워킹 솔루션입니다. 자세한 내용은 [ZeroTier](../../interface_guide/zerotier.md)를 참조하세요.

=== "Tor"

    Tor(The Onion Router)를 사용하면 라우터가 연결된 장치의 인터넷행 TCP 트래픽을 Tor 네트워크를 통해 자동으로 라우팅할 수 있습니다. 개별 장치에서 프록시를 구성할 필요가 없습니다. Tor를 통해 접속한 공개 웹사이트에는 사용자의 공인 IP 주소 대신 Tor 출구 노드의 IP 주소가 표시됩니다. 자세한 내용은 [Tor](../../interface_guide/tor.md)를 참조하세요.

## 시스템 {#system}

웹 관리 패널 왼쪽에서 **SYSTEM**으로 이동하세요.

=== "개요"

    개요 페이지에서는 라우터의 현재 상태와 성능 지표를 종합적으로 파악할 수 있습니다. 이 페이지에서 다음을 확인할 수 있습니다.

    * CPU Average Load: 라우터 CPU의 평균 부하를 모니터링하여 성능을 평가하고 잠재적인 병목 현상을 파악하는 데 도움이 됩니다.
    * Memory Usage: 라우터의 메모리가 얼마나 사용되고 있는지 확인하여 리소스 관리에 도움이 됩니다.
    * Flash Usage: 라우터의 플래시 저장 공간 사용량을 확인하여 펌웨어와 구성 데이터를 위한 공간이 충분한지 확인합니다.
    * Device Info: 가동 시간, 호스트 이름, 모델, 아키텍처, OpenWrt 버전, 커널 버전, 장치 ID, 장치 MAC 및 장치 S/N을 비롯한 라우터 시스템의 세부 정보에 접근합니다.
    * External Storage: USB 드라이브나 TF 카드 등 라우터에 연결된 외부 저장 장치의 상태를 확인합니다.
    
    이러한 기능은 필수적인 정보와 제어 수단을 제공하여 라우터의 작동을 효과적으로 관리하고 모니터링하는 데 도움이 됩니다. 자세한 내용은 [개요](../../interface_guide/system_overview.md)를 참조하세요.

=== "관리자 비밀번호"

    관리자 비밀번호 페이지에서는 라우터 관리 인터페이스의 비밀번호를 관리하여 권한이 있는 사용자만 설정을 변경할 수 있게 합니다. 자세한 내용은 [관리자 비밀번호](../../interface_guide/admin_password.md)를 참조하세요.

=== "업그레이드"

    업그레이드 페이지에서는 라우터의 펌웨어를 최신 버전으로 업데이트하여 향상된 성능과 보안, 새로운 기능을 이용할 수 있습니다.

    * Firmware Online Upgrade: 제조사 서버에서 최신 펌웨어 버전을 자동으로 확인합니다. 온라인에서 최신 버전을 사용할 수 있는 경우 설치할 수 있습니다.
    * Firmware Local Upgrade: 컴퓨터에서 펌웨어 파일을 수동으로 업로드하여 라우터를 업데이트하며, 업그레이드 버전과 시점을 직접 제어할 수 있습니다.
    * DPI Online Upgrade: DPI 엔진과 트래픽 특성 시그니처 데이터베이스의 업데이트를 확인하고 업데이트하여 데이터 통계, 콘텐츠 필터 및 기타 DPI 기반 기능에서 트래픽을 정확히 식별할 수 있게 합니다.
    
    자세한 내용은 [업그레이드](../../interface_guide/upgrade.md) 문서를 참조하세요.

---

=== "예약 작업"

    예약 작업 페이지에서는 미리 정의한 일정에 따라 다양한 라우터 기능을 자동화하여 편의성과 효율성을 높일 수 있습니다. 이 페이지의 주요 기능은 다음과 같습니다.

    * LCD Display Schedule: 라우터의 LCD 디스플레이를 자동으로 켜거나 끄는 일정을 설정하여 특정 시간대의 빛 공해를 줄입니다.
    * Schedule Reboot: 지정된 간격으로 라우터가 자동 재부팅되도록 구성하여 최적의 성능과 안정성을 유지하는 데 도움이 됩니다.
    * Wi-Fi Status Schedule: 5GHz / 2.4GHz / MLO Wi-Fi 대역을 제어하는 일정을 설정하여 네트워크 가용성을 관리하고 전력 소비를 줄입니다.
    
    이러한 일정 옵션을 통해 라우터의 작동을 더 세밀하게 제어하여 구체적인 요구 사항과 선호도에 맞출 수 있습니다. 자세한 내용은 [예약 작업](../../interface_guide/scheduled_tasks.md)을 참조하세요.
    
=== "디스플레이 관리"

    디스플레이 관리 페이지에서는 터치스크린 디스플레이와 관련 설정을 관리하는 다양한 기능을 제공합니다.

    - Function Management: 터치스크린에 표시할 기능을 관리하여 필요에 맞게 화면을 구성합니다.
    - Wallpaper: 배경 화면과 깨우기 화면 스타일을 사용자 지정합니다.
    - Brightness: 터치스크린 밝기를 조절합니다. 슬라이더를 사용하거나 특정 백분율을 입력하여 다양한 조명 환경에 맞춥니다.
    - Auto Lock: 아무 동작이 없을 때 화면이 자동으로 잠길 때까지의 대기 시간을 설정합니다. 범위는 1분에서 30분입니다.
    - Screen Always On: 이 옵션을 전환하여 터치스크린을 계속 켜 둘지, 일정 시간 동안 동작이 없으면 끌지 선택합니다.
    - Enable Screen Passcode: 보안을 한층 강화하기 위해 터치스크린에 암호를 설정합니다.

    자세한 내용은 [디스플레이 관리](../../interface_guide/display_management.md) 문서를 참조하세요.

=== "시간대"

    시간대 페이지에서는 라우터에 올바른 시간대를 설정하여 모든 예약 작업, 로그 및 시스템 이벤트에 현지 시간 기준의 정확한 타임스탬프가 기록되도록 할 수 있습니다. 이 설정은 정확한 기록을 유지하고 시간 기반 구성이 올바르게 실행되도록 하는 데 중요합니다.

    자세한 내용은 [시간대](../../interface_guide/time_zone.md) 문서를 참조하세요.

---

=== "펌웨어 초기화"

    펌웨어 초기화 페이지에서는 라우터의 현재 펌웨어 버전을 기본 설정으로 초기화하고 모든 사용자 지정 구성을 삭제할 수 있습니다. 이 과정은 라우터를 현재 설치된 펌웨어 버전의 기본 설정으로 복원합니다. 지속적인 문제를 해결하거나 현재 펌웨어의 기본 구성으로 새로 시작할 때 유용할 수 있습니다. 자세한 내용은 [펌웨어 초기화](../../interface_guide/reset_firmware.md)를 참조하세요.

=== "로그"

    로그 페이지에서는 라우터의 활동과 이벤트를 기록하는 다양한 로그에 접근하여 문제 해결과 성능 모니터링에 활용할 수 있습니다. 이 페이지에는 다음이 포함됩니다.

    * System Log: 시스템 수준의 이벤트와 활동에 대한 상세 로그입니다.
    * Kernel Log: 커널의 작동 및 이벤트와 관련된 로그입니다.
    * Crash Log: 시스템 충돌과 오류 기록으로, 심각한 문제를 진단하는 데 유용합니다.
    * Cloud Log: 라우터에 통합된 GoodCloud 서비스와 관련된 상호 작용 및 활동의 로그입니다.
    * Nginx Log: 라우터에서 Nginx 웹 서버를 사용하는 경우 웹 트래픽과 서버 작동을 상세히 기록하는 Nginx 로그입니다.
    
    또한 이 페이지에는 수집된 모든 로그를 기술 지원 분석용으로 내보낼 수 있는 Export Log 버튼이 있습니다. 이 기능은 복잡한 문제를 진단하고 전문적인 지원을 받는 데 매우 유용합니다.

    자세한 내용은 [로그](../../interface_guide/log.md) 문서를 참조하세요.

=== "고급 설정"

    고급 설정 페이지에서는 OpenWrt LuCI 인터페이스를 통해 고급 구성 옵션에 접근할 수 있습니다. 숙련된 사용자는 기본 인터페이스 옵션을 넘어 라우터의 설정과 기능을 세밀하게 조정할 수 있습니다. 여기에는 상세한 네트워크 구성, 방화벽 설정 및 기타 고급 시스템 사용자 지정이 포함됩니다. 자세한 내용은 [고급 설정](../../interface_guide/advanced_settings.md)을 참조하세요.
