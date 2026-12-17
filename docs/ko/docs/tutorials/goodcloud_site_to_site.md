# GoodCloud 사이트 간 연결 {#goodcloud-site-to-site}

## 소개 {#introduction}

GoodCloud 사이트 간 연결(site-to-site)을 사용하면 여러 지역의 사무실이 인터넷을 통해 서로 보안 연결을 설정할 수 있습니다. 회사 네트워크를 확장하여 다른 지역의 직원도 네트워크를 통해 특정 지역의 컴퓨터 리소스를 사용할 수 있게 합니다.

![사이트 간 연결 구성](https://static.gl-inet.com/goodcloud/docs/tutorials/site_to_site/s2s-main.png){class="glboxshadow"}

**시나리오 1**: 같은 회사의 여러 지사를 하나의 사설 네트워크로 통합하여 모든 지역에서 리소스를 원활하게 공유해야 하는 경우입니다.

**시나리오 2**: 긴밀한 파트너십을 맺은 두 회사가 업무 협업을 해야 하는 경우, 사이트 간 연결을 통해 공동의 보안 네트워크 환경에서 작업할 수 있습니다.

**시나리오 3**: 가정에서 IP 카메라를 사용하는 경우, 사이트 간 연결을 통해 가족이 외출 중에도 장치에 원격 액세스하여 어디서나 간편하게 모니터링할 수 있습니다.

## 조건 {#conditions}

1. 사이트 간 네트워크를 구축하려면 GL.iNet 라우터가 최소 두 대 필요합니다.

2. 주 노드로 설정할 라우터가 최소 한 대 있어야 하며, 이 라우터에는 공인 IP 주소가 있어야 합니다. [ISP가 공인 IP 주소를 할당하는지 확인하세요](how_to_check_if_isp_assigns_you_a_public_ip_address.md).

    성능이 우수하고 네트워크 속도가 가장 빠른 라우터를 주 노드로 사용하는 것이 좋습니다.

3. 하위 노드에서 VPN 클라이언트 / Tailscale / ZeroTier / AstroWarp를 실행하는 동시에 사이트 간 연결을 사용하는 것은 권장하지 **않습니다**. 네트워크 구성이 매우 복잡해질 수 있기 때문입니다.

## 사이트 간 네트워크 구축 {#build-a-site-to-site-network}

1. 라우터를 GoodCloud 계정에 연결하세요. [클라우드에 장치 연결](../interface_guide/cloud.md#bind-devices-to-cloud)을 참조하세요.

2. [GoodCloud](https://www.goodcloud.xyz/#/login){target="_blank"}에 로그인하고 왼쪽 사이드바에서 **Site to Site**로 이동하세요. 오른쪽 위의 **Create Network**를 클릭하세요.

    ![네트워크 생성](https://static.gl-inet.com/goodcloud/docs/tutorials/site_to_site/create-network.png){class="glboxshadow"}

3. 왼쪽의 확인란을 선택하여 장치를 최소 두 대 선택하세요.

    ![장치 선택](https://static.gl-inet.com/goodcloud/docs/tutorials/site_to_site/select-devices.png){class="glboxshadow"}

    선택한 장치는 페이지 아래쪽에 표시됩니다.

    사이트 간 연결의 기본 포트는 **51830**입니다. 다른 포트를 사용하려면 왼쪽 아래의 **Advanced**를 클릭하여 변경한 다음 **Next**를 클릭하세요.

    ![장치 두 대 선택 완료](https://static.gl-inet.com/goodcloud/docs/tutorials/site_to_site/two-devices-selected.png){class="glboxshadow"}

    안정적인 성능을 위해 하나의 사이트 간 네트워크에는 최대 10대의 장치를 연결할 수 있습니다.

4. 네트워크 이름을 지정하고 **Next**를 클릭하세요.

    ![네트워크 이름 지정](https://static.gl-inet.com/goodcloud/docs/tutorials/site_to_site/name-network.png){class="glboxshadow"}

5. Node Usability Testing이 시작되어 주 노드(Main Node)로 설정할 수 있는 장치가 있는지 확인합니다.

    ![노드 사용 가능 여부 테스트](https://static.gl-inet.com/goodcloud/docs/tutorials/site_to_site/node-testing.png){class="glboxshadow"}

    주 노드로 사용할 수 있는 장치가 없으면 다음 사항을 확인하세요.

    - 최소 한 대의 라우터에 정적 또는 동적 공인 IP 주소가 있어야 합니다.
    - 포트가 열려 있어야 합니다. 사이트 간 연결의 기본 포트는 51830입니다. 포트를 변경한 후 다시 시도할 수도 있습니다.
    - 주 노드로 설정하려는 라우터가 NAT 뒤에 있으면 포트 포워딩을 설정해야 할 수 있습니다.

    ![노드 테스트 실패](https://static.gl-inet.com/goodcloud/docs/tutorials/site_to_site/testing-failed.png){class="glboxshadow"}

    주 노드로 설정할 수 있는 장치가 여러 대이면 하나를 선택하여 계속 진행하세요. 성능이 우수하고 네트워크 속도가 가장 빠른 라우터를 주 노드로 선택하는 것이 좋습니다.

    ![노드 테스트 성공](https://static.gl-inet.com/goodcloud/docs/tutorials/site_to_site/testing-success.jpg){class="glboxshadow"}

    주 노드로 설정할 수 있는 장치가 한 대뿐이면 사이트 간 연결 상세 페이지로 바로 이동합니다.

6. 네트워크는 기본적으로 비활성화되어 있습니다. 모든 노드의 LAN IP 주소가 서로 충돌하지 않는지 확인하세요. 필요하면 톱니바퀴 아이콘을 클릭하여 LAN IP 주소를 변경한 다음 **Start**를 클릭하세요.

    ![사이트 간 연결 상세 정보](https://static.gl-inet.com/goodcloud/docs/detail-s2s-00.png){class="glboxshadow"}

7. 몇 분 정도 기다리세요. 점선이 실선으로 바뀌면 사이트 간 네트워크가 성공적으로 구축된 것입니다.

    ![사이트 간 네트워크 연결 완료](https://static.gl-inet.com/goodcloud/docs/detail-s2s-01.png){class="glboxshadow"}

## 사이트 간 연결 테스트 {#testing-the-site-to-site-connection}

1. PC 또는 스마트폰을 이 사이트 간 네트워크의 노드 중 하나에 연결하세요.

2. 웹 브라우저를 열어 다른 노드의 LAN IP 주소에 접속하세요. 로그인 페이지에 접속할 수 있으면 두 노드 간 연결이 정상적으로 작동하는 것입니다.

## 경로 및 기타 옵션 {#route-and-other-options}

기본적으로 각 노드는 다른 노드의 LAN에 액세스할 수 있습니다. 보안을 위해 특정 서비스의 IP 주소만 허용하는 것이 좋습니다.

예를 들어 노드 1의 서브넷에 서버 A(172.30.97.100)가 있다고 가정합니다. 다른 노드가 노드 1의 서비스 A에만 액세스하도록 하려면 다음과 같이 설정할 수 있습니다.

![LAN IP 주소 및 경로](https://static.gl-inet.com/goodcloud/docs/lanip-routes-s2s-02.png){class="glboxshadow"}

노드의 상위 네트워크 경로도 추가할 수 있습니다.

각 하위 노드(Sub Node)는 주 노드와 암호화된 터널 네트워크를 구축합니다. 터널 서브넷의 IP 주소를 변경하려면 **IP Address Range**를 클릭하여 수정하세요.

IP 주소 범위 변경 사항을 적용하면 몇 분 동안 네트워크 연결이 끊어집니다.

![터널 IP 주소 범위](https://static.gl-inet.com/goodcloud/docs/tunnel-ip-address-range-s2s.png){class="glboxshadow"}

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
