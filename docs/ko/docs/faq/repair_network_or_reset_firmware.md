# 네트워크를 복구하거나 공장 초기화하는 방법 {#how-to-repair-network-or-factory-reset}

모든 GL.iNet 라우터에는 물리적 초기화 수단(Reset 버튼 또는 핀홀)이 있습니다. 버튼을 누르거나 핀홀을 누르면 동일하게 네트워크 연결을 복구하거나 라우터를 공장 출하 상태로 초기화할 수 있습니다.

핀홀이 있는 모델에서는 핀, 곧게 편 클립 또는 이와 유사한 도구를 사용하세요.

초기화하기 전에 라우터가 완전히 부팅되었는지 확인하세요. 전원을 켠 직후에는 Reset 버튼을 **누르지 마세요**. U-Boot 복구 모드가 실행될 수 있습니다.

## 네트워크 복구 {#network-repair}

이 작업은 인터넷(WAN) 인터페이스를 다시 시작하고 기본 설정으로 되돌립니다. 예를 들어 WAN 연결이 이더넷인 경우 연결 프로토콜이 DHCP로 초기화되며, 설정된 고정 IP, PPPoE 자격 증명, 사용자 지정 DNS 및 MTU 값이 모두 삭제됩니다. Wi-Fi 설정, LAN IP 주소 및 VPN 설정은 유지됩니다.

Reset 버튼을 **4초** 동안 누른 다음 놓으세요.

**참고**:

1. **WAN 관련**: 현재 인터넷 연결은 끊깁니다. 라우터가 VPN 클라이언트인지 VPN 서버인지에 관계없이 WAN 연결을 사용하는 모든 VPN 터널이 끊어지며, WAN이 복구된 후 원격 클라이언트가 다시 연결해야 할 수 있습니다. WAN 인터페이스에 새 IP 주소가 할당되면 고정 IP로 설정된 원격 VPN 클라이언트를 업데이트해야 합니다. DDNS를 사용하는 클라이언트는 다시 연결하는 데 몇 분이 걸릴 수 있습니다.

2. **LAN 및 VLAN 관련**: 웹 관리 패널에서 생성한 사용자 지정 VLAN 서브넷은 해당 브리지, DHCP 설정, 고정 DHCP 바인딩 및 관련 방화벽 규칙과 함께 삭제됩니다. 모든 물리적 LAN 포트는 Main LAN(VLAN 1, 태그 없음)으로 돌아가며, 사용자 지정 VLAN 할당은 삭제됩니다. Main LAN IP 주소는 유지되지만 DHCP는 기본 주소 풀 설정과 임대 시간으로 다시 활성화됩니다.

3. Wi-Fi 설정은 유지되지만, Wi-Fi가 비활성화되어 있었다면 다시 활성화됩니다.

4. 이 방법으로 기기를 AP/Extender/WDS/Bridge 모드에서 Router 모드로 빠르게 전환할 수도 있습니다.

## 공장 초기화 {#factory-reset}

공장 초기화는 모든 사용자 설정, 자격 증명(관리자 비밀번호 포함) 및 로그를 삭제하고 기기를 처음 구입했을 때의 상태로 되돌립니다.

**터치스크린이 없는 모델**에서는 Reset 버튼 또는 웹 관리 패널의 두 가지 방법으로 펌웨어를 초기화할 수 있습니다.

동영상을 보거나 아래 단계를 따르세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/jguDqBWP-Fw" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

- **방법 1: 물리적 초기화 수단(버튼 또는 핀홀) 사용하기**

    Reset 버튼을 누르거나 핀을 핀홀에 넣어 **10초** 동안 누른 다음 놓으면 라우터가 공장 초기화됩니다. 모든 사용자 데이터가 삭제됩니다.

    **참고:** 공장 초기화가 작동하지 않으면 [U-Boot 튜토리얼](debrick.md)에 따라 라우터를 복구해야 할 수 있습니다.

- **방법 2: 웹 관리 패널에서 펌웨어 초기화하기**

    라우터의 웹 관리 패널에 로그인하고 **SYSTEM** -> **Reset Firmware**로 이동하세요. 버튼을 클릭하여 펌웨어를 초기화하세요.

    **참고:** 현재 설정과 데이터가 모두 삭제됩니다. 이 과정은 약 2분이 소요됩니다. 진행 중에는 라우터의 전원을 끄지 마세요.

    ![웹 관리 패널의 펌웨어 초기화 페이지](https://static.gl-inet.com/docs/router/en/4/faq/repair_network_or_reset_firmware/reset_firmware_4.8.png){class="glboxshadow"}

**터치스크린이 있는 모델**에서는 터치스크린, Reset 버튼 또는 웹 관리 패널의 세 가지 방법으로 펌웨어를 초기화할 수 있습니다.

다음 동영상은 Mudi 7 (GL-E5800)을 예로 들어 이 방법들을 보여 줍니다. 동일한 단계가 모든 터치스크린 모델에 적용됩니다.

<iframe width="560" height="315" src="https://www.youtube.com/embed/3Kx_StIFLqo" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
<small></small>

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
