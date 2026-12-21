# AdGuard Home DNS가 VPN 터널을 우회하도록 설정하는 방법 {#how-to-make-adguard-home-dns-bypass-the-vpn-tunnel}

일반적으로 GL.iNet 라우터에서는 VPN과 AdGuard Home을 동시에 실행할 수 있습니다. AdGuard Home이 DNS 요청을 처리하도록 설정되어 있지 않으면 문제가 발생하지 않습니다.

그러나 AdGuard Home이 모든 DNS 트래픽을 관리하고 쿼리를 **공용 업스트림 DNS 서버**로 전달하도록 설정하면 VPN 라우팅 설정에 따라 이러한 쿼리가 VPN 터널을 통해 라우팅될 수 있습니다. 터널을 통해 해당 서버에 연결할 수 없으면 AdGuard Home을 DNS 확인에 사용하는 LAN 클라이언트에서 도메인 이름을 확인하지 못할 수 있습니다.

![AdGuard Home](https://static.gl-inet.com/docs/router/en/4/tutorials/make_adguard_home_dns_bypass_vpn/adguardhome.jpg){class="glboxshadow"}
<br><small>(AdGuard Home이 활성화되어 DNS 요청을 처리하는 상태)</small>

![AdGuard DNS](https://static.gl-inet.com/docs/router/en/4/tutorials/make_adguard_home_dns_bypass_vpn/upstream_dns.png){class="glboxshadow"}
<br><small>(AdGuard Home 업스트림 DNS 설정)</small>

VPN이 활성화된 상태에서도 AdGuard Home이 정상적으로 작동하도록 하려면 LuCI에서 정적 경로를 추가하여 업스트림 DNS 트래픽을 일반 WAN 게이트웨이로 전달하고 VPN 터널을 우회할 수 있습니다. 아래 단계를 따르세요.

1. 라우터의 웹 관리 패널에 로그인하고 **SYSTEM** -> **Advanced Settings** -> **Go to LuCI**로 이동하세요.

    ![LuCI 로그인 1](https://static.gl-inet.com/docs/router/en/4/tutorials/make_adguard_home_dns_bypass_vpn/luci1.png){class="glboxshadow"}

    동일한 관리자 비밀번호로 로그인하세요.

    ![LuCI 로그인 2](https://static.gl-inet.com/docs/router/en/4/tutorials/make_adguard_home_dns_bypass_vpn/luci2.png){class="glboxshadow"}

2. LuCI에서 **Network** -> **Routing**으로 이동한 다음 **Add**를 클릭하세요.

    ![라우팅 1](https://static.gl-inet.com/docs/router/en/4/tutorials/make_adguard_home_dns_bypass_vpn/routing1.png){class="glboxshadow"}

3. 업스트림 DNS 주소에 대한 새 정적 경로를 만드세요.

    ![라우팅 2](https://static.gl-inet.com/docs/router/en/4/tutorials/make_adguard_home_dns_bypass_vpn/routing2.png){class="glboxshadow"}

    - Interface: 물리적 WAN 인터페이스인 **wan**을 선택하세요.

    - Route type: 기본값을 유지하세요.

    - Target: `[Your Public Upstream DNS Server]/32`

        `nslookup`을 사용하여 공용 업스트림 DNS 서버의 실제 IP 주소를 확인할 수 있습니다.

    - Gateway: `[Your WAN Upstream Gateway IP]`

        일반적으로 `192.168.0.1`과 같은 모뎀 또는 ISP 게이트웨이의 IP 주소입니다. 라우터의 인터넷 상태 페이지에서 확인하세요.

    이 경로를 설정하면 AdGuard Home의 업스트림 DNS 쿼리가 VPN 터널을 우회하여 WAN 연결을 통해 직접 전송됩니다.

4. 설정을 저장하고 적용하세요. 그러면 AdGuard Home이 정상적으로 DNS 확인을 수행합니다.

5. 업스트림 DNS 서버를 테스트하세요.

    AdGuard Home 인터페이스에서 업스트림 DNS 서버를 직접 검증할 수 있습니다.

    라우터의 웹 관리 패널에서 **APPLICATIONS** -> **AdGuard Home**으로 이동한 다음 **Settings Page**를 클릭하여 AdGuard Home 대시보드를 여세요.

    ![AdGuard 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/make_adguard_home_dns_bypass_vpn/adguard_settings.png){class="glboxshadow"}

    AdGuard Home 대시보드에서 **Settings** -> **DNS settings** -> **Upstream DNS servers**로 이동하고 **Test upstreams**를 클릭하세요. 결과가 오른쪽에 표시됩니다.

    ![업스트림 테스트](https://static.gl-inet.com/docs/router/en/4/tutorials/make_adguard_home_dns_bypass_vpn/test_upstreams.png){class="glboxshadow"}

---

**팁**: DNS 서버가 여러 개이고 IP 주소와 도메인 이름이 혼합되어 있는 경우 AdGuard DNS를 VPN DNS와 분리할 수 있습니다. 이 방법이 정적 경로를 사용하는 것보다 쉬울 수 있습니다.

SSH로 GL.iNet 라우터에 로그인한 다음 아래 명령을 실행하여 AdGuard Home이 WAN을 통해서만 DNS 쿼리를 전송하도록 하세요.

```
sed -i 's/explict_vpn/nonevpn/g' /etc/init.d/adguardhome
/etc/init.d/adguardhome restart

# To restore:
cp -r /rom/etc/init.d/adguardhome /etc/init.d/adguardhome
/etc/init.d/adguardhome restart
```

---

궁금한 점이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
