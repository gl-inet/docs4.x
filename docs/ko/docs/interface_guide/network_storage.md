# 네트워크 스토리지 {#network-storage}

## 소개 {#introduction}

네트워크 스토리지를 사용하면 USB 드라이브나 SD 카드를 라우터에 연결하여 여러 기기 간에 무선으로 파일을 공유할 수 있습니다. 라우터는 저장 장치를 공유 네트워크 드라이브로 만들어 Wi-Fi에 연결된 모든 기기에서 액세스할 수 있도록 합니다.

일부 GL.iNet 모델에는 MicroSD(TF) 카드 슬롯이 있으며, 일부 모델에는 USB 플래시 드라이브와 휴대용 외장 하드 드라이브를 지원하는 USB 포트가 있습니다. 이러한 저장 장치에 Samba, WebDAV, DLNA를 설정할 수 있으며, NTFS, FAT32, EXT4 등의 일반적인 형식을 지원합니다.

!!! Note

    1. USB 하드 드라이브는 전력 소비가 높습니다. 외부 전원 공급 장치와 함께 사용하세요. 그렇지 않으면 오작동할 수 있습니다.

    2. 일부 모델은 USB 포트나 MicroSD 슬롯이 있지만 저장 공간이 제한되어 네트워크 스토리지를 지원하지 않습니다.

    3. 웹 관리 패널에서는 공유 폴더만 관리할 수 있습니다. 저장 장치의 파일을 관리하려면 [모바일 앱](https://www.gl-inet.com/app/#download-app-glinet){target="_blank"}을 사용하세요.

## 지원 모델 {#supported-models}

일반적으로 USB 포트나 MicroSD(TF) 슬롯이 있는 모델은 네트워크 스토리지(파일 공유)를 지원합니다.

플래시 저장 공간이 32MB 이하인 기기에서는 아직 네트워크 스토리지를 지원하지 않습니다.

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

TF 카드를 사용하려면 먼저 라우터의 전원을 끄고 TF 카드를 삽입한 다음 라우터의 전원을 켜야 합니다.

USB 드라이브는 USB 포트에 바로 연결할 수 있습니다. 휴대용 외장 하드 드라이브에 별도 전원 공급 장치가 있는 경우 전원을 연결하세요.

라우터의 웹 관리 패널에 로그인하고 **APPLICATIONS** -> **Network Storage**로 이동하세요.

![네트워크 스토리지](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/network_storage_init.png){class="glboxshadow"}

저장 장치를 연결하세요. 장치가 감지되면 페이지가 아래와 같이 표시됩니다.

![네트워크 스토리지, 디스크 감지됨](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/disk_found.png){class="glboxshadow"}

## Samba 설정 {#set-up-samba}

1. **Enable Samba**를 켜고 **Apply**를 클릭하세요.

    ![Samba 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba1.png){class="glboxshadow"}

    * Allow Access Samba from WAN: 상위 네트워크의 기기에서 Samba 서비스에 액세스하도록 하려면 활성화하세요.

2. **Quick Setup Share**를 클릭하여 공유 링크를 설정하세요.

    ![Samba 빠른 공유 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba2.png){class="glboxshadow"}

3. 사용자를 추가하고 **Next**를 클릭하세요. 이미 계정이 있으면 이 단계는 건너뜁니다.

    ![Samba 사용자 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba3.png){class="glboxshadow"}

4. 삼각형 아이콘을 클릭하여 모든 폴더를 표시하세요. 공유할 폴더를 선택한 다음 **Next**를 클릭하세요. 전체 디스크를 공유하려면 디스크 이름(예: disk1_part1)을 클릭하세요.

    ![Samba 공유 폴더 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba4.png){class="glboxshadow"}

5. 공유 폴더를 설정하세요.

    이전 단계에서 생성한 사용자는 기본적으로 **Read-Only User**에 추가됩니다. 이 사용자가 파일을 쓰거나 삭제할 수 있도록 하려면 Read-Only User에서 제거하고 **Read-Write User**에 추가한 다음 **Apply**를 클릭하세요.

    보안상의 이유로 **Anonymous Access**를 활성화하지 않는 것이 좋습니다.

    ![Samba 공유 폴더 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba5.png){class="glboxshadow"}

6. 폴더 액세스 링크를 확인하세요.

    페이지에 Windows 및 유닉스 계열 운영 체제용 링크가 표시됩니다. 유닉스 계열 시스템에는 Android, iOS, macOS, Ubuntu 등이 포함됩니다.

    이제 이 링크를 통해 Samba 서비스로 공유 폴더에 액세스할 수 있습니다. 자세한 내용은 [여기](#samba-client)를 확인하세요.

    ![Samba 폴더 액세스 링크](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba6.png){class="glboxshadow"}

    **참고:** **Allow Access Samba from WAN**을 활성화하고 상위 네트워크에서 공유 폴더에 액세스하는 경우, 액세스 링크의 라우터 IP(기본값: 192.168.8.1)를 라우터의 WAN IP로 바꾸세요. WAN IP는 웹 관리 패널의 INTERNET 페이지에서 확인할 수 있습니다.

---

## WebDAV 설정 {#set-up-webdav}

1. **Enable WebDAV**를 켜고 **Apply**를 클릭하세요.

    ![WebDAV 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav1.png){class="glboxshadow"}

    * Allow Access WebDAV from WAN: 상위 네트워크의 기기에서 WebDAV 서비스에 액세스하도록 하려면 활성화하세요.

    * WebDAV Protocol: **HTTP**는 암호화되지 않으므로 위험을 감수하고 사용해야 합니다. **HTTPS**는 암호화되며 자체 서명 인증서를 사용합니다.

    * WebDAV Port: 충돌이 없다면 포트 번호를 변경할 필요가 없습니다. 권장 포트 번호 범위는 1024 - 65535입니다.

2. **Quick Setup Share**를 클릭하여 공유 링크를 설정하세요.

    ![WebDAV 빠른 공유 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav2.png){class="glboxshadow"}

3. 사용자를 추가하고 **Next**를 클릭하세요. 이미 계정이 있으면 이 단계는 건너뜁니다.

    ![WebDAV 사용자 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav3.png){class="glboxshadow"}

4. 삼각형 아이콘을 클릭하여 모든 폴더를 표시하세요. 공유할 폴더를 선택한 다음 **Next**를 클릭하세요. 전체 디스크를 공유하려면 디스크 이름(예: disk1_part1)을 클릭하세요.

    ![WebDAV 공유 폴더 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav4.png){class="glboxshadow"}

5. 공유 폴더를 설정하세요.

    이전 단계에서 생성한 사용자는 기본적으로 **Read-Only User**에 추가됩니다. 이 사용자가 파일을 쓰거나 삭제할 수 있도록 하려면 Read-Only User에서 제거하고 **Read-Write User**에 추가한 다음 **Apply**를 클릭하세요.

    보안상의 이유로 **Anonymous Access**를 활성화하지 않는 것이 좋습니다.

    ![WebDAV 공유 폴더 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav5.png){class="glboxshadow"}

6. 폴더 액세스 링크를 확인하세요.

    페이지에 Windows 및 유닉스 계열 운영 체제용 링크가 표시됩니다. 유닉스 계열 시스템에는 Android, iOS, macOS, Ubuntu 등이 포함됩니다.

    이제 이 링크를 통해 WebDAV 서비스로 공유 폴더에 액세스할 수 있습니다. 자세한 내용은 [여기](#webdav-client)를 확인하세요.

    ![WebDAV 폴더 액세스 링크](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav6.png){class="glboxshadow"}

    **참고:** **Allow Access WebDAV from WAN**을 활성화하고 상위 네트워크에서 공유 폴더에 액세스하는 경우, 액세스 링크의 라우터 IP(기본값: 192.168.8.1)를 라우터의 WAN IP로 바꾸세요. WAN IP는 웹 관리 패널의 INTERNET 페이지에서 확인할 수 있습니다.

---

## DLNA 설정 {#set-up-dlna}

1. **Enable DLNA**를 켜고 **Apply**를 클릭하세요.

    ![DLNA 활성화](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/dlna1.png){class="glboxshadow"}

2. 필요한 경우 오른쪽의 Share Path를 수정하세요.

    ![DLNA 공유 경로](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/dlna2.png){class="glboxshadow"}

3. 스마트 TV를 라우터에 연결하면 DLNA 서버를 자동으로 찾습니다.

---

## Samba 클라이언트 {#samba-client}

=== "Windows"

    다음은 Windows 11을 예로 든 설명이며, Windows 10에도 적용됩니다.

    파일 탐색기를 열고 왼쪽 창의 **This PC**를 마우스 오른쪽 버튼으로 클릭하세요. 표시되는 컨텍스트 메뉴에서 **Show more options** -> **Add a network location**을 선택하세요.

    ![Windows 11 네트워크 위치 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location.png){class="glboxshadow"}

    **Choose a custom network location**을 클릭한 다음 **Next**를 클릭하세요.

    ![Windows 11 네트워크 위치 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_2.png){class="glboxshadow"}

    Samba 액세스 링크를 입력한 다음 **Next**를 클릭하세요.

    ![Windows 11 네트워크 위치 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_3.png){class="glboxshadow"}

    이 위치의 이름을 지정하고 **Next**를 클릭하세요.

    ![Windows 11 네트워크 위치 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_4.png){class="glboxshadow"}

    **Finish**를 클릭하세요.

    ![Windows 11 네트워크 위치 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_5.png){class="glboxshadow"}

    사용자 이름과 비밀번호가 필요한 경우 자격 증명을 입력하라는 메시지가 표시됩니다. 입력한 다음 **OK**를 클릭하세요.

    ![Windows 11 네트워크 위치 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_6.png){class="glboxshadow"}

=== "macOS"

    Finder를 통해 Samba에 액세스할 수 있습니다.

    Finder를 열고 메뉴에서 Go -> Connect to Server를 클릭하세요. Samba 액세스 링크를 복사하여 붙여 넣으세요.

    ![네트워크 스토리지, macOS Finder에서 서버에 연결](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_connect_to_server.png){class="glboxshadow"}

    사용자 이름과 비밀번호를 입력하라는 메시지가 표시됩니다. 사용자 이름은 **Shared Folder Settings**를 설정할 때 지정한 이름입니다.

    익명 액세스를 설정했다면 아래 이미지에서 **Guest**를 선택하세요.

    ![네트워크 스토리지, macOS Finder 서버 연결 사용자 이름과 비밀번호](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_username_password.png){class="glboxshadow"}

    **Continue**를 클릭하면 Finder의 사이드바에 Samba가 표시됩니다.

    ![네트워크 스토리지, macOS Finder Samba 연결됨](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_samba_connected.png){class="glboxshadow"}

=== "Android"

    Samba를 지원하는 Android 앱은 여러 가지가 있으며, 여기서는 [Cx File Explorer](https://play.google.com/store/apps/details?id=com.cxinventor.file.explorer&hl=en&gl=US){target="_blank"}를 예로 설명합니다.

    홈 화면에서 **NETWORK**를 클릭하세요.

    ![Cx File Explorer 홈 화면](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_home.png){class="glboxshadow" width="400"}

    **New Location**을 클릭하세요.

    ![Cx File Explorer 새 위치](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_new_location.png){class="glboxshadow" width="400"}

    **SMB**를 클릭하세요.

    ![Cx File Explorer SMB 서비스 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_remote.png){class="glboxshadow" width="350"}

    **Host**, **Username**, **Password**를 입력하세요. **Anonymous Access**를 사용하는 경우 **Anonymous**를 선택하세요.

    ![Cx File Explorer SMB 연결 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_smb.png){class="glboxshadow" width="350"}

=== "iOS"

    iOS의 [Files](https://apps.apple.com/us/app/files/id1232058109){target="_blank"} 앱은 Samba를 지원합니다. [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"}와 같은 다른 앱을 사용할 수도 있습니다.

    다음은 **Files** 앱과 **Documents** 앱을 사용하여 Samba에 연결하는 방법을 각각 설명합니다.

    - [Files](https://apps.apple.com/us/app/files/id1232058109){target="_blank"} 앱으로 Samba 서버에 연결하는 방법입니다.

        **Files** 앱을 여세요. 기본적으로 설치되어 있으므로 홈 화면에서 찾을 수 있습니다. 현재 **Files**는 삭제할 수 있는 앱이므로 표시되지 않으면 App Store에서 다시 설치해야 할 수 있습니다.

        ![iPhone에서 Files 검색](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios15-iphone-12-pro-home-screen-search-files.jpg){class="glboxshadow" width="300"}

        화면 하단의 **Browse** 탭에 있는지 확인하세요. 오른쪽 상단의 "…"(점 세 개) 아이콘을 탭하여 앱의 컨텍스트 메뉴를 표시하세요.

        ![iOS Files SMB 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_1.png){class="glboxshadow" width="560"}

        메뉴 상단 부근의 **Connect to Server** 옵션을 탭하세요. 다음 화면에서 서버의 연결 URL을 입력하세요. URL은 [공유 링크](#set-up-samba)에서 확인할 수 있습니다. 계속하려면 오른쪽 상단의 **Next** 버튼을 탭하세요.

        ![iOS Files SMB 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_2.png){class="glboxshadow" width="560"}

        다음 화면에서는 보호된 네트워크 공유에 연결할 때 필요한 인증 자격 증명을 입력할 수 있습니다. **Registered User**를 탭하고 **Name** 및 **Password** 필드에 Samba 사용자 이름과 비밀번호를 입력하세요. **Anonymous Access**를 활성화했다면 대신 "Guest"를 탭할 수 있습니다.

        ![iOS Files SMB 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_3.png){class="glboxshadow" width="560"}

        오른쪽 상단의 **Next** 버튼을 눌러 연결을 완료하세요. iOS 기기가 서버에 연결되고 사용 가능한 공유 목록이 표시됩니다.

        ![iOS Files SMB 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_4.png){class="glboxshadow" width="560"}

        Samba 공유는 메뉴 하단의 **Shared** 제목 아래에 나열됩니다.

        ![iOS Files SMB 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_5.png){class="glboxshadow" width="560"}

    - [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"} 앱으로 Samba 서버에 연결하는 방법입니다.

        오른쪽 하단의 더하기 버튼을 클릭하세요.

        ![Documents Samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_1.png){class="glboxshadow" width="560"}

        **Add Connection**을 클릭하세요.

        ![Documents Samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_2.png){class="glboxshadow" width="560"}

        **Windows SMB**를 클릭하세요.

        ![Documents Samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_3.png){class="glboxshadow" width="560"}

        **Title**은 이 연결의 이름입니다. **URL**은 액세스 링크입니다. **Login**은 사용자 이름입니다. 익명 액세스를 사용하는 경우 **Login**과 **Password**를 비워 두세요.

        **Done** 버튼을 클릭하여 설정을 완료하세요.

        ![Documents Samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/documents_4_samba.png){class="glboxshadow" width="560"}

## WebDAV 클라이언트 {#webdav-client}

=== "Windows"

    WebDAV를 지원하는 소프트웨어는 여러 가지가 있으며, [RaiDrive](https://www.raidrive.com/){target="_blank"}, [Cyberduck](https://cyberduck.io/download/){target="_blank"}, [WinSCP](https://winscp.net/eng/index.php){target="_blank"} 등이 있습니다.

    여기서는 RaiDrive를 예로 설명합니다.

    상단의 **Add** 버튼을 클릭하세요.

    ![RaiDrive WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/raidrive_add.png){class="glboxshadow"}

    **Storage** 영역에서 **NAS** -> **WebDAV**를 클릭하세요.

    **Address** 영역에서 Address 옆의 체크박스를 선택하거나 해제하여 https/http를 전환하고 주소를 입력하세요.

    **Account** 영역에서 사용자 이름과 비밀번호를 입력하거나 **Anonymous**를 선택하세요.

    마지막으로 **Connect**를 클릭하면 파일 탐색기에 X 드라이브가 추가됩니다.

    ![RaiDrive WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/raidrive_new_drive_webdav.png){class="glboxshadow"}

=== "macOS"

    WebDAV를 지원하는 앱은 여러 가지가 있으며, [FE File Explorer](https://apps.apple.com/hk/app/fe-file-explorer/id1444382558?l=en&mt=12){target="_blank"}, [Cyberduck](https://cyberduck.io/download/){target="_blank"} 등이 있습니다.

    여기서는 FE File Explorer를 예로 설명합니다.

    상단의 **Add** 버튼을 클릭하세요.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_add.png){class="glboxshadow"}

    **WebDAV**를 선택하세요.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_webdav.png){class="glboxshadow"}

    연결 설정을 입력하세요. 익명 액세스를 사용하는 경우 **User Name**과 **Password**를 비워 두세요. 그런 다음 **Save & Connect**를 클릭하세요.

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_webdav_connection_setting.png){class="glboxshadow"}

    "The following secure server (null) uses an untrusted certificate. Trust this server?"라는 경고가 표시될 수 있습니다. 이는 라우터가 자체 서명 인증서를 사용하기 때문입니다. 이 서버를 신뢰하도록 선택하세요.

=== "Android"

    WebDAV를 지원하는 Android 앱은 여러 가지가 있으며, 여기서는 [Cx File Explorer](https://play.google.com/store/apps/details?id=com.cxinventor.file.explorer&hl=en&gl=US){target="_blank"}를 예로 설명합니다.

    **참고**: Cx File Explorer는 익명 액세스를 지원하지 않습니다.

    홈 화면에서 **NETWORK**를 클릭하세요.

    ![Cx File Explorer 홈 화면](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_home.png){class="glboxshadow" width="380"}

    **New Location**을 클릭하세요.

    ![Cx File Explorer 새 위치](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_new_location.png){class="glboxshadow" width="380"}

    **WebDAV**를 클릭하세요.

    ![Cx File Explorer WebDAV 서비스 선택](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_remote.png){class="glboxshadow" width="380"}

    **Host**, **Port**, **Username**, **Password**를 입력하세요.

    ![Cx File Explorer WebDAV 연결 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/cx_file_explorer_webdav.png){class="glboxshadow" width="380"}

=== "iOS"

    WebDAV를 지원하는 iOS 앱은 여러 가지가 있으며, 여기서는 [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"}를 예로 설명합니다.

    오른쪽 하단의 더하기 버튼을 클릭하세요.

    ![Documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_1.png){class="glboxshadow" width="380"}

    **Add Connection**을 클릭하세요.

    ![Documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_2.png){class="glboxshadow" width="380"}

    **WebDAV Server**를 클릭하세요.

    ![Documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_3.png){class="glboxshadow" width="380"}

    **Title**은 이 연결의 이름입니다. **URL**은 액세스 링크입니다. **Login**은 사용자 이름입니다.

    **Done** 버튼을 클릭하여 설정을 완료하세요.

    ![Documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_4_webdav.png){class="glboxshadow" width="380"}

## 모바일 앱 사용 {#using-mobile-app}

웹 관리 패널에서는 공유 폴더만 관리할 수 있습니다. 저장 장치의 파일을 관리하려면 [모바일 앱](https://www.gl-inet.com/app/#download-app-glinet){target="_blank"}을 사용하세요.

- **로컬 네트워크**를 통해 앱에 액세스하면 저장 장치와 용량이 표시되며 읽기/쓰기 액세스를 지원합니다.

- **클라우드**를 통해 앱에 액세스하면 저장 장치와 용량이 표시되지만 읽기/쓰기 액세스는 지원하지 않습니다.

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
