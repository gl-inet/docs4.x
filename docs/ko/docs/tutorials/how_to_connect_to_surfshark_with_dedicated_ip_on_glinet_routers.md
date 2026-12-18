# GL.iNet 라우터에서 전용 IP로 Surfshark에 연결하는 방법 {#how-to-connect-to-surfshark-with-a-dedicated-ip-on-glinet-routers}

이 문서에서는 GL.iNet 라우터에서 전용 IP를 사용하는 Surfshark 연결을 설정하는 단계를 설명합니다.

여기서는 GL-AXT1800을 예로 사용합니다.

1. Surfshark 계정에 로그인한 다음 **Dedicated IP**를 선택하세요.

    ![전용 IP 선택](https://static.gl-inet.com/docs/router/en/4/tutorials/surfshark_dedicated_ip/manualdip.jpg){class="glboxshadow"}

2. Dedicated IP 섹션에서 **Settings**를 클릭하세요.

    ![전용 IP 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/surfshark_dedicated_ip/setting.jpg){class="glboxshadow"}

3. 프로토콜(WireGuard 또는 OpenVPN)을 선택하고 수동 연결용 구성 파일을 다운로드하세요.

    ![프로토콜 선택](https://static.gl-inet.com/docs/router/en/4/tutorials/surfshark_dedicated_ip/protocol.jpg){class="glboxshadow"}

    WireGuard 구성의 경우 다운로드 페이지에 아래와 같이 Server IP와 Server Public Key가 표시됩니다.

    ![WireGuard 구성 다운로드](https://static.gl-inet.com/docs/router/en/4/tutorials/surfshark_dedicated_ip/loadwg.jpg){class="glboxshadow"}

    OpenVPN 구성의 경우 다운로드 페이지에 아래와 같이 Server IP와 자격 증명(Username 및 Password)이 표시됩니다. 나중에 사용할 수 있도록 자격 증명을 복사하세요.

    ![OpenVPN 구성 다운로드](https://static.gl-inet.com/docs/router/en/4/tutorials/surfshark_dedicated_ip/loadovpn.jpg){class="glboxshadow"}

4. 아래 링크를 참조하여 구성 파일을 GL.iNet 라우터에 업로드하세요. 필요한 경우 자격 증명을 입력하세요.

    - [WireGuard 구성 업로드](../interface_guide/wireguard_client.md#set-up-wireguard-client-manually-for-other-providers)

    - [OpenVPN 구성 업로드](../interface_guide/openvpn_client.md#set-up-openvpn-client-manually-for-other-providers)

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
