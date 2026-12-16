# NAT 설정 {#nat-settings}

이 기능은 펌웨어 v4.5부터 사용할 수 있으며, v4.9에서 NAT Mode로 이름이 변경되었습니다.

---

웹 관리 패널의 왼쪽에서 **NETWORK** -> **NAT Settings** 또는 **SECURITY** -> **NAT Mode**로 이동하세요.

이 페이지에서는 **Full Cone NAT**를 활성화하여 게임이나 스트리밍 등의 앱에서 피어 간 연결 안정성을 높이고, **SIP ALG**를 활성화하여 VoIP/SIP 기반 전화 서비스의 호환성 문제를 해결할 수 있습니다.

![NAT 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/nat_settings/nat_settings.png){class="glboxshadow"}

## 지원 모델 {#supported-models}

??? "지원 모델"
    - GL-MT6000 (Fortify)
    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-MG1300 (Mango 2)
    - GL-E5800 (Mudi 7)
    - GL-MT5000 (Brume 3)
    - GL-MT3600BE (Beryl 7)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-X2000 (Spitz Plus)
    - GL-B3000 (Marble)
    - GL-MT6000 (Flint 2)
    - GL-AX1800 (Flint)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-A1300 (Slate Plus)
    - GL-X300B (Collie)
    - ※GL-SFT1200 (Opal)
    - ※GL-E750/E750V2 (Mudi)

    **참고**: GL-SFT1200 (Opal)과 GL-E750/E750V2 (Mudi)는 펌웨어 v4.7 이상에서 이 기능을 지원합니다.

??? "지원하지 않는 모델"
    - GL-MT1300 (Beryl)
    - GL-AR750 (Creta)
    - GL-AR750S (Slate)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-X750/GL-X750V2 (Spitz)
    - GL-XE300 (Puli)
    - GL-B1300 (Convexa-B)

## Full Cone NAT {#full-cone-nat}

Full Cone NAT는 게임 콘솔이나 휴대전화 등의 기기가 온라인에서 다른 기기와 연결할 때(예: 멀티플레이어 게임 또는 영상 통화) 사용하는 "직접 연결 지름길" 역할을 합니다.

로컬 기기를 여러 계층 뒤에 숨기는 대신 외부 기기가 라우터를 통해 로컬 기기에 직접 연결할 수 있게 하여 피어 간(P2P) 연결 안정성을 높이고, 지연 시간을 줄이며, P2P 애플리케이션의 연결 실패를 해결합니다.

**참고**: 이 기능을 활성화하면 기기의 포트가 공용 네트워크에 노출되므로 다른 NAT 유형보다 보안 수준이 낮아질 수 있습니다.

## SIP ALG {#sip-alg}

SIP ALG(Application Layer Gateway)는 업무용 탁상 전화기나 앱 기반 통화 등의 VoIP/SIP 기반 통신 서비스를 위한 라우터의 "변환기" 역할을 합니다.

NAT 통과 문제를 해결하도록 설계된 이 기능은 통화 데이터를 조정하여 여러 NAT 계층을 원활하게 통과하도록 합니다. 여러 NAT 계층은 여러 라우터(예: 기본 라우터와 GL.iNet 라우터)가 있는 네트워크에서 흔히 나타나며, SIP ALG는 이러한 환경에서 충돌을 완화하고 통화 중단을 방지합니다.

**참고**: 호환되지 않거나 제대로 구현되지 않은 SIP ALG는 통화 품질을 저하시켜 단방향 오디오, 벨이 울리지 않음, 통화 끊김 또는 통화가 바로 음성 사서함으로 연결되는 등의 문제를 일으킬 수 있습니다.

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
