# 이더넷-USB-A 어댑터로 듀얼 유선 이더넷 WAN 구성 {#configure-dual-wired-ethernet-wan-via-an-ethernet-to-usb-a-adapter}

이더넷-USB-A 어댑터를 사용하면 WAN 포트가 하나인 라우터에서도 듀얼 유선 이더넷 WAN 연결을 구성할 수 있습니다.

GL.iNet 라우터는 일반적인 이더넷-USB-A 어댑터를 지원합니다. 라우터의 USB 포트에 어댑터를 연결하면 ISP 라우터의 유선 이더넷 연결을 USB 연결로 변환하여, WAN 포트 외에 유선 이더넷 연결을 하나 더 사용할 수 있습니다.

## 네트워크 구성도 {#topology}

![네트워크 구성도](https://static.gl-inet.com/docs/router/en/4/tutorials/multiwan_wire/adaptor.png){class="glboxshadow"}

## 설정 단계 {#setup-steps}

1. 이더넷-USB-A 어댑터를 GL.iNet 라우터의 USB 포트에 연결하고, 반대쪽 끝을 ISP 라우터에 연결하세요.

2. USB 드라이버를 설치하세요.

    라우터의 웹 관리 패널에 로그인하고 **Application** -> **Plug-ins**로 이동하여 어댑터에 맞는 USB 네트워크 드라이버를 설치하세요.

    예를 들어 Realtek 어댑터를 사용하는 경우 **kmod-usb-net-rtl8152** 드라이버를 설치하세요.

    ![플러그인](https://static.gl-inet.com/docs/router/en/4/tutorials/multiwan_wire/plugins_usb.png){class="glboxshadow"}

    설치가 완료될 때까지 기다리세요.

    ![설치 완료](https://static.gl-inet.com/docs/router/en/4/tutorials/multiwan_wire/suceeded.png){class="glboxshadow"}

3. USB 테더링으로 연결하세요.

    드라이버 설치가 완료되면 **INTERNET** -> **Tethering** 섹션으로 이동하세요.

    USB 연결이 감지되면 ISP 라우터에 연결할 수 있습니다.

    ![USB 연결 감지](https://static.gl-inet.com/docs/router/en/4/tutorials/multiwan_wire/detected.png){class="glboxshadow"}

    **Connect**를 클릭하고 1분 정도 기다리세요. 녹색 점이 켜지고 페이지에 IP 주소 등의 정보가 표시되면 USB 테더링 연결이 성공한 것입니다.

    ![USB 테더링 연결](https://static.gl-inet.com/docs/router/en/4/tutorials/multiwan_wire/tether.png){class="glboxshadow"}

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의해 주세요](https://www.gl-inet.com/contacts/){target="_blank"}.
