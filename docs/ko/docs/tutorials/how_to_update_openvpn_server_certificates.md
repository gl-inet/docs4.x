# OpenVPN 서버 인증서 업데이트 방법 {#how-to-update-openvpn-server-certificates}

이 튜토리얼에서는 GL.iNet 라우터에서 OpenVPN 서버 인증서를 업데이트하는 방법을 설명합니다.

**참고**: 이 과정에서는 루트 CA 인증서를 업데이트해야 하며, 이로 인해 기존의 모든 클라이언트 인증서(구성 파일에 포함됨)가 무효화됩니다. OpenVPN 클라이언트가 서버에 다시 연결하려면 모든 구성 파일을 반드시 다시 내보내야 합니다.

1. 라우터의 웹 관리 패널에 로그인하고 **VPN** -> **OpenVPN Server**로 이동하세요.

    OpenVPN 서버가 실행 중이면 서비스를 중지하세요.

2. Configuration 탭에서 **Advanced Configuration**을 클릭하여 설정을 펼치세요.

    ![OpenVPN 서버 고급 구성 펼치기](https://static.gl-inet.com/docs/router/en/4/tutorials/update_ovpn_certificate/advanced.png){class="glboxshadow"}

3. **Server Root Certificate**를 찾아 텍스트 상자의 내용을 모두 삭제하세요.

    ![서버 루트 인증서 내용 삭제](https://static.gl-inet.com/docs/router/en/4/tutorials/update_ovpn_certificate/certificate1.png){class="glboxshadow"}

    아래와 같이 해당 루트 인증서와 쌍을 이루는 Server Certificate와 Server Key도 자동으로 삭제됩니다.

    ![서버 인증서와 서버 키가 함께 삭제된 상태](https://static.gl-inet.com/docs/router/en/4/tutorials/update_ovpn_certificate/certificate2.png){class="glboxshadow"}

4. 세 상자를 모두 비워 둔 상태에서 하단의 **Apply**를 클릭하세요. 새 인증서가 자동으로 생성되어 상자에 채워집니다.

    ![인증서 필드를 비운 뒤 Apply 클릭](https://static.gl-inet.com/docs/router/en/4/tutorials/update_ovpn_certificate/apply.png){class="glboxshadow"}

5. 이제 OpenVPN 서버 인증서가 업데이트되었습니다. 하단의 **Export Client Configuration**을 클릭하여 장치 연결에 사용할 새 구성 파일을 내보내세요.

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
