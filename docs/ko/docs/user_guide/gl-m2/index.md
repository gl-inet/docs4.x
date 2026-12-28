# GL-M2 사용자 가이드 {#gl-m2-user-guide}

## 하드웨어 정보 {#hardware-info}

GL-M2는 라우터와 모뎀을 직접 만들고자 하는 DIY 사용자를 위한 5G 개발 보드입니다. GL-M2의 5G 모듈과 5G 안테나를 통해 고품질 5G 셀룰러 네트워크를 제공합니다.

![GL-M2 인터페이스](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-m2/hardware_info/gl-m2_interface.jpg){class="glboxshadow"}

[GL-M2 사양](https://www.gl-inet.com/products/gl-m2/#specs){target="_blank"}

## 패키지 구성품 {#package-contents}

![GL-M2 패키지 구성품](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-m2/first_time_setup/m2_unboxing.jpg){class="glboxshadow"}

패키지에는 다음이 포함되어 있습니다.

- GL-M2 개발 보드 1개
- 5G 안테나 4개
- IPEX 커넥터 4개
- 나사 2개
- DC 전원 어댑터 1개
- 범용 플러그 어댑터 1개(US, EU, UK & AU)
- 5G 모듈 1개(선택 사항)
- Type-C 케이블 1개

## 초기 설정 {#first-time-setup}

다음 동영상을 시청하거나 아래 단계를 따르세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/CzhxiAvCIlQ" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

1. 모듈과 안테나를 설치하세요.

    RF 변환 연장 케이블 또는 SMA 안테나 연결 케이블을 사용하여 안테나를 모듈의 IPEX 인터페이스에 연결하세요.

    ![GL-M2 설치](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-m2/first_time_setup/m2_setup_1.jpg){class="glboxshadow"}

2. Nano SIM 카드를 삽입하세요.

    ![GL-M2 설치](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-m2/first_time_setup/m2_setup_2.jpg){class="glboxshadow"}

3. 전원을 켜세요.

    DC 전원 공급 장치에 연결하고 Type-C to USB 3.0 데이터 케이블을 사용하여 [라우터에 연결](#connect-m2-to-glinet-routers)하거나 다른 장치에 연결하세요.

    ![GL-M2 설치](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-m2/first_time_setup/m2_setup_3.jpg){class="glboxshadow"}

**참고:**

  - 사용 중에는 안정적인 전원을 공급하기 위해 DC 전원 공급 장치에 연결해야 합니다.

  - 전원 표시등이 빨간색으로 켜지면 전원이 정상적으로 공급되고 있음을 나타냅니다.

## GL.iNet 라우터에 M2 연결하기 {#connect-m2-to-glinet-routers}

GL-M2(5G 모듈 RM520N-GL이 설치된 경우)는 다음 모델과 호환됩니다.

- GL-MT6000 (Fortify)
- GL-MG1300 (Mango 2)
- GL-BE14000 (Flint 4)
- GL-BE10000 (Slate 7 Pro)
- GL-MT5000 (Brume 3)
- GL-MT3600BE (Beryl 7)
- GL-BE6500 (Flint 3e)
- GL-BE9300 (Flint 3)
- GL-BE3600 (Slate 7)
- GL-MT6000 (Flint 2)
- GL-AX1800 (Flint)
- GL-MT3000 (Beryl AX)
- GL-AXT1800 (Slate AX)
- GL-MT2500 (Brume 2)

**참고**: 위의 호환 라우터 목록은 **RM520N‑GL** 5G 모듈로 검증되었습니다. 다른 모듈과의 호환성은 보장되지 않습니다.

아래 단계에 따라 M2를 GL.iNet 라우터에 연결하세요.

1. USB 케이블을 사용하여 M2를 GL.iNet 라우터에 연결하세요.

2. 이더넷 케이블을 사용하여 장치(예: 컴퓨터 또는 노트북)를 GL.iNet 라우터에 연결하세요.

3. 장치에서 웹 브라우저를 열고 [http://192.168.8.1](http://192.168.8.1)에 접속하여 웹 관리 패널에 로그인하세요.

    ![GL.iNet 라우터에 GL-M2 연결하기](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-m2/first_time_setup/m2_with-mt3000_1.png){class="glboxshadow"}

4. **INTERNET** 페이지의 Cellular 섹션에서 **Auto Setup**을 클릭하여 인터넷에 연결하세요.

    ![GL.iNet 라우터에 GL-M2 연결하기](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-m2/first_time_setup/m2_with-mt3000_2.png){class="glboxshadow"}

5. 연결에 성공하면 아래와 같이 페이지에 연결 세부 정보가 표시됩니다.

    ![GL.iNet 라우터에 GL-M2 연결하기](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-m2/first_time_setup/m2_with-mt3000_3.png){class="glboxshadow"}
