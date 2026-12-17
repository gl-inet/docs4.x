# WinSCP로 GL.iNet 라우터의 파일 수정하기 {#how-to-use-winscp-to-modify-files-on-glinet-routers}

WinSCP는 라우터의 파일이나 디렉터리를 손쉽게 편집, 복사, 다운로드할 수 있는 도구입니다. FTP, SCP, SFTP, WebDAV 또는 S3 파일 전송 프로토콜을 사용하여 로컬 컴퓨터와 라우터 간에 파일을 복사할 수 있습니다. Windows 운영 체제에서 사용할 수 있습니다.

---

1. [여기](https://winscp.net/eng/download.php){target="_blank"}에서 WinSCP를 다운로드하고 Windows에 설치하세요.

2. 라우터에 연결한 다음 WinSCP를 실행하세요.

    ![WinSCP 로그인](https://static.gl-inet.com/docs/router/en/4/tutorials/winscp/login.png){class="glboxshadow"}

    * File protocol: 프로토콜로 `SCP`를 선택하세요.
    * Host name: 라우터의 IP 주소를 입력하세요. 라우터의 IP 주소를 변경하지 않았다면 `192.168.8.1`입니다.
    * Port number: `22`
    * Username & Password: 사용자 이름으로 `root`를 입력하고 비밀번호를 입력하세요.

    그런 다음 `Login` 버튼을 클릭하세요.

3. 로그인하면 라우터를 완전히 제어할 수 있습니다.

    라우터의 파일/디렉터리를 선택, 보기, 편집하거나 라우터와 파일/디렉터리를 주고받을 수 있습니다.

    ![WinSCP 패널](https://static.gl-inet.com/docs/router/en/4/tutorials/winscp/winscp_panel_marked.png){class="glboxshadow"}

    예를 들어 방화벽 설정을 편집하려면 /etc/config로 이동하여 firewall 파일을 찾은 다음 마우스 오른쪽 버튼으로 클릭하고 **Edit**를 선택하세요.

    ![WinSCP에서 파일 편집 선택](https://static.gl-inet.com/docs/router/en/4/tutorials/winscp/edit_1.png){class="glboxshadow"}

    이제 파일 내용을 자유롭게 편집할 수 있습니다. 설정이 잘못되지 않도록 주의하세요.

    ![WinSCP에서 파일 내용 편집](https://static.gl-inet.com/docs/router/en/4/tutorials/winscp/edit_2.png){class="glboxshadow"}

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
