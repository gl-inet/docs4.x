# macOS에서 Samba 공유에 파일을 쓸 수 없는 경우 {#macos-cannot-write-to-a-samba-share}

exFAT으로 포맷된 저장 장치를 Samba 공유에 사용하는 경우, 일부 macOS 기기에서 공유에 파일을 쓰려고 할 때 다음 오류 중 하나가 발생할 수 있습니다.

- "The operation can't be completed because an unexpected error occurred (error code 100093)."

    ![오류 코드 100093](https://static.gl-inet.com/docs/router/en/4/faq/macos_cannot_write_samba/macopyerror.jpg){class="glboxshadow"}

- "The operation can't be completed because an unexpected error occurred (error code -50)."

    ![오류 코드 -50](https://static.gl-inet.com/docs/router/en/4/faq/macos_cannot_write_samba/error-code-50.jpg){class="glboxshadow"}

다음 방법으로 문제 해결을 시도하세요.

1. **Samba 공유 권한을 확인하세요.**

    Samba 공유에 쓰기 권한이 설정되어 있는지 확인하세요. 라우터의 웹 관리 패널에 로그인하고, 사용자 계정에 대해 공유 폴더의 "Read/Write" 권한이 활성화되어 있는지 확인하세요.

2. **`cp -X file-name` 명령으로 파일을 복사하세요.**

    Finder는 파일 전송 중 확장 속성(예: 리소스 포크, 메타데이터)을 자동으로 추가하며, 이로 인해 Samba의 exFAT 저장 장치 처리와 충돌이 발생할 수 있습니다. **cp -X file-name** 명령으로 파일을 복사해 보세요.

    ![명령으로 파일 복사](https://static.gl-inet.com/docs/router/en/4/faq/macos_cannot_write_samba/macopyfile.png){class="glboxshadow"}

    또는 **cp -rX folder-name** 명령으로 폴더를 복사하세요.

    ![명령으로 폴더 복사](https://static.gl-inet.com/docs/router/en/4/faq/macos_cannot_write_samba/macopyfolder.png){class="glboxshadow"}

3. **Mac을 재시동하세요.**

    Apple 메뉴를 클릭한 다음 Restart를 클릭하세요. 문제가 지속되면 시스템을 종료하고 모든 외부 장치를 분리한 후 30초 동안 기다렸다가 다시 시동하세요.

4. **파일 이름을 변경하세요.**

    파일을 마우스 오른쪽 버튼으로 클릭하고 Rename을 클릭하세요. 간단한 이름을 사용하고 !@#과 같은 특수 문자나 공백은 피하세요.

5. **저장 장치를 다시 연결하세요.**

    USB 드라이브와 같은 외장 드라이브를 사용하는 경우, 먼저 꺼내기를 수행한 후 연결을 분리하고 10초 동안 기다렸다가 다시 연결하세요. 다른 USB 포트를 사용해 볼 수도 있습니다.

6. **First Aid로 디스크 오류를 복구하세요.**

    디스크 데이터가 손상되면 쓰기에 실패할 수 있습니다. macOS의 Disk Utility를 사용하여 문제를 해결할 수 있습니다.
    
    1. Finder -> Applications -> Utilities -> Disk Utility를 여세요.
    2. 왼쪽 사이드바에서 드라이브/저장 장치(로컬 또는 외장)를 선택하세요.
    3. First Aid -> Run을 클릭하세요. 작업이 완료될 때까지 기다리세요.

7. **파일 시스템을 변경하거나 드라이브를 포맷하세요.**

    exFAT으로 포맷된 드라이브를 사용하는 경우, macOS에서 Samba와의 호환성 문제가 발생할 수 있습니다. 다음 방법을 시도할 수 있습니다.
    
    - **FAT32로 포맷** (외장 드라이브용, 플랫폼 간 호환성)
    
        1. 먼저 드라이브의 데이터를 백업하세요(포맷하면 모든 파일이 삭제됩니다).
        2. Disk Utility를 여세요 -> 드라이브를 선택하세요 -> Erase를 클릭하세요.
        3. 포맷으로 "MS-DOS (FAT)" (FAT32)를 선택하세요 -> Erase를 클릭하세요.

    - **ext4로 포맷**
    
        !!! Note
        
            ext4는 주로 Linux 시스템에서 지원됩니다. ext4로 포맷하면 저장 장치가 Windows 운영 체제와 호환되지 않을 수 있으며, Windows 기기에서 드라이브를 인식하지 못하거나 드라이브에 파일을 쓰지 못하는 등의 문제가 발생할 수 있습니다.
        
        1. 포맷하면 드라이브의 데이터가 모두 삭제되므로 먼저 모든 데이터를 백업하세요.
        2. Linux 시스템이나 타사 도구를 사용하여 드라이브를 ext4로 포맷하세요.

8. **macOS를 업데이트하고 캐시를 지우세요.**

    오래된 소프트웨어나 손상된 캐시로 인해 충돌이 발생할 수 있습니다. System Settings -> General -> Software Update로 이동하여 최신 버전을 설치하고 시스템 캐시를 지우세요.

---

관련 문서:

- [네트워크 스토리지](../interface_guide/network_storage.md)

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
