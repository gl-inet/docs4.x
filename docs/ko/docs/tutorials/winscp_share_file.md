# WinSCP로 공유 파일에 액세스하기 {#use-winscp-to-access-your-share-files}

**GL-Routers**의 파일 공유 기능을 통해 **WinSCP**로 공유 파일에 액세스할 수 있습니다.

네트워크 스토리지 탭에서 **WebDAV** 링크를 설정하세요. 자세한 설정 방법은 [WebDAV 설정](../interface_guide/network_storage.md#set-up-webdav)을 참고하세요.

## WinSCP에서 링크 설정하기 {#setup-links-in-winscp}

WebDAV를 설정한 후 네트워크 스토리지의 **Share Folders** 페이지로 돌아가세요.

![WebDAV 공유 폴더](https://static.gl-inet.com/docs/router/en/4/tutorials/network_storage/webdav_client/webdav1.png){class="glboxshadow gl-80-desktop"}

**"..."** 아이콘을 마우스 오른쪽 버튼으로 클릭하고 HTTPS 링크를 복사하세요.

![WebDAV HTTPS 링크 복사](https://static.gl-inet.com/docs/router/en/4/tutorials/network_storage/webdav_client/webdav2.png){class="glboxshadow"}

WinSCP를 실행하고 WebDAV와 TLS/SSL 암호화를 선택하세요. 그런 다음 **Host name**에 링크를 붙여 넣으면 포트 번호가 자동으로 6008로 변경됩니다.

![WinSCP에서 WebDAV 연결 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/network_storage/webdav_client/webdav3.png){class="glboxshadow"}

사용자 이름과 비밀번호를 입력한 다음 save와 login을 클릭하면 공유 폴더가 열립니다.

![WinSCP에서 공유 폴더 열기](https://static.gl-inet.com/docs/router/en/4/tutorials/network_storage/webdav_client/webdav4.png){class="glboxshadow"}

---

관련 문서:

- [네트워크 스토리지](../interface_guide/network_storage.md)

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
