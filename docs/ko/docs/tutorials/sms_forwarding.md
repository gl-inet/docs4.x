# SMS 전달 {#sms-forwarding}

GL.iNet 셀룰러 라우터는 수신 메시지를 지정된 수신자에게 자동으로 보내는 SMS 전달 기능을 지원합니다.

**참고**: 이 기능은 기본 장착된 4G LTE/5G NR 모듈을 사용하는 GL.iNet 셀룰러 라우터에서만 작동하며, 다른 모듈이나 외장 USB 모듈에서는 지원되지 않습니다.

## 지원 모델 {#supported-models}

??? "지원 모델"
    - GL-E5800 (Mudi 7)
    - GL-X2000 (Spitz Plus)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-E750/E750V2 (Mudi)
    - GL-X750/GL-X750V2 (Spitz)
    - GL-XE300 (Puli)
    - GL-X300B (Collie)

??? "지원되지 않는 모델"
    - GL-MT6000 (Fortify)
    - GL-MG1300 (Mango 2)
    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-MT5000 (Brume 3)
    - GL-MT3600BE (Beryl 7)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-B3000 (Marble)
    - GL-MT6000 (Flint 2)
    - GL-AX1800 (Flint)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-SFT1200 (Opal)
    - GL-A1300 (Slate Plus)
    - GL-MT1300 (Beryl)
    - GL-AR750S (Slate)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-AP1300 (Cirrus)

## 빠른 설정 {#quick-setup}

GL-XE3000 (Puli AX)을 예로 설명합니다.

1. 먼저 [이 링크](../interface_guide/internet_cellular.md)를 참조하여 셀룰러 라우터를 설정하세요.

2. 라우터의 웹 관리 패널에 로그인하고 **INTERNET** -> **Cellular**로 이동하세요. 오른쪽 상단의 봉투 아이콘을 클릭하여 SMS 페이지로 이동하면 SMS 전달 설정을 확인할 수 있습니다.

    ![SMS 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/sms_forwarding/sms.png){class="glboxshadow"}

### 이메일로 전달 {#forward-via-email}

![이메일을 통한 SMS 전달 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/sms_forwarding/sms_forward_email.png){class="glboxshadow"}

- **SMTP Server Address**: 드롭다운 목록에서 Gmail, Outlook, iCloud, Yahoo의 사전 설정된 서버 주소를 선택할 수 있습니다. 사전 설정된 서버 주소가 있다고 해서 해당 제공업체의 인증 요구 사항과 호환된다는 의미는 아닙니다. 다른 메일 제공업체의 경우 해당 문서를 참조하거나 고객 지원팀에 문의하세요.

- **Encryption Method**: none, SSL/TLS, STARTTLS의 세 가지 옵션이 제공됩니다.
- **Username**: 이메일 주소를 입력하세요.
- **Password**: 앱 암호 등 이메일 제공업체에서 요구하는 SMTP 암호를 입력하세요. 아래의 제공업체별 요구 사항을 확인하세요.
- **Subject**: 이메일 제목을 설정하세요.

??? "Gmail"

    Gmail의 경우 Google 계정에 로그인하여 **App Passwords**를 생성해야 합니다. 공식 가이드 [앱 비밀번호로 로그인](https://support.google.com/accounts/answer/185833?hl=en){target="_blank"}을 확인하세요. 앱 비밀번호를 생성하기 전에 2단계 인증을 활성화해야 합니다.

    포트 465와 587을 모두 사용할 수 있습니다.

??? "Outlook.com"

    Outlook.com은 SMTP 인증에 OAuth2(최신 인증)를 요구합니다. SMTP 서버는 `smtp-mail.outlook.com`이며, 포트 `587`과 `STARTTLS`를 사용합니다.

    Outlook.com 계정으로 전달된 SMS 메시지를 보내기 전에 라우터 펌웨어가 이 인증 방식을 지원하는지 확인하세요.

    Microsoft의 [Outlook.com용 POP, IMAP 및 SMTP 설정](https://support.microsoft.com/en-us/outlook/pop-imap-and-smtp-settings-for-outlook-com){target="_blank"}을 참조하세요.

??? "iCloud"

    iCloud의 경우 로그인에 사용할 앱 암호를 생성해야 하며, 포트 587을 지원합니다. 공식 가이드 [다른 이메일 클라이언트 앱의 iCloud Mail 서버 설정](https://support.apple.com/en-hk/HT202304){target="_blank"} 및 [앱 암호 생성](https://support.apple.com/en-gb/HT204397){target="_blank"}을 참조하세요.

??? "Yahoo"

    Yahoo의 경우 로그인에 사용할 앱 암호를 설정해야 하며, 포트 465와 587을 모두 지원합니다. 공식 가이드 [Yahoo Mail의 POP 액세스 설정 및 지침](https://help.yahoo.com/kb/SLN4724.html){target="_blank"} 및 [타사 앱 암호 생성 및 관리](https://help.yahoo.com/kb/SLN15241.html){target="_blank"}를 참조하세요.

**참고**: 각 이메일 발신자에게는 일일 이메일 발송 건수 등 SMTP 발송 제한이 적용될 수 있습니다. 서비스 제공업체에 문의하세요.

이메일 주소는 최대 10개까지 추가할 수 있습니다.

### SMS로 전달 {#forward-via-sms}

![휴대전화로 SMS 전달 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/sms_forwarding/sms_forward_phone.png){class="glboxshadow"}

국가 번호를 선택하고 전화번호를 입력한 다음 Apply를 클릭하세요.

휴대전화 번호는 최대 10개까지 추가할 수 있습니다.

---

관련 문서

- [SMS](sms.md)

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
