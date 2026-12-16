# 기본 라우터에서 포트 포워딩을 설정하는 방법 {#how-to-set-up-port-forwarding-on-your-primary-router}

GL.iNet 라우터에서 서버(예: [OpenVPN 서버](https://docs.gl-inet.com/router/en/4/tutorials/how_to_set_up_openvpn_server/) 또는 [WireGuard 서버](https://docs.gl-inet.com/router/en/4/tutorials/build_your_own_wireguard_home_server_with_two_glinet_routers/))를 설정하고 해당 라우터가 기본 라우터에 연결되어 있다면, 기본 라우터에서 포트 포워딩을 설정해야 합니다. 이렇게 해야 서버에 정상적으로 액세스할 수 있습니다.

기본 라우터와 GL.iNet 라우터 사이에 다른 라우터가 있다면, 이 중간 라우터 모두에서 포트 포워딩을 설정해야 합니다.

## 준비 {#preparation}

포트 포워딩을 구성하기 전에 기본 라우터에서 GL.iNet 라우터에 대한 **고정 IP 주소를 예약**하는 것을 권장합니다. 이렇게 하면 GL.iNet 라우터에 항상 고정된 IP 주소가 할당됩니다.

그렇지 않으면 기본 라우터나 GL.iNet 라우터가 다시 시작될 때 기본 라우터가 GL.iNet 라우터에 새 IP 주소를 할당하여 포트 포워딩 규칙이 작동하지 않을 수 있습니다.

다음으로 기본 라우터에서 GL.iNet 라우터에 대한 포트 포워딩을 설정하세요.

포트 포워딩 구성 단계는 라우터 브랜드와 모델에 따라 다릅니다. 아래에서 해당하는 섹션을 참조하세요.

## GL.iNet 라우터를 기본 라우터로 사용하는 경우 {#using-a-glinet-router-as-your-primary-router}

[이 링크](https://docs.gl-inet.com/router/en/4/interface_guide/port_forwarding/){target="_blank"}를 참조하세요.

## 다른 브랜드의 라우터를 기본 라우터로 사용하는 경우 {#using-another-router-brand-as-your-primary-router}

!!! note "포트 포워딩을 설정할 때 다음 정보를 반드시 입력하세요"

    포트 포워딩을 구성할 때 다음 정보를 입력하세요. 용어는 라우터 브랜드와 모델에 따라 다를 수 있습니다.

    * **External port/Internal port:** 사용하는 포트를 입력하세요. 예를 들어 기본 포트는 OpenVPN 서버의 경우 **1194**, WireGuard 서버의 경우 **51820**입니다.
    * **Protocol:** **All** 또는 **UDP/TCP**를 선택하세요.
    * **Internal IP**(또는 **Host IP**로 표시됨): 보조 라우터의 WAN IP 주소를 입력하거나, 드롭다운에서 보조 라우터를 선택할 수 있으면 선택하세요.

다음은 일반적인 기본 라우터 브랜드와 모델에서 포트 포워딩을 설정하는 단계별 안내입니다.

기본 라우터의 브랜드나 모델이 아래 목록에 없다면 라우터 설명서를 참조하거나 해당 지원팀에 문의하여 추가 지원을 받으세요.

### AT&T {#att}

* [NVG589](https://www.att.com/support/article/u-verse-high-speed-internet/KM1010280/){target="_blank"}
* [Pace 5031](https://www.att.com/support/article/u-verse-high-speed-internet/KM1010292/){target="_blank"}
* [Pace 5268](https://www.att.com/support/article/u-verse-high-speed-internet/KM1123072/){target="_blank"}

### Comcast (Xfinity) {#comcast-xfinity}

* [Xfinity Gateway](https://www.xfinity.com/support/articles/xfi-port-forwarding){target="_blank"}

### TP-Link {#tp-link}

* [Deco 시리즈](https://www.tp-link.com/us/support/faq/1797/){target="_blank"}
* [무선 라우터 시리즈](https://www.tp-link.com/us/support/faq/1379/){target="_blank"}

### Eero {#eero}

[이 링크](https://support.eero.com/hc/en-us/articles/207908443-How-do-I-configure-port-forwarding){target="_blank"}를 참조하세요.

### Linksys {#linksys}

[이 링크](https://support.linksys.com/kb/article/318-en/){target="_blank"}를 참조하세요.

### Netgear {#netgear}

[이 링크](https://kb.netgear.com/24290/How-do-I-add-a-custom-port-forwarding-service-on-my-NETGEAR-router){target="_blank"}를 참조하세요.

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
