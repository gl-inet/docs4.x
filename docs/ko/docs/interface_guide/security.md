# 보안 {#security}

!!! note "펌웨어 변경 이력"

    **Security** 페이지는 펌웨어 v4.5에서 도입되었습니다.

    펌웨어 v4.5부터 v4.8까지 **Security** 페이지는 **SYSTEM** 아래에 있었으며, Admin Password, Access Control(펌웨어 v4.7 이하에서는 Local Access Control), Remote Access Control, Open Ports on Router의 네 섹션으로 구성되었습니다.

    펌웨어 v4.9부터 **SECURITY**는 최상위 메뉴 항목입니다. **Admin Password** 설정은 **SYSTEM** -> **Admin Password**에 있고, 나머지 세 섹션은 **SECURITY** -> **Admin Access**에 있습니다. 자세한 내용은 [관리자 비밀번호](./admin_password.md)와 [관리자 액세스](./admin_access.md)를 참고하세요.

펌웨어 v4.5부터 v4.8까지는 웹 관리 패널에서 **SYSTEM** -> **Security**로 이동하세요. 펌웨어 v4.9 이상은 [관리자 비밀번호](admin_password.md)와 [관리자 액세스](admin_access.md)를 참고하세요.

이 페이지에서는 무단 액세스로부터 네트워크와 라우터를 보호하기 위한 다양한 보안 설정을 구성할 수 있습니다.

## 관리자 비밀번호 {#admin-password}

여기에서 웹 관리 패널의 로그인 비밀번호를 변경할 수 있습니다.

![관리자 비밀번호 변경](https://static.gl-inet.com/docs/router/en/4/interface_guide/security/admin_password.jpg){class="glboxshadow"}

관리자 비밀번호는 다음 요구 사항을 충족해야 합니다.

- 최소 10자, 최대 63자여야 합니다.
- 영문자(대소문자 구분), 숫자 및 기호 `` ! @ # $ % ^ & * ( ) _ + - = , . > < | ? / \ [ ] { } : ; " ' ` ~ ``를 사용할 수 있습니다.
- 대문자, 소문자, 숫자, 기호 중 최소 두 종류를 포함해야 합니다.

## 액세스 제어 {#access-control}

액세스 제어는 라우터의 여러 관리 인터페이스에 대한 액세스를 관리합니다. 펌웨어 v4.7 이하에서는 Local Access Control이라고 합니다.

기본 포트에 대한 스캔 및 침입 시도를 방지하고 포트 충돌로 인한 네트워크 문제를 피할 수 있습니다.

**참고**: 펌웨어에서 포트 번호를 변경한 경우 관리 패널에 액세스하려면 올바른 포트 번호를 입력해야 합니다. 포트 번호를 잊어버린 경우 라우터를 초기화하여 기본 포트 번호로 되돌리세요.

![관리 인터페이스별 액세스 제어 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/security/access_control_4.8.png){class="glboxshadow"}

### 관리 패널 {#admin-panel}

- **HTTP Port**: 기본값은 80이며, 웹 관리 패널에 암호화되지 않은 HTTP로 액세스할 때 사용합니다.

- **HTTPS Port**: 기본값은 443이며, 웹 관리 패널에 보안 HTTPS로 액세스할 때 사용합니다.

- **Force HTTPS**: 활성화하면 웹 관리 패널에 액세스할 때 보안 HTTPS 연결을 사용하도록 강제합니다.

- **Auto-Logout Time**: 기본값은 5분이며, 보안을 위해 이 시간 동안 활동이 없는 관리자 세션을 자동으로 로그아웃합니다. 자동 로그아웃 시간은 1분에서 3시간 사이로 설정할 수 있습니다.

### LuCI {#luci}

> 참고: LuCI의 액세스 제어를 설정하기 전에 **Advanced Settings**에서 LuCI를 설치하세요.

- **HTTP Port**: 기본값은 8080이며, LuCI 인터페이스에 암호화되지 않은 HTTP로 액세스할 때 사용합니다.

- **HTTPS Port**: 기본값은 8443이며, LuCI 인터페이스에 보안 HTTPS로 액세스할 때 사용합니다.

- **Force HTTPS**: 활성화하면 LuCI 인터페이스에 액세스할 때 보안 HTTPS 연결을 사용하도록 강제합니다.

### SSH {#ssh}

- **Enable SSH**: 라우터에 대한 SSH 액세스를 허용할지 제어합니다. 기본적으로 활성화되어 있습니다.

- **SSH Port**: 기본값은 22이며, 라우터에 SSH로 액세스할 때 사용하는 포트입니다.

### 사용이 금지된 포트 {#prohibited-port}

예약된 포트(또는 브라우저나 네트워크 관례에 따라 특정 서비스용으로 예약된 포트)와 충돌하는 포트 번호를 지정하면 "This port is forbidden by the browser"라는 메시지가 표시됩니다.

![브라우저에서 사용을 금지한 HTTP 및 HTTPS 포트에 대한 경고](https://static.gl-inet.com/docs/router/en/4/interface_guide/security/http_https_port_forbidden.png){class="glboxshadow"}

??? "브라우저에서 사용이 금지된 포트 번호 목록"

    | 포트  | 설명                                     |
    | :-----| :--------------------------------------: |
    | 1     | tcpmux                                   |
    | 7     | echo                                     |
    | 9     | discard                                  |
    | 11    | systat                                   |
    | 13    | daytime                                  |
    | 15    | netstat                                  |
    | 17    | qotd                                     |
    | 19    | chargen                                  |
    | 20    | ftp data                                 |
    | 21    | ftp access                               |
    | 22    | ssh                                      |
    | 23    | telnet                                   |
    | 25    | smtp                                     |
    | 37    | time                                     |
    | 42    | name                                     |
    | 43    | nicname                                  |
    | 53    | domain                                   |
    | 69    | tftp                                     |
    | 77    | priv-rjs                                 |
    | 79    | finger                                   |
    | 87    | ttylink                                  |
    | 95    | supdup                                   |
    | 101   | hostriame                                |
    | 102   | iso-tsap                                 |
    | 103   | gppitnp                                  |
    | 104   | acr-nema                                 |
    | 109   | pop2                                     |
    | 110   | pop3                                     |
    | 111   | sunrpc                                   |
    | 113   | auth                                     |
    | 115   | sftp                                     |
    | 117   | uucp-path                                |
    | 119   | nntp                                     |
    | 123   | NTP                                      |
    | 135   | loc-srv /epmap                           |
    | 137   | netbios                                  |
    | 139   | netbios                                  |
    | 143   | imap2                                    |
    | 161   | snmp                                     |
    | 179   | BGP                                      |
    | 389   | ldap                                     |
    | 427   | SLP (Apple Filing Protocol에서도 사용)    |
    | 465   | smtp+ssl                                 |
    | 512   | print / exec                             |
    | 513   | login                                    |
    | 514   | shell                                    |
    | 515   | printer                                  |
    | 526   | tempo                                    |
    | 530   | courier                                  |
    | 531   | chat                                     |
    | 532   | netnews                                  |
    | 540   | uucp                                     |
    | 548   | AFP (Apple Filing Protocol)              |
    | 554   | rtsp                                     |
    | 556   | remotefs                                 |
    | 563   | nntp+ssl                                 |
    | 587   | smtp (rfc6409)                           |
    | 601   | syslog-conn (rfc3195)                    |
    | 636   | ldap+ssl                                 |
    | 989   | ftps-data                                |
    | 990   | ftps                                     |
    | 993   | ldap+ssl                                 |
    | 995   | pop3+ssl                                 |
    | 1719  | h323gatestat                             |
    | 1720  | h323hostcall                             |
    | 1723  | pptp                                     |
    | 2049  | nfs                                      |
    | 3659  | apple-sasl / PasswordServer              |
    | 4045  | lockd                                    |
    | 5060  | sip                                      |
    | 5061  | sips                                     |
    | 6000  | X11                                      |
    | 6566  | sane-port                                |
    | 6665  | 대체 IRC [Apple 추가 항목]               |
    | 6666  | 대체 IRC [Apple 추가 항목]               |
    | 6667  | 표준 IRC [Apple 추가 항목]               |
    | 6668  | 대체 IRC [Apple 추가 항목]               |
    | 6669  | 대체 IRC [Apple 추가 항목]               |
    | 6697  | IRC + TLS                                |
    | 10080 | Amanda                                   |

## 원격 액세스 제어 {#remote-access-control}

원격 액세스를 활성화한 후에는 액세스를 허용할 위치를 지정할 수 있습니다. 예를 들어 사무실에서만 집에 있는 기기에 원격으로 액세스하도록 설정하면 편의성은 줄어들지만 보안을 강화할 수 있습니다.

![원격 액세스 제어 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/security/security_remote_access_control.png){class="glboxshadow"}

- **Allow Ping from WAN**: 네트워크 문제가 발생했을 때 WAN 포트에서 오는 Ping을 허용하면 사용자나 네트워크 관리자가 라우터의 연결 상태를 확인하고 네트워크 지연 시간과 패킷 손실을 파악하는 데 도움이 됩니다.

- **HTTPS Remote Access**: HTTPS 프로토콜은 주로 웹 브라우저와 웹 서버 간 통신에 사용되며 안전한 데이터 전송을 제공합니다. 따라서 웹 브라우저를 통해 서버를 원격으로 관리하거나 웹 애플리케이션에 액세스해야 할 때 HTTPS 프로토콜을 사용하여 데이터 전송의 보안과 신뢰성을 확보할 수 있습니다.

- **SSH Remote Access**: SSH 프로토콜은 주로 원격 컴퓨터와 서버에 안전하게 액세스하여 관리하거나 파일을 전송하는 데 사용됩니다. 시스템 관리, 파일 전송 등의 작업을 위해 명령줄이나 스크립트로 서버에 원격 로그인해야 할 때 SSH 프로토콜을 사용하여 보안 터널을 설정하고 데이터 전송의 보안과 기밀성을 확보할 수 있습니다.

- **Allow Remote Access from Specific IPs**: 이 기능은 **Allow Ping from WAN**, **HTTPS Remote Access** 또는 **SSH Remote Access**와 함께 사용합니다. 여러 IP 주소를 지정하여 해당 IP 주소의 기기에서 라우터를 원격으로 관리할 수 있습니다.

![원격 액세스를 허용할 IP 주소 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/security/add_ip_address_1.png){class="glboxshadow"}

![원격 액세스를 허용할 IP 주소 입력](https://static.gl-inet.com/docs/router/en/4/interface_guide/security/add_ip_address_2.png){class="glboxshadow"}

---

## 라우터 포트 열기 {#open-ports-on-router}

웹 및 FTP와 같은 라우터 서비스에 외부에서 액세스할 수 있도록 하려면 라우터에서 해당 서비스의 포트를 열어야 합니다.

포트를 열려면 **Add**를 클릭하세요.

![라우터에서 열린 포트 목록](https://static.gl-inet.com/docs/router/en/4/interface_guide/security/open_ports_on_router.png){class="glboxshadow"}

![라우터에서 열 포트의 새 규칙 추가](https://static.gl-inet.com/docs/router/en/4/interface_guide/security/add_new_open_port.png){class="glboxshadow"}

- **Protocol:** `TCP/UDP`, `TCP`, `UDP` 중에서 프로토콜을 선택하세요.

- **Port:** 열려는 포트 번호를 입력하세요.

- **Description:** 이 규칙에 대한 설명을 추가하세요(선택 사항).

- **Enable:** 이 규칙을 활성화하거나 비활성화하도록 전환하세요.

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
