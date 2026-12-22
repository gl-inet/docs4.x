# 네트워크 스토리지 {#network-storage}

## 소개 {#introduction}

네트워크 스토리지를 사용하면 라우터에 연결된 USB 드라이브나 microSD 카드의 파일을 공유할 수 있습니다. 네트워크의 기기는 지원되는 파일 공유 프로토콜과 설정된 액세스 권한을 사용하여 공유 폴더에 액세스할 수 있습니다.

모델에 따라 GL.iNet 라우터에는 microSD (TF) 카드 슬롯, USB 플래시 드라이브 및 휴대용 외장 하드 드라이브용 USB 포트 또는 둘 다 있습니다. 모델에서 지원하는 서비스에 따라 Samba, WebDAV 또는 DLNA로 파일을 공유할 수 있습니다. 지원되는 파일 시스템에는 NTFS, FAT32, ext4가 있습니다.

!!! Note

    1. USB 하드 드라이브는 라우터의 USB 포트가 공급할 수 있는 것보다 더 많은 전력이 필요할 수 있습니다. 드라이브에 필요한 경우 외부 전원 공급 장치를 사용하세요.

    2. 일부 모델은 USB 포트가 있지만 내부 플래시 저장 공간이 제한되어 네트워크 스토리지를 지원하지 않습니다.

    3. 웹 관리 패널에서는 공유 폴더를 설정할 수 있지만 파일 관리 기능은 제공하지 않습니다. 저장 장치의 파일을 관리하려면 아래에 설명된 호환 클라이언트나 [모바일 앱](https://www.gl-inet.com/app/#download-app-glinet){target="_blank"}을 사용하세요.

## 지원 모델 {#supported-models}

다음 표는 네트워크 스토리지를 지원하는 모델과 각 모델에서 사용할 수 있는 서비스를 보여 줍니다.

내부 플래시 저장 공간이 32 MB 이하인 모델은 네트워크 스토리지를 지원하지 않습니다.

| 라우터 모델                           | Samba | WebDAV | DLNA | USB 포트 | MicroSD 카드 |
| :------------------------------------- | :---: | :---: | :---: | :------: | :----------: |
| GL-MT6000 (Fortify)                    | √     | √     | √     | √        | -            |
| GL-MG1300 (Mango 2)                    | √     | -     | -     | √        | -            |
| GL-BE14000 (Flint 4)                   | √     | √     | √     | √        | -            |
| GL-BE10000 (Slate 7 Pro)               | √     | √     | √     | √        | -            |
| GL-E5800 (Mudi 7)                      | √     | √     | √     | √        | -            |
| GL-MT3600BE (Beryl 7)                  | √     | √     | √     | √        | -            |
| GL-MT5000 (Brume 3)                    | √     | √     | √     | √        | -            |
| GL-BE9300 (Flint 3)                    | √     | √     | √     | √        | -            |
| GL-BE6500 (Flint 3e)                   | √     | √     | √     | √        | -            |
| GL-BE3600 (Slate 7)                    | √     | √     | √     | √        | -            |
| GL-X2000 (Spitz Plus)                  | √     | √     | √     | √        | -            |
| GL-MT6000 (Flint 2)                    | √     | √     | √     | √        | -            |
| GL-XE3000 (Puli AX)                    | √     | √     | √     | √        | √            |
| GL-X3000 (Spitz AX)                    | √     | √     | √     | √        | √            |
| GL-MT3000 (Beryl AX)                   | √     | √     | √     | √        | -            |
| GL-MT2500/GL-MT2500A (Brume 2)         | √     | √     | √     | √        | -            |
| GL-AXT1800 (Slate AX)                  | √     | √     | √     | √        | √            |
| GL-AX1800 (Flint)                      | √     | √     | √     | √        | -            |
| GL-A1300 (Slate Plus)                  | √     | √     | √     | √        | -            |
| GL-S1300 (Convexa-S)                   | √     | √     | √     | √        | -            |
| GL-SFT1200 (Opal)<br>**FW 4.8+**     | √     | -     | -     | √        | -            |
| GL-E750V2 (Mudi V2)<br>**FW 4.8+**   | √     | -     | -     | √        | √            |
| GL-AR750S-EXT (Slate)<br>**FW 4.7+** | √     | -     | -     | √        | √            |

## 저장 장치 연결 {#connect-storage-device}

microSD (TF) 카드를 삽입하려면 라우터의 전원을 끄고 카드를 삽입한 다음 라우터의 전원을 다시 켜세요.

USB 드라이브를 라우터의 USB 포트에 연결하세요. 드라이브에 외부 전원 공급 장치가 필요한 경우 함께 연결하세요.

라우터의 웹 관리 패널에 로그인하고 **APPLICATIONS** -> **Network Storage**로 이동하세요.

![네트워크 스토리지](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/network_storage_init.png){class="glboxshadow"}

라우터가 저장 장치를 감지하면 아래와 같이 페이지에 장치 정보가 표시됩니다.

![네트워크 스토리지, 디스크 감지됨](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/disk_found.png){class="glboxshadow"}

## Samba 설정 {#set-up-samba}

1. **Enable Samba**를 켜고 **Apply**를 클릭하세요.

    ![Samba 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba1.png){class="glboxshadow"}

    * **Allow Access Samba from WAN**: 라우터의 WAN 측 네트워크에 있는 기기가 Samba 서비스에 액세스하도록 하려면 이 옵션을 활성화하세요.

2. **Quick Setup Share**를 클릭하여 공유 폴더를 설정하세요.

    ![Samba 빠른 공유 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba2.png){class="glboxshadow"}

3. 사용자를 추가하고 **Next**를 클릭하세요. 파일 공유 사용자 계정이 이미 있으면 이 단계는 건너뜁니다.

    ![Samba 사용자 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba3.png){class="glboxshadow"}

4. 삼각형 아이콘을 클릭하여 폴더 목록을 펼치세요. 공유할 폴더를 선택한 다음 **Next**를 클릭하세요. 저장 장치 항목 아래의 모든 폴더를 공유하려면 해당 항목의 이름(예: `disk1_part1`)을 선택하세요.

    ![Samba 공유 폴더 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba4.png){class="glboxshadow"}

5. 공유 폴더를 설정하세요.

    새 사용자는 기본적으로 **Read-Only User**에 추가됩니다. 사용자가 파일을 수정하거나 삭제할 수 있도록 하려면 **Read-Only User**에서 제거하고 **Read-Write User**에 추가하세요. **Apply**를 클릭하여 설정을 저장하세요.

    보안을 위해 **Anonymous Access**를 비활성화 상태로 유지하세요.

    ![Samba 공유 폴더 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba5.png){class="glboxshadow"}

6. 폴더 액세스 링크를 복사하세요.

    페이지에 Windows 및 macOS, Linux, Android, iOS를 포함한 유닉스 계열 운영 체제용 액세스 링크가 표시됩니다.

    적절한 링크를 사용하여 공유 폴더에 액세스하세요. 방법은 [Samba 클라이언트](#samba-client)를 참고하세요.

    ![Samba 폴더 액세스 링크](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba6.png){class="glboxshadow"}

    **참고:** **Allow Access Samba from WAN**이 활성화되어 있고 라우터의 WAN 측 네트워크에서 공유 폴더에 액세스하는 경우, 액세스 링크의 LAN IP 주소(기본값: 192.168.8.1)를 라우터의 WAN IP 주소로 바꾸세요. WAN IP 주소는 웹 관리 패널의 **INTERNET** 페이지에 표시됩니다.

---

## WebDAV 설정 {#set-up-webdav}

1. **Enable WebDAV**를 켜고 **Apply**를 클릭하세요.

    ![WebDAV 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav1.png){class="glboxshadow"}

    * **Allow Access WebDAV from WAN**: 라우터의 WAN 측 네트워크에 있는 기기가 WebDAV 서비스에 액세스하도록 하려면 이 옵션을 활성화하세요.

    * **WebDAV Protocol**: **HTTP**는 트래픽을 암호화하지 않습니다. **HTTPS**는 트래픽을 암호화하며 자체 서명 인증서를 사용합니다.

    * **WebDAV Port**: 다른 서비스와 충돌하지 않는 한 기본 포트를 유지하세요. 변경하는 경우 권장 범위인 1024–65535의 포트를 사용하세요.

2. **Quick Setup Share**를 클릭하여 공유 폴더를 설정하세요.

    ![WebDAV 빠른 공유 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav2.png){class="glboxshadow"}

3. 사용자를 추가하고 **Next**를 클릭하세요. 파일 공유 사용자 계정이 이미 있으면 이 단계는 건너뜁니다.

    ![WebDAV 사용자 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav3.png){class="glboxshadow"}

4. 삼각형 아이콘을 클릭하여 폴더 목록을 펼치세요. 공유할 폴더를 선택한 다음 **Next**를 클릭하세요. 저장 장치 항목 아래의 모든 폴더를 공유하려면 해당 항목의 이름(예: `disk1_part1`)을 선택하세요.

    ![WebDAV 공유 폴더 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav4.png){class="glboxshadow"}

5. 공유 폴더를 설정하세요.

    새 사용자는 기본적으로 **Read-Only User**에 추가됩니다. 사용자가 파일을 수정하거나 삭제할 수 있도록 하려면 **Read-Only User**에서 제거하고 **Read-Write User**에 추가하세요. **Apply**를 클릭하여 설정을 저장하세요.

    보안을 위해 **Anonymous Access**를 비활성화 상태로 유지하세요.

    ![WebDAV 공유 폴더 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav5.png){class="glboxshadow"}

6. 폴더 액세스 링크를 복사하세요.

    페이지에 Windows 및 macOS, Linux, Android, iOS를 포함한 유닉스 계열 운영 체제용 액세스 링크가 표시됩니다.

    적절한 링크를 사용하여 공유 폴더에 액세스하세요. 방법은 [WebDAV 클라이언트](#webdav-client)를 참고하세요.

    ![WebDAV 폴더 액세스 링크](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav6.png){class="glboxshadow"}

    **참고:** **Allow Access WebDAV from WAN**이 활성화되어 있고 라우터의 WAN 측 네트워크에서 공유 폴더에 액세스하는 경우, 액세스 링크의 LAN IP 주소(기본값: 192.168.8.1)를 라우터의 WAN IP 주소로 바꾸세요. WAN IP 주소는 웹 관리 패널의 **INTERNET** 페이지에 표시됩니다.

---

## DLNA 설정 {#set-up-dlna}

1. **Enable DLNA**를 켜고 **Apply**를 클릭하세요.

    ![DLNA 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/dlna1.png){class="glboxshadow"}

2. 필요한 경우 **Share Path**를 변경하세요.

    ![DLNA 공유 경로](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/dlna2.png){class="glboxshadow"}

3. DLNA 호환 스마트 TV를 라우터의 네트워크에 연결한 다음 TV의 미디어 플레이어에서 DLNA 서버를 찾으세요.

---

## Samba 클라이언트 {#samba-client}

=== "Windows"

    다음 예에서는 Windows 11을 사용합니다. Windows 10에서도 단계는 비슷하지만 메뉴 옵션이 다를 수 있습니다.

    파일 탐색기를 열고 왼쪽 창의 **This PC**를 마우스 오른쪽 버튼으로 클릭하세요. **Show more options** -> **Add a network location**을 선택하세요.

    ![Windows 11 네트워크 위치 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location.png){class="glboxshadow"}

    **Choose a custom network location**을 클릭한 다음 **Next**를 클릭하세요.

    ![Windows 11 네트워크 위치 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_2.png){class="glboxshadow"}

    Samba 설정에 표시된 Windows 액세스 링크를 입력한 다음 **Next**를 클릭하세요.

    ![Windows 11 네트워크 위치 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_3.png){class="glboxshadow"}

    이 네트워크 위치의 이름을 입력한 다음 **Next**를 클릭하세요.

    ![Windows 11 네트워크 위치 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_4.png){class="glboxshadow"}

    **Finish**를 클릭하세요.

    ![Windows 11 네트워크 위치 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_5.png){class="glboxshadow"}

    메시지가 표시되면 파일 공유 사용자 이름과 비밀번호를 입력한 다음 **OK**를 클릭하세요.

    ![Windows 11 네트워크 위치 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_6.png){class="glboxshadow"}

=== "macOS"

    Finder를 사용하여 SMB로 공유 폴더에 액세스하세요.

    Finder를 열고 메뉴 막대에서 **Go** -> **Connect to Server**를 선택하세요. Samba 설정에 표시된 유닉스 계열 액세스 링크를 붙여 넣으세요.

    ![네트워크 스토리지, macOS Finder에서 서버에 연결](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_connect_to_server.png){class="glboxshadow"}

    메시지가 표시되면 공유 폴더 설정 중에 생성한 사용자 이름과 비밀번호를 입력하세요.

    **Anonymous Access**가 활성화되어 있으면 대신 **Guest**를 선택하세요.

    ![네트워크 스토리지, macOS Finder 서버 연결 사용자 이름과 비밀번호](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_username_password.png){class="glboxshadow"}

    **Continue**를 클릭하세요. 연결된 서버가 Finder 사이드바에 표시됩니다.

    ![네트워크 스토리지, macOS Finder Samba 연결됨](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_samba_connected.png){class="glboxshadow"}

=== "Android"

    SMB 파일 공유를 지원하는 Android 앱은 여러 가지가 있습니다. 다음 예에서는 [Cx File Explorer](https://play.google.com/store/apps/details?id=com.cxinventor.file.explorer&hl=en&gl=US){target="_blank"}를 사용합니다.

    홈 화면에서 **NETWORK**를 탭하세요.

    ![Cx File Explorer 홈 화면](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_home.png){class="glboxshadow" width="400"}

    **New Location**을 탭하세요.

    ![Cx File Explorer 새 위치](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_new_location.png){class="glboxshadow" width="400"}

    **SMB**를 탭하세요.

    ![Cx File Explorer SMB 서비스 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_remote.png){class="glboxshadow" width="350"}

    **Host**, **Username**, **Password**를 입력하세요. **Anonymous Access**를 사용하는 경우 **Anonymous**를 선택하세요.

    ![Cx File Explorer SMB 연결 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_smb.png){class="glboxshadow" width="350"}

=== "iOS"

    iOS의 [Files](https://apps.apple.com/us/app/files/id1232058109){target="_blank"} 앱은 SMB 파일 공유를 지원합니다. [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"}와 같은 다른 앱을 사용할 수도 있습니다.

    다음 예에서는 각 앱으로 공유 폴더에 액세스하는 방법을 설명합니다.

    - [Files](https://apps.apple.com/us/app/files/id1232058109){target="_blank"} 앱으로 Samba 서버에 연결하는 방법입니다.

        **Files** 앱을 여세요. 이전에 삭제했다면 App Store에서 다시 설치하세요.

        ![iPhone에서 Files 검색](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios15-iphone-12-pro-home-screen-search-files.jpg){class="glboxshadow" width="300"}

        화면 하단의 **Browse** 탭을 탭한 다음 오른쪽 상단의 **More**(점 세 개) 버튼을 탭하세요.

        ![iOS Files SMB 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_1.png){class="glboxshadow" width="560"}

        **Connect to Server**를 탭하세요. [Samba 설정](#set-up-samba)에서 얻은 유닉스 계열 액세스 링크를 입력한 다음 **Connect**를 탭하세요.

        ![iOS Files SMB 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_2.png){class="glboxshadow" width="560"}

        **Registered User**를 선택하고 **Name** 및 **Password** 필드에 파일 공유 사용자 이름과 비밀번호를 입력하세요. **Anonymous Access**가 활성화되어 있으면 대신 **Guest**를 선택하세요.

        ![iOS Files SMB 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_3.png){class="glboxshadow" width="560"}

        **Next**를 탭하여 서버에 연결하고 사용 가능한 공유 폴더를 확인하세요.

        ![iOS Files SMB 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_4.png){class="glboxshadow" width="560"}

        연결된 서버가 **Browse** 탭의 **Shared** 아래에 표시됩니다.

        ![iOS Files SMB 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_5.png){class="glboxshadow" width="560"}

    - [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"} 앱으로 Samba 서버에 연결하는 방법입니다.

        오른쪽 하단의 더하기 버튼을 탭하세요.

        ![Documents Samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_1.png){class="glboxshadow" width="560"}

        **Add Connection**을 탭하세요.

        ![Documents Samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_2.png){class="glboxshadow" width="560"}

        **Windows SMB**를 탭하세요.

        ![Documents Samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_3.png){class="glboxshadow" width="560"}

        **Title**에 연결 이름을, **URL**에 액세스 링크를, **Login**과 **Password**에 파일 공유 사용자 이름과 비밀번호를 입력하세요. **Anonymous Access**가 활성화되어 있으면 **Login**과 **Password**를 비워 두세요.

        **Done**을 탭하여 연결을 저장하세요.

        ![Documents Samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/documents_4_samba.png){class="glboxshadow" width="560"}

## WebDAV 클라이언트 {#webdav-client}

=== "Windows"

    WebDAV를 지원하는 Windows 애플리케이션은 여러 가지가 있으며, [RaiDrive](https://www.raidrive.com/){target="_blank"}, [Cyberduck](https://cyberduck.io/download/){target="_blank"}, [WinSCP](https://winscp.net/eng/index.php){target="_blank"} 등이 있습니다.

    다음 예에서는 RaiDrive를 사용합니다.

    상단의 **Add** 버튼을 클릭하세요.

    ![RaiDrive WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/raidrive_add.png){class="glboxshadow"}

    **Storage** 영역에서 **NAS** -> **WebDAV**를 클릭하세요.

    **Address** 영역에서 **Address** 옆의 체크박스를 선택하거나 해제하여 HTTPS 또는 HTTP를 선택한 다음 주소를 입력하세요. 라우터의 WebDAV 설정에 구성된 프로토콜을 사용하세요.

    **Account** 영역에서 파일 공유 사용자 이름과 비밀번호를 입력하세요. 라우터에서 **Anonymous Access**가 활성화되어 있으면 대신 **Anonymous**를 선택하세요.

    **Connect**를 클릭하세요. 공유 폴더가 파일 탐색기에 선택한 드라이브 문자로 표시됩니다.

    ![RaiDrive WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/raidrive_new_drive_webdav.png){class="glboxshadow"}

=== "macOS"

    WebDAV를 지원하는 앱은 여러 가지가 있으며, [FE File Explorer](https://apps.apple.com/hk/app/fe-file-explorer/id1444382558?l=en&mt=12){target="_blank"}, [Cyberduck](https://cyberduck.io/download/){target="_blank"} 등이 있습니다.

    다음 예에서는 FE File Explorer를 사용합니다.

    상단의 **Add** 버튼을 클릭하세요.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_add.png){class="glboxshadow"}

    **WebDAV**를 선택하세요.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_webdav.png){class="glboxshadow"}

    연결 설정을 입력하세요. 라우터에서 **Anonymous Access**가 활성화되어 있으면 **User Name**과 **Password**를 비워 두세요. **Save & Connect**를 클릭하세요.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_webdav_connection_setting.png){class="glboxshadow"}

    HTTPS로 연결할 때 라우터가 자체 서명 인증서를 사용하므로 인증서 경고가 표시될 수 있습니다. 인증서를 수락하기 전에 서버 주소가 라우터의 주소와 일치하는지 확인하세요.

=== "Android"

    WebDAV를 지원하는 Android 앱은 여러 가지가 있으며, 여기서는 [Cx File Explorer](https://play.google.com/store/apps/details?id=com.cxinventor.file.explorer&hl=en&gl=US){target="_blank"}를 사용합니다.

    **참고:** Cx File Explorer는 WebDAV 연결에서 익명 액세스를 지원하지 않습니다.

    홈 화면에서 **NETWORK**를 탭하세요.

    ![Cx File Explorer 홈 화면](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_home.png){class="glboxshadow" width="380"}

    **New Location**을 탭하세요.

    ![Cx File Explorer 새 위치](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_new_location.png){class="glboxshadow" width="380"}

    **WebDAV**를 탭하세요.

    ![Cx File Explorer WebDAV 서비스 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_remote.png){class="glboxshadow" width="380"}

    **Host**, **Port**, **Username**, **Password**를 입력하세요.

    ![Cx File Explorer WebDAV 연결 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/cx_file_explorer_webdav.png){class="glboxshadow" width="380"}

=== "iOS"

    WebDAV를 지원하는 iOS 앱은 여러 가지가 있으며, 여기서는 [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"}를 사용합니다.

    오른쪽 하단의 더하기 버튼을 탭하세요.

    ![Documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_1.png){class="glboxshadow" width="380"}

    **Add Connection**을 탭하세요.

    ![Documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_2.png){class="glboxshadow" width="380"}

    **WebDAV Server**를 탭하세요.

    ![Documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_3.png){class="glboxshadow" width="380"}

    **Title**에 연결 이름을, **URL**에 액세스 링크를, **Login**과 **Password**에 파일 공유 사용자 이름과 비밀번호를 입력하세요.

    **Done**을 탭하여 연결을 저장하세요.

    ![Documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_4_webdav.png){class="glboxshadow" width="380"}

## 모바일 앱 사용 {#using-mobile-app}

웹 관리 패널에서는 공유 폴더를 설정할 수 있지만 파일 관리 기능은 제공하지 않습니다. 로컬 네트워크를 통해 라우터에 연결한 상태에서 [모바일 앱](https://www.gl-inet.com/app/#download-app-glinet){target="_blank"}으로 파일을 관리할 수 있습니다.

- 앱에서 **로컬 네트워크**를 통해 라우터에 연결하면 저장 장치와 용량을 확인하고 파일을 읽고 쓸 수 있습니다.

- 앱에서 **클라우드**를 통해 라우터에 연결하면 저장 장치와 용량은 확인할 수 있지만 파일을 읽거나 쓸 수는 없습니다.

---

관련 문서:

- [macOS에서 Samba 공유에 파일을 쓸 수 없는 경우](../faq/macos_cannot_write_samba.md)
- [WinSCP로 공유 파일에 액세스하기](../tutorials/winscp_share_file.md)

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
