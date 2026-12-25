# qlog를 사용하여 모뎀 로그를 수집하는 방법 {#how-to-use-qlog-to-capture-modem-logs}

일부 GL.iNet 라우터에는 3G/4G/5G 모뎀이 내장되어 있습니다. 네트워크 연결이 불안정할 때는 분석을 위해 모뎀 로그를 내보내야 할 수 있습니다.

셀룰러 모뎀 로그를 내보내는 단계는 다음과 같습니다.

## 1. 컴퓨터를 라우터에 연결 {#1-connect-your-computer-to-the-router}

노트북을 라우터의 Wi-Fi에 연결하거나(SSID와 비밀번호는 기기 하단 라벨에서 확인), 이더넷 케이블로 컴퓨터의 이더넷 포트를 라우터의 LAN 포트에 연결하세요.

## 2. SSH로 라우터에 로그인 {#2-ssh-log-in-to-your-router}

[이 링크](ssh_log_in_to_the_router.md)를 참조하세요.

## 3. 모뎀 로그 가져오기 {#3-get-modem-logs}

기기 모델에 맞는 단계를 선택하세요.

### GL-E5800 {#gl-e5800}

1. USB 플래시 드라이브를 연결한 다음 `df -h`를 실행하여 마운트 경로를 확인하고 기록하세요.

    다음 예제의 USB 플래시 드라이브는 `/tmp/mountd/disk1_part1`에 마운트되어 있습니다.

    ![USB 플래시 드라이브 경로](https://static.gl-inet.com/docs/router/en/4/tutorials/get_module_logs/E5800_u_flash_drive_path.png){class="glboxshadow"}

2. cfg 설정 파일을 다운로드하고 버퍼 크기를 조정하세요.

    ```
    cd /etc/ && wget https://fw.gl-inet.com/tools/quectel_tool/Qaul_default.cfg
    ```

    ```
    echo 0x2000000> /sys/bus/coresight/devices/coresight-tmc-etr/buffer_size
    ```

3. 다음 명령을 실행하여 모뎀 로그 수집을 시작하세요. `/tmp/mountd/disk1_part1`을 USB 플래시 드라이브의 실제 마운트 경로로 바꾸세요.

    ```
    diag_mdlog -u -i -f /etc/Qaul_default.cfg -o /tmp/mountd/disk1_part1/diag_$(date +%Y%m%d%H%M) &
    ```

4. 모뎀을 재부팅하세요. `<sim_slot>`을 현재 활성화된 SIM 카드 슬롯 번호(`1` 또는 `2`)로 바꾸세요.

    ```
    gl_modem -B cpu -U <sim_slot> AT AT+CFUN=0; sleep 1; gl_modem -B cpu -U <sim_slot> AT AT+CFUN=1

    ```
    예를 들어 SIM 카드 **1**이 활성화되어 있다면 다음과 같습니다.

    ```
    gl_modem -B cpu -U 1 AT AT+CFUN=0; sleep 1; gl_modem -B cpu -U 1 AT AT+CFUN=1
    ```

5. 3분 동안 기다린 다음 아래 명령을 실행하여 qlog를 중지하세요.

    ```
    diag_mdlog -k
    ```

6. USB 플래시 드라이브에서 폴더를 확인할 수 있습니다. 이 폴더에는 qLog로 수집한 데이터 파일이 들어 있으며, 디코딩하려면 Quectel 도구가 필요합니다. 이 파일들을 GL.iNet 또는 Quectel 기술 지원팀에 보내세요.

    ![qLog 파일](https://static.gl-inet.com/docs/router/en/4/tutorials/get_module_logs/E5800_qlogs_files.png){class="glboxshadow"}

### GL-X2000 {#gl-x2000}

1. USB 플래시 드라이브를 연결한 다음 `df -h`를 실행하여 마운트 경로를 확인하고 기록하세요.

    다음 예제의 USB 플래시 드라이브는 `/tmp/mountd/disk1_part1`에 마운트되어 있습니다.

    ![USB 플래시 드라이브 경로](https://static.gl-inet.com/docs/router/en/4/tutorials/get_module_logs/x2000_u_flash_drive_path.png){class="glboxshadow"}

2. cfg 설정 파일을 다운로드하세요.

    ```
    cd /etc/ && wget https://fw.gl-inet.com/tools/quectel_tool/default_v15.cfg
    ```
    ![cfg 파일 다운로드](https://static.gl-inet.com/docs/router/en/4/tutorials/get_module_logs/X2000_download_cfg_file.png){class="glboxshadow"}

3. qlog 도구를 다운로드하세요.

    ```
    cd /usr/bin && wget https://fw.gl-inet.com/tools/quectel_tool/QLog_X2000
    ```

    ``` 
    chmod 775 /usr/bin/QLog_X2000
    ```

    ![qlog 도구 다운로드](https://static.gl-inet.com/docs/router/en/4/tutorials/get_module_logs/X2000_download_qlog_tool.png){class="glboxshadow"}

4. 다음 명령을 실행하여 qlog를 시작하세요. `/tmp/mountd/disk1_part1`을 USB 플래시 드라이브의 실제 마운트 경로로 바꾸세요.

    ```
    QLog_X2000 -f /etc/default_v15.cfg -s /tmp/mountd/disk1_part1/qlogs_$(date +%Y%m%d%H%M) & 
    ```

5. 모뎀을 재부팅하세요.

    ```
    gl_modem -B 2-1 AT AT+CFUN=0; sleep 1; gl_modem -B 2-1 AT AT+CFUN=1
    ```

6. 3분 동안 기다린 다음 아래 명령을 실행하여 qlog를 중지하세요.

    ```
    ps  | grep qlog | grep -v grep | awk '{print $1}' | xargs kill -9
    ```

7. USB 플래시 드라이브에서 폴더를 확인할 수 있습니다. 이 폴더에는 qLog로 수집한 데이터 파일이 들어 있으며, 디코딩하려면 Quectel 도구가 필요합니다. 이 파일들을 GL.iNet 또는 Quectel 기술 지원팀에 보내세요.

    ![qLog 파일](https://static.gl-inet.com/docs/router/en/4/tutorials/get_module_logs/X2000_qlogs_files.png){class="glboxshadow"}


### GL-XE300/GL-X750/GL-X300B {#gl-xe300gl-x750gl-x300b}

1. USB 플래시 드라이브를 연결한 다음 `df -h`를 실행하여 마운트 경로를 확인하고 기록하세요.

    다음 예제의 USB 플래시 드라이브는 `/tmp/mountd/disk1_part1`에 마운트되어 있습니다.

    ![USB 플래시 드라이브 경로](https://static.gl-inet.com/docs/router/en/4/tutorials/get_module_logs/ar9531_u_flash_drive_path.png){class="glboxshadow"}

2. 다음 명령을 실행하여 GL.iNet 서버에서 qlog를 다운로드하세요.

    ```
    cd /usr/bin/ && wget https://fw.gl-inet.com/tools/quectel_tool/qlog-ar9531-sha256-75fe8b
    ```

    ```
    chmod 775 qlog-ar9531-sha256-75fe8b
    ```

3. 다음 명령을 실행하여 모뎀 디버그 모드를 활성화하세요.

    ```
    gl_modem AT AT+QCFG=\"dbgctl\",0
    ```

4. 다음 명령을 실행하여 qlog를 시작하세요. `/tmp/mountd/disk1_part1`을 USB 플래시 드라이브의 실제 마운트 경로로 바꾸세요.

    ```
    qlog-ar9531-sha256-75fe8b -s /tmp/mountd/disk1_part1/qlogs_$(date +%Y%m%d%H%M) & 
    ```

5. 모뎀을 재부팅하세요.

    ```
    gl_modem AT AT+CFUN=0; sleep 1; gl_modem AT AT+CFUN=1
    ```

6. 3분 동안 기다린 다음 아래 명령을 실행하여 qlog를 중지하세요.

    ```
    ps  | grep qlog | grep -v grep | awk '{print $1}' | xargs kill -9
    ```

7. USB 플래시 드라이브에서 폴더를 확인할 수 있습니다. 이 폴더에는 qLog로 수집한 데이터 파일이 들어 있으며, 디코딩하려면 Quectel 도구가 필요합니다. 이 파일들을 GL.iNet 또는 Quectel 기술 지원팀에 보내세요.

    ![qLog 파일](https://static.gl-inet.com/docs/router/en/4/tutorials/get_module_logs/ar9531_qlogs_files.png){class="glboxshadow"}

### GL-X3000/GL-XE3000 {#gl-x3000gl-xe3000}

1. USB 플래시 드라이브를 연결한 다음 `df -h`를 실행하여 마운트 경로를 확인하고 기록하세요.

    다음 예제의 USB 플래시 드라이브는 `/tmp/mountd/disk1_part1`에 마운트되어 있습니다.

    ![USB 플래시 드라이브 경로](https://static.gl-inet.com/docs/router/en/4/tutorials/get_module_logs/mtk7981a_u_flash_drive_path.png){class="glboxshadow"}

2. 다음 명령을 실행하여 GL.iNet 서버에서 qlog를 다운로드하세요.
    
    ```
    cd /etc/ && wget https://fw.gl-inet.com/tools/quectel_tool/default_v15.cfg
    ```

    ```
    cd /usr/bin/ && wget https://fw.gl-inet.com/tools/quectel_tool/qlog-mtk7981a-sha256-78dda4
    ```

    ```
    chmod 775 qlog-mtk7981a-sha256-78dda4
    ```

3. 다음 명령을 실행하여 qlog를 시작하세요. `/tmp/mountd/disk1_part1`을 USB 플래시 드라이브의 실제 마운트 경로로 바꾸세요.

    ```
    qlog-mtk7981a-sha256-78dda4 -f /etc/default_v15.cfg -s /tmp/mountd/disk1_part1/qlogs_$(date +%Y%m%d%H%M) & 
    ```
    
4. 모뎀을 재부팅하세요.

    ```
    gl_modem -B 0001:01:00.0 AT AT+CFUN=0; sleep 1; gl_modem -B 0001:01:00.0 AT AT+CFUN=1
    ```

5. 3분 동안 기다린 다음 아래 명령을 실행하여 qlog를 중지하세요.

    ```
    ps  | grep qlog | grep -v grep | awk '{print $1}' | xargs kill -9
    ```

6. USB 플래시 드라이브에서 폴더를 확인할 수 있습니다. 이 폴더에는 qLog로 수집한 데이터 파일이 들어 있으며, 디코딩하려면 Quectel 도구가 필요합니다. 이 파일들을 GL.iNet 또는 Quectel 기술 지원팀에 보내세요.

    ![qLog 파일](https://static.gl-inet.com/docs/router/en/4/tutorials/get_module_logs/mtk7981a_qlogs_files.png){class="glboxshadow"}

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
