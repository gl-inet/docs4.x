# SSH로 라우터에 로그인하기 {#ssh-log-in-to-the-router}

Secure Shell(SSH)은 보안이 보장되지 않는 네트워크에서 네트워크 서비스를 안전하게 사용하기 위한 암호화 네트워크 프로토콜입니다. 가장 잘 알려진 활용 사례는 사용자가 컴퓨터 시스템에 원격으로 로그인하는 것입니다. 서버에 SSH로 접속하려면 기본 도구가 필요할 수 있습니다. 이 가이드에서는 GL.iNet 라우터에 SSH로 로그인하는 방법을 설명합니다.

---

## Windows 사용자 {#for-windows-user}

Windows에서는 Windows Cmd, PowerShell, Bitvise 또는 PuTTY를 사용하여 라우터 터미널에 액세스할 수 있습니다.

### Windows Cmd 사용하기 {#using-windows-cmd}

1. 명령 프롬프트 열기

    **Win** + **R**(Windows 키 + R 키)을 눌러 실행 창을 여세요. **cmd**를 입력하고 Enter를 누르세요.

    ![명령 프롬프트 실행](https://static.gl-inet.com/docs/router/en/4/tutorials/ssh_log_in_to_the_router/cmd_1.png){class="glboxshadow gl-60-desktop"}

    검은색 명령 프롬프트 창이 열립니다.

    ![명령 프롬프트 창](https://static.gl-inet.com/docs/router/en/4/tutorials/ssh_log_in_to_the_router/cmd_2.jpg){class="glboxshadow"}

2. 라우터에 로그인하기

    명령 프롬프트 창에 `ssh root@192.168.8.1`을 입력하고 Enter를 누르세요.

    ![명령 프롬프트에서 SSH 접속 명령 입력](https://static.gl-inet.com/docs/router/en/4/tutorials/ssh_log_in_to_the_router/cmd_ssh_root.jpg){class="glboxshadow"}

    **참고**: 192.168.8.1은 라우터의 기본 IP 주소입니다. 이전에 변경했다면 변경한 IP 주소를 사용하세요.

    다음으로 라우터의 관리자 비밀번호를 입력하고 Enter를 누르세요. **보안을 위해 비밀번호는 화면에 표시되지 않습니다**.

    ![명령 프롬프트에서 비밀번호 입력](https://static.gl-inet.com/docs/router/en/4/tutorials/ssh_log_in_to_the_router/cmd_psw.jpg){class="glboxshadow"}

    비밀번호가 올바르면 라우터에 로그인됩니다.

    ![명령 프롬프트에서 로그인 완료](https://static.gl-inet.com/docs/router/en/4/tutorials/ssh_log_in_to_the_router/cmd_login.png){class="glboxshadow"}

??? "문제 해결"

    1. **Error: Connection timed out**
    
        기기(예: 노트북)가 라우터에 연결되어 있는지 확인하세요. 라우터의 Wi-Fi 또는 LAN 포트에 다시 연결한 후 다시 시도하세요.

    2. **Error: Permission denied**

        올바른 관리자 비밀번호를 입력했는지 확인하세요. 비밀번호를 잊었다면 RESET 버튼을 10초 동안 눌러 라우터를 초기화하세요.

### PowerShell 사용하기 {#using-powershell}

1. Windows PowerShell 열기

    작업 표시줄의 검색 아이콘을 클릭하고 **PowerShell**을 입력한 다음 **Windows PowerShell**을 선택하여 **관리자 권한으로 실행**하세요.

    ![PowerShell을 관리자 권한으로 실행](https://static.gl-inet.com/docs/router/en/4/tutorials/ssh_log_in_to_the_router/run_as_administrator.png){class="glboxshadow gl-90-desktop"}

2. 라우터에 로그인하기

    PowerShell 창에 `ssh root@192.168.8.1`을 입력하고 Enter를 누르세요.

    ![PowerShell에서 SSH 접속 명령 입력](https://static.gl-inet.com/docs/router/en/4/tutorials/ssh_log_in_to_the_router/powershell_ssh_root.jpg){class="glboxshadow gl-90-desktop"}

    **참고**: 192.168.8.1은 라우터의 기본 IP 주소입니다. 이전에 변경했다면 변경한 IP 주소를 사용하세요.

    시스템에서 연결 확인을 요청합니다. `yes`를 입력하고 Enter를 누르세요.

    ![PowerShell에서 연결 확인](https://static.gl-inet.com/docs/router/en/4/tutorials/ssh_log_in_to_the_router/powershell_confirm.png){class="glboxshadow gl-90-desktop"}

    라우터의 관리자 비밀번호를 입력하라는 메시지가 표시됩니다. 올바른 관리자 비밀번호를 입력하고 Enter를 누르세요. **보안을 위해 비밀번호는 화면에 표시되지 않습니다**.
    
    ![PowerShell에서 비밀번호 입력](https://static.gl-inet.com/docs/router/en/4/tutorials/ssh_log_in_to_the_router/powershell_psw.png){class="glboxshadow gl-90-desktop"}
    
    그러면 라우터 터미널에 로그인됩니다.

    ![PowerShell에서 로그인 완료](https://static.gl-inet.com/docs/router/en/4/tutorials/ssh_log_in_to_the_router/powershell_login.png){class="glboxshadow gl-90-desktop"}

??? "문제 해결"

    1. **WARNING: REMOTE HOST IDENTIFICATION HAS CHANGED!** / **Host key verification failed**

        라우터의 보안 키가 변경되었거나(예: 공장 초기화 또는 펌웨어 업데이트 후), 이전에 다른 라우터에 연결한 적이 있어 호스트 키 확인에 실패하면 이 오류가 발생합니다.

        ![호스트 키 경고](https://static.gl-inet.com/docs/router/en/4/tutorials/ssh_log_in_to_the_router/powershell_warning.jpg){class="glboxshadow gl-90-desktop"}

        해결하려면 파일 탐색기를 열고 `C:\Users\Administrator\.ssh`로 이동하여 **known_hosts** 파일을 찾으세요.

        ![known_hosts 파일](https://static.gl-inet.com/docs/router/en/4/tutorials/ssh_log_in_to_the_router/known_hosts.png){class="glboxshadow gl-90-desktop"}

        known_hosts 파일을 두 번 클릭하고 메모장으로 여세요.

        ![메모장으로 열기](https://static.gl-inet.com/docs/router/en/4/tutorials/ssh_log_in_to_the_router/open_notepad.png){class="glboxshadow"}

        라우터의 IP 주소(예: 192.168.8.1)에 해당하는 항목만 삭제하고 파일을 저장하세요. 파일 탐색기를 닫으세요.

        ![라우터의 known_hosts 항목 삭제](https://static.gl-inet.com/docs/router/en/4/tutorials/ssh_log_in_to_the_router/delete_known_hosts.png){class="glboxshadow gl-90-desktop"}

        PowerShell로 돌아가 `ssh root@192.168.8.1` 명령으로 라우터에 다시 연결하세요. 연결 확인 메시지가 표시되면 `yes`를 입력하고 Enter를 누른 다음 라우터의 로그인 비밀번호를 입력하세요. 그러면 라우터 터미널에 로그인됩니다.

    2. **라우터의 SSH 포트를 변경했다면 어떻게 해야 하나요?**
    
        라우터의 SSH 포트를 변경했다면 ssh 명령을 사용할 때 "-p" 매개변수로 포트를 지정하세요. 예:
        
        ``ssh -p [new port number] [username]@[router IP address]``

### Bitvise 사용하기 {#using-bitvise}

다음 동영상을 보고 Bitvise로 라우터에 로그인하세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/7yVd5UkKJ74" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

### PuTTY 사용하기 {#using-putty}

1. PuTTY 다운로드

    [여기](https://www.chiark.greenend.org.uk/~sgtatham/putty/latest.html){target="blank"}에서 최신 버전의 PuTTY를 다운로드하세요.

2. PuTTY 설치

    ![PuTTY 설치 1](https://static.gl-inet.com/docs/router/en/4/tutorials/ssh_log_in_to_the_router/putty_install_1.png){class="glboxshadow"}

    ![PuTTY 설치 2](https://static.gl-inet.com/docs/router/en/4/tutorials/ssh_log_in_to_the_router/putty_install_2.png){class="glboxshadow"}

    ![PuTTY 설치 3](https://static.gl-inet.com/docs/router/en/4/tutorials/ssh_log_in_to_the_router/putty_install_3.png){class="glboxshadow"}

    ![PuTTY 설치 4](https://static.gl-inet.com/docs/router/en/4/tutorials/ssh_log_in_to_the_router/putty_install_4.png){class="glboxshadow"}

3. PuTTY 실행

    시작 메뉴에서 **PuTTY**를 클릭하세요.

    ![PuTTY 실행](https://static.gl-inet.com/docs/router/en/4/tutorials/ssh_log_in_to_the_router/launch_putty.png){class="glboxshadow"}

    다음과 같은 설정 창이 표시됩니다.

    ![PuTTY 설정 창](https://static.gl-inet.com/docs/router/en/4/tutorials/ssh_log_in_to_the_router/setup_putty_1.png){class="glboxshadow"}

    Host Name (or IP address)에 `192.168.8.1`을 입력하고, Port는 기본값인 `22`로 유지하고, 연결 유형은 `SSH`로 선택하세요.

    Saved Sessions에 `Your Session`을 입력하고 `Save`를 클릭하여 설정을 저장하세요.

    그런 다음 하단의 `Open`을 클릭하세요.

    ![PuTTY 연결 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/ssh_log_in_to_the_router/setup_putty_2.png){class="glboxshadow"}

    아래와 같은 보안 경고가 나타나면 `Yes`를 클릭하세요.

    ![PuTTY 보안 경고](https://static.gl-inet.com/docs/router/en/4/tutorials/ssh_log_in_to_the_router/setup_putty_3.png){class="glboxshadow"}

    login as: `root`

    그런 다음 관리자 비밀번호를 입력하세요. **보안을 위해 비밀번호는 화면에 표시되지 않습니다**.

    ![SSH 로그인 완료](https://static.gl-inet.com/docs/router/en/4/tutorials/ssh_log_in_to_the_router/ar750s_ssh_successfully.jpg){class="glboxshadow"}

    위와 같은 화면이 표시되면 라우터에 SSH로 로그인한 것입니다.

---

## Linux/Mac 사용자 {#for-linuxmac-user}

Linux와 Mac OS에서의 절차는 대체로 동일합니다. 아래에서는 Ubuntu를 예로 설명합니다.

### Ubuntu 사용하기 {#using-ubuntu}

1. 터미널 실행

    Ubuntu를 실행하세요. 터미널 아이콘을 두 번 클릭하여 터미널을 여세요.
    
    ![Ubuntu 실행](https://static.gl-inet.com/docs/router/en/4/tutorials/ssh_log_in_to_the_router/ubuntu_login.png){class="glboxshadow"}

2. 라우터에 로그인하기

    SSH 로그인 명령을 입력하세요: `ssh root@192.168.8.1`

    ![Ubuntu에서 SSH 접속 명령 입력](https://static.gl-inet.com/docs/router/en/4/tutorials/ssh_log_in_to_the_router/ubuntu_sshin_router_1.png){class="glboxshadow"}

    시스템에서 연결 확인을 요청합니다. "yes"를 입력하고 Enter를 누르세요.

    ![Ubuntu에서 연결 확인](https://static.gl-inet.com/docs/router/en/4/tutorials/ssh_log_in_to_the_router/ubuntu_sshin_router_2.png){class="glboxshadow"}

    그런 다음 라우터의 관리자 비밀번호를 입력하세요. **보안을 위해 비밀번호는 화면에 표시되지 않습니다**.

    ![Ubuntu에서 비밀번호 입력 및 로그인](https://static.gl-inet.com/docs/router/en/4/tutorials/ssh_log_in_to_the_router/ubuntu_sshin_router_3.png){class="glboxshadow"}

    위와 같은 화면이 표시되면 라우터에 로그인한 것입니다.

??? "문제 해결"

    1. **WARNING: REMOTE HOST IDENTIFICATION HAS CHANGED!** / **Host key verification failed**

        라우터의 보안 키가 변경되었거나(예: 공장 초기화 또는 펌웨어 업데이트 후), 이전에 다른 라우터에 연결한 적이 있어 호스트 키 확인에 실패하면 이 오류가 발생합니다.

        ![호스트 키 삭제 명령](https://static.gl-inet.com/docs/router/en/4/tutorials/ssh_log_in_to_the_router/remove_ssh_keygen.png){class="glboxshadow gl-90-desktop"}

        이 경우 위의 빨간색 상자에 있는 명령을 실행하세요. 터미널에 표시된 명령을 정확히 복사하세요.

        `ssh-keygen -f ~/.ssh/known_hosts -R "192.168.8.1"`

        ![호스트 키 삭제 완료](https://static.gl-inet.com/docs/router/en/4/tutorials/ssh_log_in_to_the_router/removed_host_keygen.png){class="glboxshadow gl-90-desktop"}

        그런 다음 다시 연결해 보세요.

    2. **Unable to negotiate with 10.0.0.1 port 22: no matching host key type found. Their offer: ssh-rsa**
    
        연결할 때 이 오류가 발생할 수 있습니다. 이 오류는 Openssh 패키지 버전 8.8부터 적용된 변경 사항으로 인해 발생합니다. 해결하려면 텍스트 편집기(예: Nano 또는 Vim)로 **~/.ssh/config** 파일을 열고 다음 줄을 추가하세요.

            host 192.168.8.1
                HostkeyAlgorithms +ssh-rsa
                PubkeyAcceptedAlgorithms +ssh-rsa

        호스트 IP가 기본값이 아니라면 반드시 해당 IP로 변경하세요.

        이 문제에 대한 자세한 논의는 [여기](https://forum.gl-inet.com/t/can-no-longer-ssh-into-router-no-matching-host-key-type-found-their-offer-ssh-rsa/20915){target="_blank"}를 참고하세요.

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
