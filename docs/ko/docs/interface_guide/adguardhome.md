# AdGuard Home {#adguard-home}

AdGuard Home은 네트워크 전체에서 광고와 추적을 차단하는 소프트웨어입니다. 설정을 완료하면 클라이언트에 별도의 소프트웨어를 설치하지 않아도 홈 네트워크의 모든 기기에 적용됩니다.

## 지원 모델 {#supported-models}

??? "지원 모델"
    - GL-MT6000 (Fortify)
    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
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
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-A1300 (Slate Plus)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-AP1300 (Cirrus)
    - GL-S1300 (Convexa-S)

??? "지원하지 않는 모델"
    - GL-MG1300 (Mango 2)
    - GL-SFT1200 (Opal)
    - GL-MT1300 (Beryl)
    - GL-E750/E750V2 (Mudi)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-X750 (Spitz)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-X300B (Collie)

## 설정 {#setup}

라우터의 웹 관리 패널에 로그인하고 **APPLICATIONS** -> **AdGuard Home**으로 이동하세요.

스위치를 켜서 AdGuard Home을 활성화하고 **Apply**를 클릭하세요.

![AdGuard Home 활성화 적용](https://static.gl-inet.com/docs/router/en/4/interface_guide/adguard_home/apply.png){class="glboxshadow"}

- **AdGuard Home Handle Client Requests**: 이 옵션을 활성화하면 방화벽 규칙이 클라이언트 기기의 DNS 쿼리를 라우터의 DNS 서비스(dnsmasq)를 거치지 않고 AdGuard Home으로 직접 리디렉션합니다. 이로 인해 도메인 기반 VPN 정책과 자녀 보호 규칙이 작동하지 않게 됩니다. 일반적으로 dnsmasq에서 확인하는 로컬 호스트 이름을 사용하려면 AdGuard Home에서 추가 설정이 필요할 수 있습니다.

활성화되면 페이지에 AdGuard Home에서 제공하는 API를 통해 DNS 쿼리 및 차단된 도메인 등의 통계가 표시됩니다.

![AdGuard Home 웹 패널](https://static.gl-inet.com/docs/router/en/4/interface_guide/adguard_home/adguardhome_web_panel.png){class="glboxshadow"}

페이지 위쪽의 **Settings Page**를 클릭하세요.

![AdGuard Home 설정 페이지 열기](https://static.gl-inet.com/docs/router/en/4/interface_guide/adguard_home/settings_page.png){class="glboxshadow"}

고급 필터 규칙을 설정할 수 있는 공식 AdGuard Home 설정 페이지로 이동합니다.

![AdGuard Home 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/adguard_home/adguardhome_dashboard.png){class="glboxshadow"}

문의 사항이 있으면 [AdGuard Home 지원 센터](https://adguard.com/en/support.html){target="_blank"}에서 추가 지원을 받으세요.

---
