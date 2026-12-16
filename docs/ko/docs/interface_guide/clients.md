# 클라이언트 {#clients}

웹 관리 패널의 왼쪽에서 **CLIENTS**로 이동하세요.

Clients 페이지에는 연결된 장치의 장치 이름, 연결 유형, IP 주소, MAC 주소, 속도 및 트래픽 정보가 왼쪽부터 오른쪽 순서로 표시됩니다.

## 장치 이름 {#device-name}

첫 번째 열에는 장치의 호스트 이름에 따라 장치 이름과 장치 유형이 표시됩니다.

![장치 이름](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/device_name.png){class="glboxshadow"}

장치 이름과 유형을 수정하려면 Action 열의 점 3개 아이콘을 클릭한 다음 드롭다운 메뉴에서 **Modify**를 클릭하세요.

![수정](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/modify.png){class="glboxshadow"}

![클라이언트 장치 수정](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/modify_client_device.png){class="glboxshadow"}

## 연결 유형 {#connection-type}

장치 이름 오른쪽의 파란색 아이콘은 장치의 연결 유형 또는 연결 방식을 나타냅니다.

장치가 Wi-Fi 또는 이더넷 케이블을 통해 네트워크에 연결되어 있는지 보여 줍니다.

![연결 유형](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/connection_type.png){class="glboxshadow"}

## IP 주소 및 MAC 주소 {#ip-and-mac-address}

두 번째 열에는 연결된 장치의 IP 주소와 MAC 주소가 표시됩니다.

![IP 및 MAC](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/ip_mac.png){class="glboxshadow"}

많은 장치가 임의 MAC 주소를 사용합니다. 연결된 장치가 임의 MAC 주소를 사용하면 다음 프롬프트가 표시됩니다.

![임의 MAC 주소 프롬프트](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/randomized_mac.png){class="glboxshadow"}

**참고**: 여기서는 MAC 주소의 두 번째 문자가 2, 6, A 또는 E 중 하나인 경우(대소문자 구분 없음) 임의 MAC 주소로 판단합니다. 그러나 일부 장치는 임의 MAC 주소를 생성할 때 다른 규칙을 사용할 수 있으므로 이 감지 방법이 정확하지 않을 수 있습니다.

## 속도 {#speed}

세 번째 열에는 연결된 장치의 인터넷 속도가 표시됩니다. 이 데이터는 최근 3분간의 평균 속도를 나타냅니다.

![속도](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/speed.png){class="glboxshadow"}

**참고**: 시스템은 이 페이지를 연 시점부터 평균 속도 계산을 시작합니다. 예를 들어 페이지를 연 후 10초가 지났다면 평균 속도는 10초 동안의 데이터만을 기준으로 계산됩니다.

## 트래픽 {#traffic}

네 번째 열에는 연결된 장치의 인터넷 트래픽이 표시됩니다.

![트래픽](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/traffic.png){class="glboxshadow"}

## 예약 IP {#reserved-ip}

다섯 번째 열에서는 한 번의 클릭으로 특정 연결 장치의 IP 주소를 예약할 수 있습니다. 이 기능은 펌웨어 v4.8에서 도입되었습니다.

LAN 내 클라이언트에 예약 IP 주소를 지정하면 해당 클라이언트는 라우터의 DHCP 서버에 액세스할 때마다 항상 같은 IP 주소를 받습니다.

영구 IP 설정이 필요한 컴퓨터 또는 서버에 예약 IP 주소를 할당할 수 있습니다.

![예약 IP](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/reserved_ip.png){class="glboxshadow"}

## 차단 목록 {#blocklist}

여섯 번째 열에서는 한 번의 클릭으로 특정 연결 장치를 차단할 수 있습니다.

액세스 제어 규칙은 기본적으로 Blocklist이며, 필요한 경우 상단에서 Allowlist로 전환할 수 있습니다.

![차단 목록](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/blocklist.jpg){class="glboxshadow"}

![액세스 제어](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/blocklist_allowlist.jpg){class="glboxshadow"}

- **Blocklist**: 차단 목록에 MAC 주소가 등록된 장치는 이 라우터에 연결할 수 없습니다.

- **Allowlist**: 지정된 MAC 주소를 가진 장치만 연결할 수 있습니다. IoT 장치 및 기업 네트워크 관리에 적합합니다.

차단 목록을 만들려면 **(1)**에서 파일의 MAC 주소 목록을 가져오거나 **(2)**에서 MAC 주소를 수동으로 입력할 수 있습니다.

![차단 목록 만들기](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/create_blocklist.png){class="glboxshadow"}

**방법 1. Import Clients**

Access Control 페이지에서 **Import Clients**를 클릭하세요.

![클라이언트 가져오기](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/import_clients.png){class="glboxshadow"}

**Download Import Template**를 클릭하면 "mac-template.csv"라는 이름의 템플릿 파일이 다운로드됩니다.

![템플릿 다운로드](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/download_template.png){class="glboxshadow"}

파일을 열고 MAC 주소를 입력한 다음 저장하세요.

![CSV 가져오기](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/importcsv.jpg){class="glboxshadow gl-80-desktop"}

저장한 파일을 선택하거나 업로드 영역으로 끌어다 놓으세요.

![CSV 업로드](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/dragcsv.jpg){class="glboxshadow  gl-80-desktop"}

업로드가 완료되면 **Import**를 클릭하여 MAC 주소 일괄 가져오기를 완료하세요.

![업로드 성공](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/upload_successful.png){class="glboxshadow"}

**방법 2. 수동 입력**

Access Control 페이지에서 차단하려는 장치의 MAC 주소를 수동으로 입력한 다음 **Apply**를 클릭하세요.

![MAC 주소 수동 입력](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/input_mac_manually.png){class="glboxshadow"}

**참고**: 클라이언트 차단은 장치의 MAC 주소를 기준으로 합니다. 차단된 장치가 다음에 다른 MAC 주소를 사용하면 여전히 라우터에 연결할 수 있습니다.

## 작업 {#action}

### 세부 정보 보기 {#view-details}

클라이언트 장치의 세부 정보를 보려면 오른쪽 끝 Action 열의 점 3개 아이콘을 클릭한 다음 드롭다운 메뉴에서 **View Details**를 클릭하세요.

![세부 정보 보기](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/details.png){class="glboxshadow"}

열린 하위 페이지에서 해당 장치에 IPv6 주소가 있는 경우 모든 IPv6 주소를 포함하여 클라이언트 장치의 모든 정보를 확인할 수 있습니다.

![클라이언트 세부 정보](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/client_detail.png){class="glboxshadow"}

### 수정 {#modify}

Action 열의 점 3개 아이콘을 클릭한 다음 드롭다운 메뉴에서 **Modify**를 클릭하세요.

![수정](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/modify.png){class="glboxshadow"}

![클라이언트 장치 수정](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/modify_client_device.png){class="glboxshadow"}

### 속도 제한 {#limit-speed}

Action 열의 점 3개 아이콘을 클릭한 다음 드롭다운 메뉴에서 **Limit Speed**를 클릭하세요.

![속도 제한](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/limit_speed1.png){class="glboxshadow"}

![속도 제한 설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/clients_limit_speed_settings.png){class="glboxshadow"}

클라이언트에 속도 제한이 적용되면 업로드 및 다운로드 속도 화살표가 노란색으로 바뀝니다.

![속도 제한 적용](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/limit_speed2.png){class="glboxshadow"}

속도 제한을 비활성화하려면 Action 열의 점 3개 아이콘을 클릭하세요.

### VPN 터널 사용 {#use-vpn-tunnel}

**참고**: 이 옵션은 펌웨어 v4.8부터 사용할 수 있으며 MAC 기반 정책이 구성된 경우에만 Action 메뉴에 표시됩니다.

MAC 기반 정책으로 클라이언트를 VPN 터널 목록에 추가합니다. 터널을 세부적으로 조정하려면 VPN Dashboard로 이동하여 관리하세요.

![VPN 터널 사용](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/use-vpn-tunnel.png){class="glboxshadow"}

## 정렬 {#sort}

현재 정렬 규칙은 오른쪽 위에 표시되며 다른 규칙으로 전환할 수 있습니다.

![정렬](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/sort.jpg){class="glboxshadow"}

기본 정렬 순서는 다음과 같습니다.

- 현재 웹 관리 패널에 액세스하는 데 사용하는 장치인 자체 장치는 항상 맨 위에 표시됩니다.
- Online Clients 섹션에서는 먼저 연결된 장치가 더 높은 순서에 표시됩니다.
- Offline Clients 섹션에서는 먼저 연결이 끊긴 장치가 더 높은 순서에 표시됩니다.

## 설정 {#settings}

오른쪽 위의 **Settings** 버튼을 클릭하여 추가 작업을 수행하세요.

![설정](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/settings.png){class="glboxshadow"}

- **Clear Traffic Statistics**: 한 번의 클릭으로 모든 온라인 클라이언트의 트래픽 통계를 삭제합니다. 적용하면 트래픽 통계 열이 0으로 재설정되고 통계 수집이 다시 시작됩니다.

    ![트래픽 통계 삭제](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/traffic_cleared.png){class="glboxshadow"}

- **Toggle Rate Unit**: 속도 열의 속도 단위를 **KB/s**와 **Kbps** 사이에서 전환합니다.

- **Auto Remove Offline Clients**: 이 기능은 펌웨어 v4.9에서 도입되었습니다. 활성화하면 모든 오프라인 클라이언트가 즉시 삭제되어 Offline Clients 섹션에 표시되지 않습니다.

    ![자동 삭제](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/auto_removal.png){class="glboxshadow"}

## 클라이언트 제거 {#remove-clients}

오프라인 클라이언트 섹션에서 오른쪽 위의 **Delete All**을 클릭하여 모든 오프라인 클라이언트를 삭제할 수 있습니다.

특정 클라이언트만 제거하려면 Action 열의 점 3개 아이콘을 클릭한 다음 드롭다운 메뉴에서 **Remove Client**를 클릭하세요.

![오프라인 클라이언트 제거](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/remove_offline.png){class="glboxshadow"}

## 클라이언트 격리 {#isolate-clients}

같은 네트워크의 Wi-Fi 클라이언트가 서로 통신하지 못하도록 하려면 Clients 페이지가 아니라 네트워크 설정에서 **AP Isolation**을 활성화하세요.

**참고**: AP Isolation은 Wi-Fi 클라이언트에만 적용되며 유선 장치에는 적용되지 않습니다.

다음 예에서는 펌웨어 v4.11이 실행되는 GL-MT3000의 주 네트워크에서 Wi-Fi 클라이언트에 AP Isolation을 활성화하는 방법을 보여 줍니다.

1. 웹 관리 패널에서 **Network** -> **LAN** -> **Main Network**로 이동하세요. 설정 경로는 펌웨어 버전에 따라 다릅니다.

    오른쪽 아래에서 **Edit**를 클릭하세요.

    ![AP Isolation 1단계](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/ap-isolation-1.png){class="glboxshadow"}

2. **AP Isolation**을 켜고 **Apply**를 클릭하세요.

    ![AP Isolation 2단계](https://static.gl-inet.com/docs/router/en/4/interface_guide/clients/ap-isolation-2.png){class="glboxshadow" width=650}

    주 네트워크의 Wi-Fi 클라이언트는 더 이상 서로 통신할 수 없습니다.

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
