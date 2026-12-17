# Quectel 모듈 펌웨어 업그레이드 {#upgrade-quectel-module-firmware}

## 준비 사항 {#preparation}

1. 라우터가 인터넷에 접속할 수 있도록 설정되어 있는지 확인하세요.

2. Wi-Fi 또는 이더넷 케이블을 통해 컴퓨터나 노트북을 라우터에 연결하세요.

## 업그레이드 단계 {#upgrade-steps}

### GL-X3000/GL-XE3000의 경우 {#for-gl-x3000gl-xe3000}

**방법 1. GL.iNet GUI를 통한 업그레이드**

1. 이 튜토리얼 하단에서 해당 모듈 펌웨어를 다운로드하세요.

2. 라우터의 웹 관리 패널에 로그인하고 **SYSTEM** -> **Upgrade** -> **Modem Local Upgrade**로 이동한 다음 모듈 펌웨어(.zip 형식)를 업로드하세요.
    
    ![모뎀 로컬 업그레이드](https://static.gl-inet.com/docs/router/en/4/tutorials/upgrade_quectel_module_software/modem_local_upgrade.png){class="glboxshadow"}

**방법 2. SSH를 통한 업그레이드**

아래 명령은 RM520N 펌웨어 패키지를 예로 사용합니다.

**참고**: 이 명령을 실행하기 전에 [Quectel 모듈 펌웨어 다운로드](#quectel-module-firmware-download) 섹션에서 해당 모듈의 펌웨어를 찾으세요. 명령에 있는 예제 다운로드 URL, ZIP 파일 이름, 압축 해제된 펌웨어 폴더 경로를 설치하려는 펌웨어 패키지에 해당하는 값으로 바꾸세요.

1. SSH로 라우터에 로그인하세요. [이 링크](ssh_log_in_to_the_router.md)를 참조하세요.

2. 아래 명령을 입력하여 모듈 펌웨어를 다운로드하세요.

    ```
    wget https://fw.gl-inet.com/download/RM520GL-modem_firmware/RM520NGLAAR03A03M4G_01.201.01.201.zip -P /
    ```

    ![mtk7981a 모듈 펌웨어 다운로드](https://static.gl-inet.com/docs/router/en/4/tutorials/upgrade_quectel_module_software/x3000_xe3000/download_firmware.png){class="glboxshadow"}

3. 아래 명령을 입력하여 모듈 펌웨어의 압축을 해제하세요.

    ```
    unzip /RM520NGLAAR03A03M4G_01.201.01.201.zip -d /RM520NGLAAR03A03M4G_01.201.01.201
    ```

    ![mtk7981a 모듈 펌웨어 압축 해제](https://static.gl-inet.com/docs/router/en/4/tutorials/upgrade_quectel_module_software/x3000_xe3000/unzip_firmware.png){class="glboxshadow"}

4. 아래와 같이 QFirehose 명령을 사용하여 모듈 펌웨어를 업그레이드하세요.

    **참고**: "/RM520NGLAAR03A03M4G_01.201.01.201"을 실제 모듈 펌웨어 폴더 경로로 바꾸세요.

    ```
    QFirehose-mtk7981a-sha256-c0b944 -f /RM520NGLAAR03A03M4G_01.201.01.201
    ```

    ![QFirehose를 통한 mtk7981a 업그레이드](https://static.gl-inet.com/docs/router/en/4/tutorials/upgrade_quectel_module_software/x3000_xe3000/upgrade_via_qfirehose.png){class="glboxshadow"}

5. 몇 분 정도 기다리세요. 업그레이드가 완료되면 시스템에 "Upgrade module successfully"라는 메시지가 표시됩니다.

    ![mtk7981a 업그레이드 성공](https://static.gl-inet.com/docs/router/en/4/tutorials/upgrade_quectel_module_software/x3000_xe3000/upgrade_success.png){class="glboxshadow"}

6. 라우터를 재부팅한 다음 SSH로 라우터에 다시 로그인하세요.

7. 다음 명령을 실행하여 모듈 업그레이드가 성공했는지 다시 확인하세요.

    ```
    gl_modem -B 0001:01:00.0 AT AT+QGMR
    ```

    ![mtk7981a 모듈 버전 확인](https://static.gl-inet.com/docs/router/en/4/tutorials/upgrade_quectel_module_software/x3000_xe3000/check_module_version.png){class="glboxshadow"}

### GL-MiFi/GL-XE300/GL-X750/GL-E750의 경우 {#for-gl-mifigl-xe300gl-x750gl-e750}

EM060K 모듈 업그레이드를 예로 설명합니다.

1. USB 플래시 드라이브를 준비하세요. 이 튜토리얼 하단에서 해당 모듈 펌웨어를 다운로드한 다음 USB 드라이브의 루트 디렉터리에 ZIP 파일의 압축을 해제하세요.

2. USB 플래시 드라이브를 라우터에 연결하세요. 그런 다음 [이 링크](ssh_log_in_to_the_router.md)를 참조하여 SSH로 라우터에 로그인하세요.

3. `df -h` 명령을 입력하여 USB 드라이브의 마운트 경로를 확인하고 기록하세요.

    ![마운트 경로 확인](https://static.gl-inet.com/docs/router/en/4/tutorials/upgrade_quectel_module_software/other_model/check_mounting_path.png){class="glboxshadow"}

4. `ls -l` 명령을 입력하여 모듈 펌웨어 폴더를 확인하세요.

    ![펌웨어 폴더 확인](https://static.gl-inet.com/docs/router/en/4/tutorials/upgrade_quectel_module_software/other_model/check_firmware_folder.png){class="glboxshadow"}

5. 아래 명령을 입력하여 GL.iNet 서버에서 QFirehose를 다운로드하세요.

    ```
    cd /usr/bin/ && wget https://fw.gl-inet.com/tools/quectel_tool/QFirehose-ar9531
    ```

    그런 다음 실행 권한을 부여하세요.

    ``` 
    chmod 775 /usr/bin/QFirehose-ar9531
    ```

    ![QFirehose 다운로드](https://static.gl-inet.com/docs/router/en/4/tutorials/upgrade_quectel_module_software/other_model/obtain_qfirehose.jpg){class="glboxshadow"}

6. 아래와 같이 QFirehose 명령을 사용하여 모듈 펌웨어를 업그레이드하세요.

    **참고**: "/mnt/sdb1/EM060KGLAAR01A12M2GA"를 실제 모듈 펌웨어 폴더 경로로 바꾸세요.

    ```
    /usr/bin/QFirehose-ar9531 -f /mnt/sdb1/EM060KGLAAR01A12M2GA
    ```

    ![QFirehose를 통한 업그레이드](https://static.gl-inet.com/docs/router/en/4/tutorials/upgrade_quectel_module_software/other_model/upgrade_via_qfirehose.png){class="glboxshadow"}

7. 몇 분 정도 기다리세요. 업그레이드가 완료되면 시스템에 "Upgrade module successfully"라는 메시지가 표시됩니다.

    ![업그레이드 성공](https://static.gl-inet.com/docs/router/en/4/tutorials/upgrade_quectel_module_software/other_model/upgrade_success.png){class="glboxshadow"}

8. 라우터를 재부팅한 다음 SSH로 라우터에 다시 로그인하세요.

9. 다음 명령을 실행하여 모듈 업그레이드가 성공했는지 다시 확인하세요.

    ```
    gl_modem AT AT+QGMR
    ```
    ![모듈 버전 확인](https://static.gl-inet.com/docs/router/en/4/tutorials/upgrade_quectel_module_software/other_model/check_module_version.png){class="glboxshadow"}

## Quectel 모듈 펌웨어 다운로드 {#quectel-module-firmware-download}

EP06-A: [https://fw.gl-inet.com/download/EP06A-modem-firmware/EP06ALAR02A08M4G_01.009.01.009.zip](https://fw.gl-inet.com/download/EP06A-modem-firmware/EP06ALAR02A08M4G_01.009.01.009.zip)

EP06-E: [https://fw.gl-inet.com/download/EP06E-modem-firmware/EP06ELAR04A22M4G.zip](https://fw.gl-inet.com/download/EP06E-modem-firmware/EP06ELAR04A22M4G.zip)

EM060K: [https://fw.gl-inet.com/download/EM060K-modem-firmware/EM060KGLAAR01A12M2GA.zip](https://fw.gl-inet.com/download/EM060K-modem-firmware/EM060KGLAAR01A12M2GA.zip)

RM520N-GL_AA: [https://fw.gl-inet.com/tools/quectel_tool/RM520NGLAAR03A03M4G_A0.305.A0.305.zip](https://fw.gl-inet.com/tools/quectel_tool/RM520NGLAAR03A03M4G_A0.305.A0.305.zip)

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
