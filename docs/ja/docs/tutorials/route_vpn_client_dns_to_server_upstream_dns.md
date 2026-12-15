# VPNクライアントのDNSクエリをVPNサーバー上流のDNSへルーティングする方法 {#how-to-route-vpn-client-dns-queries-to-the-vpn-servers-upstream-dns}

このチュートリアルでは、VPNクライアントからのすべてのDNSクエリを、VPNサーバーの上流側であるプライマリルーターのLAN側に設置した自前のDNSサーバーへ転送する手順を紹介します。

## トポロジー {#topology}

このチュートリアルでは、**Flint 3 (GL-BE9300)** と **Slate 7 (GL-BE3600)** を例として使用します。

Flint 3 がVPNサーバーで、その上流ネットワークにプライマリルーターがあります。Slate 7 は Flint 3 に接続するVPNクライアントです。

VPNサーバーとクライアントの間にVPNトンネルが確立されると、デフォルトでは、VPNクライアントからのDNSクエリはまずVPNサーバーに送られ、次にプライマリルーターへ転送され、最後にプライマリルーターのWANに設定されたISP割り当てのDNSサーバーで名前解決されます。

![topology 1](https://static.gl-inet.com/docs/router/en/4/tutorials/route_vpn_dns_to_server_upstream_dns/topology-1.jpg){class="glboxshadow"}

しかし、プライマリルーター側に自前のDNSサーバー（IPアドレス `192.168.1.13`）を構築している場合は、DNSクエリをそのDNSサーバーへ送るために追加設定が必要です。

![topology 2](https://static.gl-inet.com/docs/router/en/4/tutorials/route_vpn_dns_to_server_upstream_dns/topology-2.jpg){class="glboxshadow"}

## 設定 {#setup}

1. Flint 3 のWeb管理パネルにログインし、**NETWORK** -> **DNS** に移動します。DNSサーバー Mode を **Manual DNS** に切り替え、DNSサーバー のIPアドレスを入力します。

    ![manual dns](https://static.gl-inet.com/docs/router/en/4/tutorials/route_vpn_dns_to_server_upstream_dns/manual_dns.png){class="glboxshadow"}

2. **VPN** -> **WireGuard Server** -> **Configuration** タブへ移動し、IPv4 Address を控えます。通常は `10.0.0.1/24` または `10.1.0.1/24` で、モデルやファームウェアバージョンによって異なります。 手順4で使用するため、プレフィックス長を除いたIPアドレスを控えます。例： `10.0.0.1`。

    ![server ip](https://static.gl-inet.com/docs/router/en/4/tutorials/route_vpn_dns_to_server_upstream_dns/server_ip.png){class="glboxshadow"}

3. **Profiles** タブに切り替え、クライアント設定を追加して、Slate 7 用のプロファイルをエクスポートします。

    ![add profile](https://static.gl-inet.com/docs/router/en/4/tutorials/route_vpn_dns_to_server_upstream_dns/add_profile.png){class="glboxshadow"}

4. プロファイルを開き、DNS が手順 2 で確認した VPN サーバーの IP アドレスになっていることを確認します。

    DNS解決に失敗しないよう、もし "64.6.64.6" が含まれていれば削除し、変更を保存してください。

    ![edit config](https://static.gl-inet.com/docs/router/en/4/tutorials/route_vpn_dns_to_server_upstream_dns/edit_config.png){class="glboxshadow"}

5. Flint 3 のWeb管理パネルで、**WireGuard Server** ページ上部の **Start** ボタンをクリックしてサーバーを起動します。

    ![start server](https://static.gl-inet.com/docs/router/en/4/tutorials/route_vpn_dns_to_server_upstream_dns/start_server.png){class="glboxshadow"}

6. Slate 7：ファームウェアv4.9以降：Web管理パネルで**VPN** -> **VPN Client Profile**に移動し、右上の**WireGuard**タブを選択します。ファームウェアv4.8以前では、**VPN** -> **WireGuard Client**に移動します。

    **Add Manually** をクリックし、編集済みプロファイルをアップロードします。

    ![upload config](https://static.gl-inet.com/docs/router/en/4/tutorials/route_vpn_dns_to_server_upstream_dns/upload_config.png){class="glboxshadow"}

7. 三点アイコンをクリックし、**Start**を選択して接続します。

    ![start client](https://static.gl-inet.com/docs/router/en/4/tutorials/route_vpn_dns_to_server_upstream_dns/start_client.png){class="glboxshadow"}

    約1分待ちます。ステータス表示が緑色になれば、VPN接続は成功です。

    ![wireguard client connected](https://static.gl-inet.com/docs/router/en/4/tutorials/route_vpn_dns_to_server_upstream_dns/wg_client_connected.png){class="glboxshadow"}

## DNS解決を確認する {#verify-dns-resolution}

VPNクライアントで次のコマンドを実行してDNSトラフィックをキャプチャします。これにより、VPNクライアントのDNSトラフィックがすべてVPNサーバー（この例では `10.0.0.1`）へ送られていることがわかります。

![client dns traffic](https://static.gl-inet.com/docs/router/en/4/tutorials/route_vpn_dns_to_server_upstream_dns/client_dns_traffic.png){class="glboxshadow"}

VPNサーバーで次のコマンドを実行してDNSトラフィックをキャプチャします。これにより、VPNクライアントのDNSトラフィックが最終的に自前のDNSサーバー（この例では `192.168.1.13`）へ送られていることがわかります。

![server dns traffic](https://static.gl-inet.com/docs/router/en/4/tutorials/route_vpn_dns_to_server_upstream_dns/server_dns_traffic.png){class="glboxshadow"}

---

ご不明な点がある場合は、[コミュニティフォーラム](https://forum.gl-inet.com){target="_blank"} または [お問い合わせ](https://www.gl-inet.com/contacts/){target="_blank"} をご利用ください。
