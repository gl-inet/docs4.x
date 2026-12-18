# OpenVPN DCO {#openvpn-dco}

OpenVPN DCO(Data Channel Offload)는 OpenVPN의 가속 기능입니다. 장치에서 이 기능을 사용하면 데이터 패킷의 암호화와 복호화가 사용자 공간의 OpenVPN 프로세스 대신 커널 내부에서 처리되므로, 해당 장치의 VPN 처리량이 크게 향상되고 CPU 사용량이 줄어듭니다.

이 문서에서는 OpenVPN DCO의 개념, GL.iNet 라우터에서의 작동 방식, 장치의 지원 여부를 확인하는 방법을 설명합니다.

## 1. OpenVPN DCO란 무엇인가요? {#1-what-is-openvpn-dco}

OpenVPN 연결은 두 부분으로 구성됩니다.

* **제어 채널** – TLS 핸드셰이크, 인증, 키 협상 및 세션 관리를 담당합니다.

* **데이터 채널** – 터널을 통과하는 모든 패킷의 암호화, 복호화 및 전달을 담당합니다.

기존에는 두 부분 모두 사용자 공간의 `openvpn` 프로세스에서 실행됩니다. 모든 패킷은 커널에서 OpenVPN 프로세스로 복사되어 암호화 또는 복호화된 다음, 다시 커널로 복사되어 전달됩니다. 이중 복사와 단일 스레드 처리 경로가 OpenVPN 처리량이 고성능 하드웨어에서도 보통 수백 Mbps로 제한되는 주된 이유입니다.

OpenVPN DCO(Data Channel Offload, `ovpn-dco`로도 표기)는 전용 커널 모듈을 사용하여 **데이터 채널**을 커널로 옮깁니다. 사용자 공간의 `openvpn` 프로세스는 **제어 채널**만 유지하며 제어 평면 애플리케이션 역할을 합니다.

* 패킷이 사용자 공간 프로세스를 왕복하지 않고 커널 공간에서 직접 암호화, 복호화 및 전달됩니다.

* 작업을 여러 CPU 코어에 분산할 수 있으므로 처리량이 더 이상 단일 프로세스에 의해 제한되지 않습니다.

* 인증서, 인증 및 완전 순방향 비밀성은 이전과 동일하게 작동합니다. 데이터 채널은 지원되는 AEAD 암호를 사용해야 합니다.

아래 표는 차이점을 요약한 것입니다.

|                      | DCO를 사용하지 않는 OpenVPN                | DCO를 사용하는 OpenVPN                     |
| -------------------- | ------------------------------------------ | ------------------------------------------- |
| 데이터 채널          | 사용자 공간(`openvpn` 프로세스)             | 커널 공간(DCO 커널 모듈)                     |
| 제어 채널            | 사용자 공간                                | 사용자 공간(변경 없음)                      |
| 패킷 복사            | 커널에서 사용자 공간으로 이동한 후 복귀     | 커널 내부에서 처리하여 최소화               |
| 멀티 코어 사용       | 단일 스레드, CPU 코어 하나로 제한           | 병렬 처리, 여러 CPU 코어에 분산             |
| 데이터 채널 암호     | AEAD 및 호환되는 비 AEAD 암호               | AES-GCM 또는 CHACHA20-POLY1305와 같은 AEAD만 지원 |
| 일반적인 처리량      | 수백 Mbps                                  | 하드웨어에 따라 최대 수 Gbps                |

OpenVPN DCO를 사용하려면 **OpenVPN 2.6.0 이상**과 이에 맞는 DCO 커널 모듈이 필요합니다. 구성에 압축과 같이 DCO와 함께 사용할 수 없는 옵션이 포함되어 있으면 OpenVPN은 DCO를 비활성화하고 기존의 사용자 공간 데이터 채널을 사용할 수 있습니다.

## 2. GL.iNet 라우터의 OpenVPN DCO {#2-openvpn-dco-on-glinet-routers}

### 2.1 이점 {#21-benefits}

GL.iNet 라우터에서 OpenVPN DCO는 추가로 설치하는 패키지가 아니라 펌웨어 수준의 기능입니다. 이 기능이 포함된 펌웨어를 라우터에서 실행하고 피어와 협상된 터널이 DCO와 호환되면, 라우터는 커널에서 데이터 채널을 처리합니다.

이점은 다음과 같습니다.

* **훨씬 높은 OpenVPN 처리량.** 모델에 따라 OpenVPN 속도가 수백 Mbps에서 최대 1.5 Gbps에 이를 수 있어 기가비트 광대역 환경에서도 OpenVPN을 실용적으로 사용할 수 있습니다.

* **낮은 CPU 부하와 짧은 지연 시간.** 암호화가 더 이상 CPU 전체를 점유하지 않으므로 라우터의 응답성이 유지되고 다른 기능(Wi-Fi, 광고 차단, 트래픽 통계)에 영향을 주지 않습니다.

* **장시간 세션의 안정성 향상.** 커널 공간 처리는 트래픽이 많을 때 사용자 공간 프로세스에서 발생하는 병목을 방지하므로 사이트 간 연결 및 상시 연결 터널에 유용합니다.

DCO는 GL.iNet 라우터가 **OpenVPN 클라이언트**(VPN 서비스 또는 원격 서버에 연결)로 작동할 때와 **OpenVPN 서버**(원격 클라이언트의 연결을 수락)로 작동할 때 모두 적용됩니다.

OpenVPN 속도는 피어 장치에도 영향을 받습니다. 반대쪽에서 DCO를 지원하지 않으면 사용자 공간에서 패킷을 처리하므로 해당 측에 의해 터널 속도가 제한됩니다.

### 2.2 지원 모델 {#22-supported-models}

OpenVPN DCO는 **펌웨어 v4.8 이상**으로 업그레이드할 수 있는 GL.iNet 라우터에서 사용할 수 있습니다. 이러한 모델에는 DCO에 필요한 최소 버전인 **OpenVPN 2.6.0 이상**이 이미 포함되어 있습니다.

??? "지원 모델"
    - GL-MT6000 (Fortify)
    - GL-MG1300 (Mango 2)
    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-E5800 (Mudi 7)
    - GL-MT3600BE (Beryl 7)
    - GL-MT5000 (Brume 3)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-MT6000 (Flint 2)
    - GL-AX1800 (Flint)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-SFT1200 (Opal)
    - ※ GL-X2000 (Spitz Plus)
    - ※ GL-MT2500/GL-MT2500A (Brume 2)
    - ※ GL-E750/E750V2 (Mudi)

    **참고**: ※ 표시가 있는 모델은 베타 펌웨어 v4.8.2 이상에서 OpenVPN DCO를 지원합니다.

??? "미지원 모델"

    - GL-B3000 (Marble)
    - GL-A1300 (Slate Plus)
    - GL-MT1300 (Beryl)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-X750 (Spitz)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-X300B (Collie)
    - GL-AP1300 (Cirrus)

### 2.3 활성화 방법 {#23-how-to-enable-it}

지원되는 GL.iNet 라우터에서는 OpenVPN DCO가 펌웨어에 내장되어 자동으로 사용됩니다.

실제로 GL.iNet 라우터가 아래 요구 사항을 모두 충족하면 OpenVPN 터널이 설정될 때마다 라우터 측에서 DCO를 자동으로 사용합니다. 피어도 DCO를 사용하는지는 피어 측에서 별도로 확인해야 합니다. [3.2 호환성 확인](#32-compatibility-check)을 참조하세요.

1. 지원 모델을 사용하세요. [2.2 지원 모델](#22-supported-models)을 참조하세요.
2. 펌웨어를 v4.8 이상으로 업그레이드하세요.
3. GL.iNet 라우터에서 [OpenVPN 클라이언트](../interface_guide/openvpn_client.md) 또는 [OpenVPN 서버](../interface_guide/openvpn_server.md)를 설정하세요.
4. 이에 맞는 TUN 클라이언트 프로필과 함께 **Tun** 모드를 사용하세요. 기본 **AES-256-GCM** 암호를 유지하거나 CHACHA20-POLY1305와 같이 지원되는 다른 AEAD 암호를 사용하고, 프로필에 `compress` 또는 `disable-dco`와 같은 DCO 비호환 옵션이 있는지 확인하세요.

## 3. 다른 장치의 OpenVPN DCO {#3-openvpn-dco-on-other-devices}

### 3.1 일반적인 시나리오 {#31-typical-scenario}

일반적인 시나리오는 GL.iNet 라우터를 **OpenVPN 서버**(집, 사무실 또는 공인 IP가 있는 여행용 라우터)로 사용한 다음, 내보낸 클라이언트 구성 파일을 OpenVPN DCO를 지원하는 다른 장치로 가져오는 것입니다. 예를 들면 다음과 같습니다.

* 사이트 간 연결 또는 원격 액세스 터널의 클라이언트로 사용하는 다른 GL.iNet 라우터

* DCO 커널 모듈과 함께 OpenVPN 2.6.0 이상을 실행하는 Linux PC, 미니 PC 또는 x86 서버

* DCO가 활성화된 OpenVPN 2.6.0+가 펌웨어에 포함된 기타 라우터, NAS 또는 어플라이언스

### 3.2 호환성 확인 {#32-compatibility-check}

피어 장치가 아래 조건을 모두 충족하는지 확인하세요.

??? "조건 1: OpenVPN 2.6.0 이상 및 이에 맞는 DCO 커널 지원"

    장치에서 다음 명령을 실행하세요.

    ```
    openvpn --version
    ```

    버전 번호가 **2.6.0 이상**이어야 하고, OpenVPN 빌드에 DCO 지원이 포함되어야 하며, 실행 중인 커널에 맞는 DCO 커널 모듈을 사용할 수 있어야 합니다. 버전 번호만으로는 충분하지 않습니다.

    OpenVPN 2.6의 버전 출력에 있는 `[DCO]` 표시는 OpenVPN 빌드에 DCO 지원이 포함되어 있음을 나타냅니다. 이 표시만으로는 커널 모듈을 사용할 수 있는지 또는 터널이 DCO를 사용하는지 확인할 수 없습니다.

    Linux에서는 터널을 시작하고 OpenVPN 시작 로그를 확인하세요. `DCO device tun0 opened`와 같은 메시지는 OpenVPN이 DCO 인터페이스를 열었음을 나타냅니다(인터페이스 이름은 다를 수 있음). 로그에 "Kernel support for ovpn-dco missing, disabling data channel offload"가 표시되면 필요한 커널 지원을 사용할 수 없어 DCO가 비활성화된 것입니다.

??? "조건 2: 암호가 AES-GCM 또는 CHACHA20-POLY1305"

    DCO는 AEAD 암호만 지원합니다. 서버에서 푸시한 옵션 또는 클라이언트 프로필의 `data-ciphers` / `cipher` 설정을 확인하세요.

    ```
    data-ciphers AES-256-GCM:AES-128-GCM:CHACHA20-POLY1305
    ```

    GL.iNet 라우터의 기본 **Encryption Algorithm**은 **AES-256-GCM**입니다. OpenVPN 2.6에서는 양쪽 엔드포인트의 `data-ciphers` 설정을 확인하고 터널이 지원되는 AEAD 암호를 협상하는지 확인하세요.

    터널이 AES-256-CBC와 같은 오래된 암호로 구성되어 있으면 DCO를 사용하지 않습니다.

??? "조건 3: 구성에 DCO와 호환되지 않는 옵션이 없음"

    서버에서 **Device Mode**를 **Tun**으로 설정하고 이에 맞는 TUN 클라이언트 프로필을 사용하세요. 그런 다음 각 엔드포인트의 로컬 구성과 서버에서 푸시하는 모든 옵션에 DCO를 비활성화하는 다음 설정이 있는지 확인하세요.

    * `disable-dco`

    * `compress`

    * DCO와 함께 사용할 수 없는 기타 옵션

    이러한 옵션이 있으면 OpenVPN이 DCO를 자동으로 비활성화합니다.

**빠른 확인 목록**

| 확인 항목                    | 통과 조건                                                         |
| ---------------------------- | ----------------------------------------------------------------- |
| `openvpn --version`           | 2.6.0 이상                                                        |
| DCO 지원                     | OpenVPN 빌드에 DCO 지원이 포함되고 이에 맞는 커널 모듈을 사용할 수 있으며, 시작 로그에서 DCO 사용이 확인됨 |
| 데이터 암호                  | AES-GCM 또는 CHACHA20-POLY1305                                     |
| 서버 푸시 옵션 / 클라이언트 프로필 | `disable-dco`, `compress` 및 기타 DCO 비호환 옵션이 없음        |

### 3.3 설정 단계 {#33-setup-steps}

어떤 장치를 클라이언트로 사용하든 단계는 동일합니다.

1. GL.iNet 라우터에서 **VPN** -> **OpenVPN Server**로 이동하세요. 초기 설정 시 **Generate Configuration**을 클릭하고 **Device Mode**가 **TUN**, **Encryption Algorithm**이 **AES-256-GCM**인지 확인한 다음 **Export Client Configuration**을 클릭하세요.
2. OpenVPN 서버를 시작하세요.
3. 이 `.ovpn` 파일을 다른 장치로 가져오세요. 자격 증명이 있으면 함께 가져오세요.
4. 터널을 시작하세요. 각 장치는 자체적으로 [3.2 호환성 확인](#32-compatibility-check)의 조건을 확인하고, 조건이 충족되면 데이터 채널 처리를 커널로 오프로드합니다.

유의할 사항:

* **각 엔드포인트는 자체 설정을 확인합니다.** OpenVPN 클라이언트와 서버에는 각각 로컬 DCO 지원과 호환되는 터널 설정이 필요합니다.
* **각 엔드포인트는 독립적으로 오프로드합니다.** 장치는 자체 설정과 협상된 터널 설정이 호환되면 DCO를 사용합니다. 피어가 DCO를 지원하지 않더라도 터널은 정상적으로 설정되지만, 피어가 사용자 공간에서 패킷을 처리하므로 전체 속도가 제한됩니다. 로컬 측에서는 오프로드가 유지됩니다.
* **공용 VPN 서비스는 DCO를 사용하지 않는 경우가 많습니다.** 많은 상용 제공업체가 서버에서 DCO를 활성화하지 않았습니다. 라우터는 여전히 자체적으로 오프로드할 수 있지만 터널 속도는 제공업체의 사용자 공간 서버에 의해 제한됩니다. 양쪽 모두에서 오프로드하려면 자체 호스팅 서버(예: GL.iNet 라우터)가 확실한 선택입니다.

---

관련 문서:

* [OpenVPN 클라이언트](../interface_guide/openvpn_client.md)
* [OpenVPN 서버](../interface_guide/openvpn_server.md)
* [OpenVPN 데이터 채널 오프로드(공식 README)](https://github.com/OpenVPN/openvpn/blob/master/README.dco.md){target="_blank"}
* [OpenVPN 데이터 채널 오프로드: 뛰어난 VPN 성능 구현](https://openvpn.net/as-docs/openvpn-dco/#openvpn-data-channel-offload--unleashing-superior-vpn-performance){target="_blank"}

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
