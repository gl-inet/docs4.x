# 최초 설정 {#first-time-setup}

GL.iNet 라우터의 최초 설정 방법은 대부분 비슷합니다. 대부분의 모델에는 Wi-Fi 모듈이 있지만, 일부 모델에는 없습니다.

따라서 아래 안내는 Wi-Fi 모듈의 유무에 따라 두 가지 경우로 나뉩니다.

* [Wi-Fi가 있는 모델](#for-models-that-have-wi-fi)
* [Wi-Fi가 없는 모델](#for-models-that-dont-have-wi-fi)

## Wi-Fi가 있는 모델 {#for-models-that-have-wi-fi}

다음 단계에서는 GL-MT3000 (Beryl AX)을 예로 사용합니다.

패키지에 포함된 다음 항목을 준비하세요.

- GL-MT3000 (Beryl AX) 라우터
- 전원 어댑터
- 이더넷 케이블

동영상 가이드를 시청하거나 아래 단계를 따르세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/WW8wGk68lEU" title="YouTube 동영상 플레이어" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

1. **전원 켜기**

    전원 어댑터의 한쪽 끝을 라우터에 연결하고 다른 쪽 끝을 콘센트에 연결하세요. 라우터가 자동으로 켜집니다.

    일부 모델(예: Slate AX)에는 TF 카드 슬롯이 있습니다. TF 카드를 사용하려면 라우터의 전원을 켜기 전에 카드를 삽입하세요. TF 카드의 핫 스왑은 지원되지 않습니다.

2. **라우터에 연결하기**

    이더넷 케이블이나 Wi-Fi를 사용하여 장치(예: 스마트폰, 노트북 또는 컴퓨터)를 라우터에 연결하세요.

    * 이더넷으로 연결: 이더넷 케이블로 장치를 라우터의 LAN 포트에 연결하세요.

    * Wi-Fi로 연결: 라우터 하단 라벨에서 Wi-Fi SSID와 Wi-Fi 키를 확인하세요. 장치에서 라우터의 SSID를 검색한 다음 Wi-Fi 키를 입력하세요.

        !!! tip

            1. 하단 라벨의 QR 코드에는 기본 Wi-Fi 정보가 포함되어 있습니다. QR 코드 스캐너로 스캔하면 빠르게 연결할 수 있습니다.
            2. 일부 구형 모델의 경우 라벨에서 Wi-Fi 키를 찾을 수 없으면 "goodlife"를 사용해 보세요.

    Wi-Fi에 연결한 직후에는 인터넷에 접속하지 못할 수 있습니다. 인터넷에 접속하기 전에 다음 단계에 따라 네트워크를 먼저 설정하세요.

3. **웹 관리 패널에 로그인하기**

    웹 브라우저를 열고(호환성을 위해 Chrome, Edge, Safari를 권장합니다) [http://192.168.8.1](http://192.168.8.1)에 접속하세요. GL.iNet 로그인 페이지로 이동합니다. 웹 관리 패널에 접속할 수 없으면 [여기](https://docs.gl-inet.com/router/en/4/faq/cannot_access_web_admin_panel/)에서 문제 해결 방법을 확인하세요.

    관리자 비밀번호를 설정한 다음 **Next**를 클릭하세요.

    ![mt3000 관리자 비밀번호 설정](https://static.gl-inet.com/docs/router/en/4/faq/first_time_setup/mt3000_admin_password.png){class="glboxshadow"}

    Wi-Fi를 설정하세요. Wi-Fi 정보를 변경했다면 변경된 Wi-Fi에 다시 연결한 다음 **Next**를 클릭하세요.

    ![mt3000 Wi-Fi 설정](https://static.gl-inet.com/docs/router/en/4/faq/first_time_setup/mt3000_set_up_wifi.png){class="glboxshadow"}

    라우터의 초기화가 완료될 때까지 기다리세요.

    ![mt3000 초기화 중](https://static.gl-inet.com/docs/router/en/4/faq/first_time_setup/mt3000_initializing.png){class="glboxshadow"}

    이후 라우터의 웹 관리 패널에 접속할 수 있습니다.

    ![mt3000 웹 관리 패널](https://static.gl-inet.com/docs/router/en/4/faq/first_time_setup/mt3000_admin_panel.png){class="glboxshadow"}

4. **인터넷에 연결하기**

    * [이더넷 케이블로 인터넷에 연결](https://docs.gl-inet.com/router/en/4/interface_guide/internet_ethernet/)
    * [기존 Wi-Fi로 인터넷에 연결](https://docs.gl-inet.com/router/en/4/interface_guide/internet_repeater/)
    * [USB 테더링으로 인터넷에 연결](https://docs.gl-inet.com/router/en/4/interface_guide/internet_tethering/)
    * [USB 모뎀으로 인터넷에 연결](https://docs.gl-inet.com/router/en/4/interface_guide/internet_cellular/)

## Wi-Fi가 없는 모델 {#for-models-that-dont-have-wi-fi}

다음 단계에서는 GL-MT5000 (Brume 3)을 예로 사용합니다.

1. **전원 켜기**

    전원 어댑터의 한쪽 끝을 라우터에 연결하고 다른 쪽 끝을 콘센트에 연결하세요. 라우터가 자동으로 켜집니다.

2. **라우터에 연결하기**

    이더넷 케이블로 장치(예: 노트북 또는 컴퓨터)를 라우터의 LAN 포트에 연결하세요.

3. **웹 관리 패널에 로그인하기**

    웹 브라우저를 열고(호환성을 위해 Chrome, Edge, Safari를 권장합니다) [http://192.168.8.1](http://192.168.8.1)에 접속하세요. GL.iNet 로그인 페이지로 이동합니다. 웹 관리 패널에 접속할 수 없으면 [여기](https://docs.gl-inet.com/router/en/4/faq/cannot_access_web_admin_panel/)에서 문제 해결 방법을 확인하세요.

    관리자 비밀번호를 설정한 다음 **Next**를 클릭하세요.

    ![mt5000 관리자 비밀번호 설정](https://static.gl-inet.com/docs/router/en/4/faq/first_time_setup/mt5000_admin_password.png){class="glboxshadow"}

    라우터의 초기화가 완료될 때까지 기다리세요.

    ![mt5000 초기화 중](https://static.gl-inet.com/docs/router/en/4/faq/first_time_setup/mt5000_initializing.png){class="glboxshadow"}

    이후 라우터의 웹 관리 패널에 접속할 수 있습니다.

    ![mt5000 웹 관리 패널](https://static.gl-inet.com/docs/router/en/4/faq/first_time_setup/mt5000_admin_panel.png){class="glboxshadow"}

4. **인터넷에 연결하기**

    * [이더넷 케이블로 인터넷에 연결](https://docs.gl-inet.com/router/en/4/interface_guide/internet_ethernet/)
    * [USB 테더링으로 인터넷에 연결](https://docs.gl-inet.com/router/en/4/interface_guide/internet_tethering/)
    * [USB 모뎀으로 인터넷에 연결](https://docs.gl-inet.com/router/en/4/interface_guide/internet_cellular/)

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
