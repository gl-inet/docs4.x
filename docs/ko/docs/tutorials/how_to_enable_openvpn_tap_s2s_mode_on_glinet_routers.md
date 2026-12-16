# GL.iNet 라우터에서 OpenVPN TAP-S2S 모드를 활성화하는 방법 {#how-to-enable-openvpn-tap-s2s-mode-on-glinet-routers}

## 사용 시나리오 {#usage-scenarios}

TAP-S2S 모드를 활성화하면 OpenVPN 클라이언트 기기에서 OpenVPN 서버 기기에 원격으로 액세스할 수 있으며, OpenVPN 서버 기기에서도 OpenVPN 클라이언트 기기에 원격으로 액세스할 수 있습니다. 다만 TAP-S2S 모드를 활성화하면 OpenVPN 클라이언트 자체에 설정된 VPN 규칙이 적용되지 않는다는 단점이 있습니다.

## TAP-S2S 모드와 TUN 모드 비교 {#tap-s2s-vs-tun-mode}

네트워크 토폴로지

![TAP-S2S 네트워크 토폴로지](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/tap_s2s_topology.png){class="glboxshadow"}

![TUN 네트워크 토폴로지](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/tun_topology.png){class="glboxshadow"}

TAP-S2S 모드와 TUN 모드의 물리적 연결 방식은 같지만 논리적 연결 방식은 다릅니다. 차이점은 다음과 같습니다.

1. GL-X3000의 LAN 측 기기에서 GL-MT6000의 웹 관리 패널에 액세스할 때, TAP-S2S 모드에서는 가상 IP를 사용하지 않지만 TUN 모드에서는 가상 IP를 사용합니다.
2. GL-X3000의 LAN 측 기기에서 GL-X3000의 웹 관리 패널에 액세스할 때, TAP-S2S 모드에서는 가상 IP를 사용하지만 TUN 모드에서는 가상 IP를 사용하지 않습니다.
3. GL-X3000의 LAN 측 기기가 GL-MT6000의 LAN 측 기기의 IP 주소를 알고 있으면, TAP-S2S 모드에서는 해당 기기에 직접 원격으로 액세스할 수 있습니다. 반면 TUN 모드에서는 추가 설정을 활성화하지 않으면 직접 액세스할 수 없습니다.
4. TAP-S2S 모드에서는 GL-X3000이 GL-MT6000을 통해 인터넷에 액세스해야 하지만, TUN 모드에서는 GL-X3000이 인터넷에 직접 액세스할 수 있습니다. 따라서 TAP-S2S 모드에서는 GL-X3000에 설정된 VPN 규칙이 적용되지 않으며 GL-MT6000에 설정된 VPN 규칙을 따라야 합니다.

## 설정 방법 {#tutorials}

먼저 공인 IP가 있는 라우터(여기서는 GL-MT6000)에서 OpenVPN 서버를 실행하세요. 기기 모드를 **TAP-S2S**로 설정하고 Apply를 클릭한 다음 **Export Client Configuration**을 클릭하세요.

![TAP-S2S 모드 선택하기](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/tutorials_select_mode.png){class="glboxshadow"}

![클라이언트 구성 내보내기](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/tutorials_export.png){class="glboxshadow"}

다른 라우터(여기서는 GL-X3000)에서 OpenVPN 클라이언트를 여세요. 위 단계에서 다운로드한 구성 파일을 가져오고 **Apply**를 클릭한 다음 기능을 활성화하세요.

![클라이언트 구성 파일 선택하기](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/tutorials_select_file.png){class="glboxshadow"}

![OpenVPN 클라이언트 활성화하기](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/tutorials_start.png){class="glboxshadow"}

이때 GL-X3000 라우터의 IP 주소가 변경됩니다. GL-MT6000의 웹 관리 패널에 로그인하고 **Clients**를 열면 GL-X3000의 새 IP 주소를 확인할 수 있습니다.

![GL-X3000의 새 IP 주소 확인하기](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/tutorials_new_IP_address.png){class="glboxshadow"}

GL-MT6000의 네트워크 연결이 끊기거나 OpenVPN 서버가 꺼지거나, GL-X3000의 OpenVPN 클라이언트가 꺼지면 GL-X3000의 IP 주소가 원래대로 복원됩니다.

주의 사항:

- 두 기기 모두 v4.5 버전으로 업그레이드해야 합니다. 그렇지 않으면 연결할 수 없습니다.
- TAP-S2S는 Global Proxy Mode에서만 작동하며, OpenVPN이 켜지면 자동으로 해당 모드로 조정됩니다.
- OpenVPN 클라이언트에서 이 기능을 활성화하면 다음 기능을 사용할 수 없습니다: VPN server, AdGuard Home, Parental Control, ZeroTier, Tailscale, Tor, Firewall, Multi-WAN, LAN, DNS, Network Mode, IPv6, MAC Address, Drop-in Gateway, IGMP Snooping 등.

---

궁금한 점이 더 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
