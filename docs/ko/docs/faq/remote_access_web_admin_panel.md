# GL.iNet 라우터의 웹 관리 패널에 원격으로 액세스하는 방법 {#how-to-remotely-access-the-web-admin-panel-of-a-glinet-router}

다음 방법을 사용하려면 라우터가 실제로 옆에 있을 때 미리 설정해야 합니다.

## 방법 1. GoodCloud {#method-1-goodcloud}

[GL.iNet GoodCloud](https://www.goodcloud.xyz){target="_blank"}는 연결된 장치의 원격 배포 및 관리를 간소화하도록 설계된 플랫폼입니다. GL.iNet 라우터에 원격으로 액세스하고 관리하는 간편한 방법을 제공합니다. GL.iNet 라우터를 GoodCloud에 연결해 등록하면 언제 어디서나 라우터의 웹 관리 패널에 원격으로 액세스할 수 있습니다.

자세한 내용은 [이 가이드](../interface_guide/cloud.md){target="_blank"}를 참조하세요.

## 방법 2. VPN {#method-2-vpn}

라우터에 **공인 IP**가 있으면 VPN 터널을 통해 웹 관리 패널에 원격으로 액세스할 수 있습니다. 이 방법에는 고급 설정이 필요하며, 설정에 추가 시간이 소요됩니다.

1. 라우터에 공인 IP가 있는지 확인하세요. [공인 IP 주소가 있는지 확인하는 방법](../tutorials/how_to_check_if_isp_assigns_you_a_public_ip_address.md){target="_blank"}

2. 라우터를 WireGuard 서버로 설정하세요. 자세한 내용은 [여기](../interface_guide/wireguard_server.md){target="_blank"}를 참조하세요.

3. 나중에 사용할 수 있도록 WireGuard 서버에서 구성 파일을 내보내세요.

4. 라우터의 웹 관리 패널에서 **VPN** -> **WireGuard Server**로 이동한 다음 오른쪽 상단의 **Options**를 클릭하세요. **Allow Remote Access to the LAN Subnet**을 활성화한 다음 **Apply**를 클릭하세요.

5. 구성 파일을 수동으로 가져와 라우터에 원격으로 액세스할 장치를 WireGuard 클라이언트로 설정하세요.

    - WireGuard 클라이언트가 스마트폰이나 노트북과 같은 단말 장치라면 [WireGuard 앱을 설치](https://www.wireguard.com/install){target="_blank"}한 다음 파일을 가져와 연결을 시작하세요.

    - WireGuard 클라이언트가 GL.iNet 여행용 라우터와 같은 다른 GL.iNet 라우터라면 [이 가이드](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers){target="_blank"}를 참조하여 구성 파일을 가져오고 연결을 시작하세요.

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
