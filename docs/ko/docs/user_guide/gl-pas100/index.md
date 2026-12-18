# PAS100 (GL-PAS100) 사용 가이드 {#pas100-gl-pas100-user-guide}

## 제품 개요 {#product-overview}

PAS100 (GL-PAS100)은 집이나 사무실 네트워크에 원격으로 액세스하고 해당 네트워크를 통해 인터넷에 접속할 수 있는 사설 액세스 동글입니다. 라우터를 교체할 필요 없이 이더넷 또는 Wi-Fi로 연결할 수 있습니다. 내장 터치스크린에서 웹 포털 없이 장치를 구성하고 액세스 코드를 생성할 수 있습니다. 외부에서는 GoodPAS 앱이나 호환되는 GL.iNet 여행용 라우터를 사용하여 PAS100과 암호화된 연결을 설정하세요. 그러면 일반적으로 집이나 사무실 네트워크에서만 이용할 수 있는 파일, 내부 웹 페이지, NAS 장치 및 기타 리소스에 액세스할 수 있습니다.

![gl-pas100 인터페이스](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/pas100_interface.png){class="glboxshadow"}

## 패키지 구성품 {#package-contents}

패키지에는 다음 항목이 포함되어 있습니다.

- 1 x PAS100 (GL-PAS100)
- 1 x 사용 설명서
- 1 x 감사 카드
- 1 x 이더넷 케이블
- 1 x 전원 케이블
- 1 x 전원 어댑터
- 1 x 변환 플러그 (배송 국가에 따라 다름)

## 터치스크린 {#touchscreen}

| 화면 표시                    | 설명         |
| :-------------------------------- | :------------------ |
| ![시작 중](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/booting.png){width="400"} | **시작 중** |
| ![화면 잠금 암호 설정](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/set-passcode.png){width="400"} | **화면 잠금 암호 설정**<br>개인정보를 보호하기 위해 PAS100의 화면 잠금 암호를 설정하세요. |
| ![네트워크 설정](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/network.png){width="400"} | **네트워크 연결**<br>이더넷 또는 Wi-Fi를 통해 인터넷 연결을 설정하세요. |
| ![홈](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/home.png){width="400"} | **홈 화면**<br>**Account**: GoodPAS 앱을 통해 원격으로 관리할 수 있도록 PAS100을 계정에 연결하는 바인딩 코드를 생성합니다.<br>**Device**: 원격 액세스를 위한 액세스 코드를 생성하고 연결된 클라이언트를 관리합니다.<br>**Settings**: 터치스크린 암호, 펌웨어 업데이트 및 네트워크 설정을 관리합니다.|
|![기본 설정](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/settings.png){width="300"} | **기본 설정**<br>**Passcode**: 터치스크린 잠금을 활성화하거나 비활성화하고, 잠금 암호를 변경합니다.<br>**Update**: 장치 펌웨어를 업데이트합니다.<br>**Network**: 인터넷 연결 및 장애 조치 설정을 구성합니다.|
| ![네트워크 설정](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/network-settings.png){width="300"} | **네트워크 설정**<br>**Ethernet**: 유선 네트워크 연결을 구성합니다.<br>**Wi-Fi**: Wi-Fi 네트워크에 연결합니다.<br>**Failover**: 활성화하면 이더넷 링크가 끊어질 때 자동으로 Wi-Fi로 전환합니다. |

## PAS100 연결 방법 {#how-to-connect-to-pas100}

### 1. 전원 켜기 {#1-power-on}

두 부분으로 구성된 전원 어댑터를 조립하세요. 어댑터를 PAS100에 연결하고 콘센트에 꽂으세요. PAS100이 자동으로 시작됩니다.
    
### 2. 인터넷에 연결하기 {#2-connect-to-the-internet}

이더넷 또는 Wi-Fi를 통해 PAS100의 인터넷 연결을 설정하세요.

- 이더넷

    이더넷 케이블을 사용하여 PAS100의 이더넷 포트를 인터넷에 연결된 라우터, 네트워크 스위치 또는 벽면 이더넷 단자에 연결하세요.

- Wi-Fi

    터치스크린에서 Wi-Fi 아이콘을 탭하여 사용 가능한 네트워크를 검색하세요. 연결할 네트워크를 선택하고 암호를 입력한 다음 **Apply**를 탭하세요.

PAS100이 네트워크에 연결되면 터치스크린에 "IP Obtained"가 표시됩니다.

### 3. 화면 잠금 암호 설정하기 {#3-set-a-screen-lock-passcode}

보안을 위해 화면 안내에 따라 PAS100의 터치스크린 잠금 암호를 설정하세요. **Settings** -> **Passcode**에서 암호를 활성화하거나 비활성화하고 변경할 수 있습니다.

### 4. 원격 액세스 설정하기 {#4-set-up-remote-access}

PAS100은 GoodPAS 네트워크에서 메인 노드로만 작동하며, 하나 이상의 클라이언트 노드와 보안 연결을 설정합니다. 연결된 클라이언트 노드는 PAS100에 연결된 로컬 네트워크의 장치와 서비스에 액세스하고, 해당 네트워크의 공인 IP 주소를 사용하여 인터넷에 접속할 수 있습니다.

호환되는 GL.iNet 여행용 라우터 또는 GoodPAS 앱을 실행하는 장치를 클라이언트 노드로 사용할 수 있습니다. 아래 두 가지 방법 중 하나를 따라 원격 액세스를 설정하세요.

#### GoodPAS 앱 사용하기 {#using-the-goodpas-app}

다음 예시에서는 PAS100과 GoodPAS 앱을 실행하는 노트북을 사용하여 GoodPAS 네트워크를 설정합니다.

1. GoodPAS 앱을 설치하세요.

    GoodPAS 앱은 Windows, macOS, Android 및 iOS에서 사용할 수 있습니다. 터치스크린의 QR 코드를 스캔하거나 [GoodPAS 앱 다운로드 페이지](https://www.gl-inet.com/pages/app-pas){target="_blank"}를 방문하여 휴대폰이나 컴퓨터 등의 장치에 앱을 다운로드하고 설치하세요.

    ![앱 다운로드](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/download-app.png){class="glboxshadow"}

2. Wi-Fi 또는 이더넷을 통해 노트북을 인터넷에 연결된 네트워크에 연결하세요.

3. 액세스 코드를 생성하세요.

    아래와 같이 PAS100의 터치스크린에서 **Device** 아이콘을 탭하여 액세스 코드를 생성하세요.

    ![액세스 코드 생성](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/generate-access-code.png){class="glboxshadow"}

    **참고**: 액세스 코드의 유효 시간은 **30**분입니다. 만료되면 새 액세스 코드를 생성해야 연결할 수 있습니다.

4. 액세스 코드를 입력하세요.

    노트북에서 GoodPAS 앱을 열고 액세스 코드를 입력하세요. 그러면 GoodPAS 앱이 PAS100에 자동으로 연결됩니다.
    
    GoodPAS 모바일 앱을 사용하는 경우 액세스 코드를 직접 입력하지 않고 QR 코드를 스캔하여 연결할 수도 있습니다.

    ![액세스 코드 입력](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/enter-access-code.png){class="glboxshadow"}

    연결이 설정되면 GoodPAS 앱의 홈 페이지에 출구 IP 주소와 연결 상태가 표시됩니다.

    ![홈 페이지](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/home-page.png){class="glboxshadow"}

#### GL.iNet 여행용 라우터 사용하기 {#using-a-glinet-travel-router}

다음 예시에서는 **PAS100**과 **Beryl AX (GL-MT3000)**를 사용하여 GoodPAS 네트워크를 설정합니다.

**참고**: 여행용 라우터는 GoodPAS를 지원하고 펌웨어 v4.11.1 이상을 실행해야 합니다.

1. 아래와 같이 PAS100의 터치스크린에서 **Device** 아이콘을 탭하여 액세스 코드를 생성하세요.

    ![액세스 코드 생성](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/generate-access-code.png){class="glboxshadow"}

    **참고**: 액세스 코드의 유효 시간은 **30**분입니다. 만료되면 새 액세스 코드를 생성해야 연결할 수 있습니다.

2. Beryl AX의 웹 관리 패널에 로그인하고 **INTERNET** 페이지로 이동하세요. 지원되는 인터넷 연결 방식인 이더넷, 리피터, 테더링 또는 셀룰러 중 하나를 사용하여 인터넷에 연결하세요.

    아래 예시에서 Beryl AX는 선전에 위치하며 China Unicom Guangdong Province 네트워크를 사용하는 iPhone 17의 개인용 핫스팟에 연결되어 있습니다.

    ![여행 중 네트워크](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-network.png){class="glboxshadow"}

3. Beryl AX의 웹 관리 패널에서 **CLOUD SERVICES** -> **GoodPAS**로 이동하세요. **Get Started**를 클릭하세요.

    ![여행용 라우터 1](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-router-1.png){class="glboxshadow"}

    1단계에서 얻은 액세스 코드를 입력하세요.

    ![여행용 라우터 2](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-router-2.png){class="glboxshadow"}

    확인이 완료될 때까지 기다리세요. 그러면 Beryl AX가 PAS100에 연결됩니다. 이제 PAS100에 연결된 네트워크를 통해 인터넷에 접속할 수 있습니다.

    ![여행용 라우터 3](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-router-3.png){class="glboxshadow"}

    여행용 라우터의 GoodPAS 페이지에서 연결 상태를 확인하고, 링크 속도를 테스트하고, Access Mode를 구성할 수 있습니다. 자세한 내용은 [GoodPAS 가이드](../../interface_guide/goodpas_4.11.md)를 참조하세요.

## GoodPAS 앱 관리 {#goodpas-app-management}

GoodPAS 앱은 원격 액세스 및 PAS 장치 관리를 위해 GL.iNet에서 개발한 애플리케이션입니다. 이 앱에서 PAS100을 계정에 연결하여 정보를 확인하고 클라이언트를 원격으로 관리할 수 있습니다.

### 로그인 및 장치 연결 {#sign-in-and-bind-a-device}

1. GoodPAS 앱의 **Sign in** 페이지로 이동하고 GL.iNet 계정으로 로그인하세요. 계정이 없다면 먼저 가입하세요.

    ![로그인](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/log-in.png){class="glboxshadow"}

2. 아래와 같이 PAS100의 터치스크린에서 **Account** 아이콘을 탭하여 바인딩 코드를 생성하세요.

    ![바인딩 코드 생성](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/binding-code.png){class="glboxshadow"}

    **참고**: 바인딩 코드의 유효 시간은 **1**분입니다. 만료되면 새 바인딩 코드를 생성해야 합니다.

3. GoodPAS 앱에서 **My Devices** 페이지로 이동한 다음 바인딩 코드를 입력하여 PAS100을 계정에 연결하세요. PAS100의 터치스크린에서도 연결된 계정을 확인할 수 있습니다.

    ![바인딩 코드 입력](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-device.png){class="glboxshadow"}

    PAS100 장치가 여러 대 있는 경우 오른쪽 하단의 **+** 버튼을 클릭하고 각 장치의 바인딩 코드를 입력하여 계정에 추가하세요.

    ![다른 장치 연결](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/bind-other-devices.png){class="glboxshadow"}

    PAS100을 계정에 연결한 후 해당 장치를 클릭하여 관리 페이지를 여세요. 여기에서 기본 정보를 확인하고, 클라이언트 연결 상태를 확인하고, 새 클라이언트를 추가할 수 있습니다.

### 클라이언트 관리 {#manage-clients}

클라이언트 목록에는 각 클라이언트의 연결 상태와 연결 지속 시간 또는 마지막 연결 시간이 표시됩니다. 이 섹션에서 다른 클라이언트를 원격으로 추가하고, 이름을 변경하거나 삭제할 수 있습니다.

**참고**: 녹색 점은 연결된 클라이언트를, 회색 점은 연결이 끊어진 클라이언트를 나타냅니다.

![클라이언트 정보](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/client-info.png){class="glboxshadow"}

클라이언트 목록에서 연필 아이콘을 클릭하여 클라이언트 이름을 변경하거나 휴지통 아이콘을 클릭하여 삭제하세요.

외부에서 새 클라이언트 장치를 PAS100에 연결하려면 관리 페이지 상단의 **Add Client**를 클릭하고 클라이언트의 사용자 지정 이름을 입력하세요.

![클라이언트 추가 1](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-1.png){class="glboxshadow"}

그러면 액세스 코드가 자동으로 생성됩니다. **Copy**를 클릭하여 코드를 복사하거나, **QR Code**를 클릭하여 QR 코드를 표시하거나, **Share**를 클릭하여 공유하세요.

![클라이언트 추가 2](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-2.png){class="glboxshadow"}

새 클라이언트 장치에 액세스 코드를 입력하여 PAS100에 연결하세요. 연결되면 아래와 같이 클라이언트 목록에 해당 클라이언트가 표시됩니다.

![클라이언트 추가 3](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-3.png){class="glboxshadow"}

### 장치 정보 확인 {#view-device-information}

**Basic info** 섹션을 펼쳐 PAS100의 이름, 장치 ID, MAC 주소 및 펌웨어 버전을 확인하세요.

![기본 정보](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/basic-info.png){class="glboxshadow"}

장치 이름 옆의 연필 아이콘을 클릭하여 사용자 지정 이름을 설정할 수 있습니다.

![장치 이름 편집](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/edit-device-name.png){class="glboxshadow"}

### 장치의 계정 연결 해제 {#unbind-the-device}

PAS100과 계정의 연결을 해제하려면 페이지 하단의 **Unbind**를 클릭하세요. PAS100에서도 계정 연결 정보가 삭제됩니다.

![계정 연결 해제](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/unbind.png){class="glboxshadow"}

## 자주 묻는 질문 {#faq}

1. **질문: GoodPAS란 무엇이며, PAS100과 어떤 관계가 있나요?**

    **답변**: GoodPAS는 하드웨어와 소프트웨어를 결합한 전용 사설 액세스 시스템(Private Access System, PAS)입니다. 암호화된 터널을 사용하여 외부 네트워크에서 집이나 사무실 네트워크의 장치와 서비스에 액세스할 수 있도록 합니다.

    PAS100은 GoodPAS 서버를 구축하기 위한 독립형 하드웨어 장치입니다. 일부 GL.iNet 라우터에도 장치 모델과 펌웨어 버전에 따라 GoodPAS 기능이 내장되어 있습니다.

2. **질문: PAS100을 통해 어떤 장치와 서비스에 원격으로 액세스할 수 있나요?**

    **답변**: PAS100에 연결된 집이나 사무실 네트워크에서 연결 가능한 장치와 서비스에 원격으로 액세스할 수 있습니다. 예를 들어 NAS 장치, IP 카메라, 프린터 및 내부 시스템 등이 있습니다. 액세스할 수 있는 리소스는 네트워크 구성과 액세스 권한에 따라 달라집니다.

3. **질문: PAS100을 이더넷과 Wi-Fi에 동시에 연결할 수 있나요? 사용할 연결을 수동으로 선택할 수 있나요?**

    **답변**: PAS100은 이더넷과 Wi-Fi에 동시에 연결할 수 있지만, 인터넷 접속에는 한 번에 하나의 연결만 사용합니다. 이더넷이 우선하며 수동 전환은 지원되지 않습니다. 장애 조치가 활성화된 경우 이더넷 링크가 끊어지면 PAS100이 자동으로 Wi-Fi로 전환합니다.

4. **질문: 라우터를 클라이언트 노드로 PAS100에 연결할 수 있나요?**

    **답변**: 예. GoodPAS를 지원하고 펌웨어 v4.11.1 이상을 실행하는 GL.iNet 여행용 라우터는 클라이언트 노드로 PAS100에 연결할 수 있습니다. 가정용 라우터는 클라이언트 노드로 사용할 수 없습니다.
