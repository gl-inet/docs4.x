# Tailscale {#tailscale}

Tailscale は、所有しているデバイスやアプリケーションに世界中のどこからでも、安全かつ簡単にアクセスできるようにするVPNサービスです。詳細については、[Tailscale公式サイト](https://tailscale.com/){target="_blank"} を参照してください。

ファームウェア v4.2 以降で利用できる GL.iNetルーターのTailscale機能を使うと、ルーターをTailscaleの仮想ネットワークに参加させることができます。接続後は、ルーター本体だけでなく、WAN側およびLAN側のリソースにもリモートアクセスできます。

**注**:

1. Tailscale は WireGuard をベースとしているため、OpenVPN Client、WireGuard Client、GoodCloud Site to Site、ZeroTier、AstroWarp、GoodPAS のいずれかの機能やサービスと同時に使用すると、ルーティングの競合が発生する可能性があります。これらとの同時使用は推奨されません。

2. この機能は現在ベータ版であり、不具合が含まれる可能性があります。

3. 一部のモデルでは、ファームウェア v4.2 以降を実行していても、メモリ不足のため Tailscale をサポートしていません。

## 対応モデル {#supported-models}

??? "対応モデル"
    - GL-MT6000 (Fortify)
    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-MG1300 (Mango 2)
    - GL-E5800 (Mudi 7)
    - GL-MT5000 (Brume 3)
    - GL-MT3600BE (Beryl 7)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-X2000 (Spitz Plus)
    - GL-B3000 (Marble)
    - GL-MT6000 (Flint 2)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-AX1800 (Flint)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-A1300 (Slate Plus)

??? "非対応モデル"
    - GL-SFT1200 (Opal)
    - GL-MT1300 (Beryl)
    - GL-E750/E750V2 (Mudi)
    - GL-X750/GL-X750V2 (Spitz)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-AP1300 (Cirrus)
    - GL-S1300 (Convexa-S)
    - GL-X300B (Collie)

## Tailscaleネットワークを設定する {#set-up-tailscale-network}

以下は GL-MT3000 を例にした手順です。

1. デバイスをバインドします。

    まずTailscaleアカウントを登録し、テスト用としてスマートフォンやノートPCなどのデバイスを1台または2台、Tailscaleアカウントにバインドしてください。

    バインド後、Tailscale Admin console でデバイスとその状態を確認できます。

    ![tailscale admin console](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_admin_console_1.png){class="glboxshadow"}

2. GL.iNetルーターでTailscaleを有効にします。

    ルーターのWeb管理パネルにログインし、**APPLICATIONS** -> **Tailscale** に移動します。

    ![glinet tailscale disabled](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_disabled.png){class="glboxshadow"}

    Tailscale を有効にして、**Apply** をクリックします。

    ![glinet enable tailscale](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/enable_tailscale.png){class="glboxshadow"}

3. しばらくすると、画面に **Device Bind Link** が表示されます。Device Bind Link をクリックします。

    ![glinet bind link](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_bind_link_1.png){class="glboxshadow"}

    ポップアップウィンドウにTailscaleのリンクが表示されるので、そのリンクをクリックしてTailscaleのWebサイトへ移動し、ログインします。

    ![glinet bind link](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_bind_link_2.png){class="glboxshadow" width=500}

    ログイン後、接続したいデバイスの確認画面が表示されます。**Connect** をクリックします。

    ![tailscale confirm connect device](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_connect_device.png){class="glboxshadow" width=600}

    接続に成功すると、自動的にTailscale Admin consoleへ移動します。GL-MT3000 のIPアドレスが `100.91.130.16` であることが確認でき、このIPを使ってルーターへアクセスできます。

    ![tailscale admin console](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_admin_console_2.png){class="glboxshadow"}

4. 接続を確認します。

    同じTailscaleネットワークに接続されているデバイスでは、次の3つの方法で接続確認ができます。

    * ping コマンドを使用する

        ![ping](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ping.png){class="glboxshadow"}

    * ルーターへSSH接続する

        ![ssh](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ssh.png){class="glboxshadow"}

    * Web管理パネルにアクセスする

        ![web admin panel](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/web_admin_panel.png){class="glboxshadow"}

## WANサブネットを通知する {#advertise-wan-subnets}

**注**: ファームウェア v4.8 以前では、この機能の名称は **Allow Remote Access WAN** です。

このオプションを有効にすると、デバイスの WAN 側リソースへ Tailscale 仮想ネットワーク経由でアクセスできます。ルートは Tailscale Admin Console で承認された後に有効になります。

たとえば、下図の構成でこの機能を有効にすると、Holly のノートPC `gl-inet-07` から `GL-BE9300` のIPアドレス（`192.168.8.1`）へアクセスできます。これは、`GL-BE9300` が `GL-MT3000` の上位デバイスであり、後者が `gl-inet-07` と同じTailscaleネットワークに接続されているためです。

![remote access wan topology](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_access_wan_topology.png){class="glboxshadow gl-70-desktop"}

**Advertise WAN Subnets** の設定手順は次のとおりです。

1. ルーターのWeb管理パネルにログインし、**APPLICATIONS** -> **Tailscale** に移動します。

    **Advertise WAN Subnets** を有効にして、**Apply** をクリックします。

    ![enable remote access wan](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/enable_allow_remote_access_wan.png){class="glboxshadow"}

2. Tailscale Admin console を開くと、GL-MT3000 にサブネットがあることを示すアラートが表示されます。

    GL-MT3000 の右側にある三点アイコンをクリックし、**Edit route settings** を選択します。

    ![tailscale subnet alert](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_subnet_alert_wan.png){class="glboxshadow"}

    ポップアップウィンドウでルーターのWANサブネット（この例では `192.168.8.0/24`）を選択し、**Save** をクリックします。

    ![tailscale enable subnet route 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_enable_subnet_routes_1.png){class="glboxshadow" width=500}

    **GL-MT3000** の下にある **Subnets** ラベルが青色に変わります。

    ![tailscale enable subnet route 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_enable_subnet_routes_2.png){class="glboxshadow"}

3. これで、他のデバイスから GL-BE9300 のIPアドレス（`192.168.8.1`）へアクセスできます。実際には、`192.168.8.0/24` サブネット内のすべてのデバイスへアクセスできます。

    ![tailscale access be9300](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_access_be9300.png){class="glboxshadow"}

## LANサブネットを通知する {#advertise-lan-subnets}

**注**: ファームウェア v4.8 以前では、この機能の名称は **Allow Remote Access LAN** です。

このオプションを有効にすると、デバイスの LAN 側リソースへ Tailscale 仮想ネットワーク経由でアクセスできます。ルートは Tailscale Admin Console で承認された後に有効になります。

たとえば、下図の構成でこのオプションを有効にすると、Holly のノートPC `gl-inet-07` から `GL-MT3000` のIPアドレス（`192.168.8.165`）へアクセスできます。これは、`GL-BE9300` と `gl-inet-07` が同じTailscaleネットワークに接続されているためです。

![remote access lan topology](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_access_lan_topology.png){class="glboxshadow gl-70-desktop"}

**Advertise LAN Subnets** の設定手順は次のとおりです。

1. ルーターのWeb管理パネルにログインし、**APPLICATIONS** -> **Tailscale** に移動します。

    **Advertise LAN Subnets** を有効にして、**Apply** をクリックします。

    ![enable remote access lan](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/enable_allow_remote_access_lan.png){class="glboxshadow"}

2. Tailscale Admin console を開くと、GL-BE9300 にサブネットがあることを示すアラートが表示されます。

    GL-BE9300 の右側にある三点アイコンをクリックし、**Edit route settings** を選択します。

    ![tailscale subnet alert](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_1.png){class="glboxshadow"}

    ポップアップウィンドウでルーターのLANサブネット（この例では `192.168.8.0/24`）を選択し、**Save** をクリックします。

    ![tailscale enable subnet route 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_2.png){class="glboxshadow" width=500}

    **GL-BE9300** の下にある **Subnets** ラベルが青色に変わります。

    ![tailscale enable subnet route 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_3.png){class="glboxshadow"}

3. サブネットルートが承認されると、同じTailscaleネットワーク上の別のデバイスから、`192.168.8.0/24` サブネット内のデバイスへアクセスできます。ただし、アクセス先のデバイスが要求されたサービスを許可している必要があります。

    たとえば、以下のように `192.168.8.165` の GL-MT3000 へSSH接続できます。

    ![tailscale access mt3000](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_access_mt3000.png){class="glboxshadow gl-80-desktop"}

## カスタム出口ノード {#custom-exit-nodes}

デフォルトでは、Tailscale はオーバーレイネットワークとして動作し、Tailscale を実行しているデバイス間の通信のみをルーティングします。Google などのWebサイトを閲覧する際のパブリックインターネットトラフィックは処理しません。

ただし、Tailscale にパブリックインターネットトラフィックもルーティングさせたい場面があります。たとえば、外出先や海外旅行中に、自国からしか利用できないオンラインサービス（銀行など）へアクセスしたい場合、自宅にあるパブリックIPを持つノートPC（`gl-inet-07`）を出口ノードとして設定し、同じ Tailnet 上にある他のデバイス（下図の `GL-BE9300` や `GL-MT3000` など）のトラフィックをそこへ送るようにできます。これにより、すべてのパブリックインターネットトラフィックを出口ノード経由で転送できます。

![exitnode](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/exitnode.png){class="glboxshadow"}

すべてのトラフィックを出口ノード経由にすると、実質的にデフォルトルート（0.0.0.0/0, ::/0）を利用することになり、通常のVPN接続と似た動作になります。

要するに、出口ノードは Tailnet 上のデバイスからの外向きインターネットトラフィックをルーティングする役割を持ち、事実上VPNサーバーのように動作します。出口ノードに接続すると、Tailscale以外のインターネットトラフィックはその設置場所から送信されているように見えるため、地域制限のあるコンテンツへのアクセスやオンラインプライバシーの強化に役立ちます。このトラフィック転送を担当するデバイスを「出口ノード」（exit node）と呼びます。

**注**: ルーターのDNSサーバーがローカルネットワーク内でのみ到達可能なプライベートIPアドレスを使用している場合、出口ノード使用時にインターネット接続を失うことがあります。この場合はルーターにログインし、**NETWORK** -> **DNS** に移動して、8.8.8.8 などのパブリックDNSサーバーを手動で設定してください。

---

以下の例では、GL.iNetルーター **GL-MT3000** と自宅のノートPC **gl-inet-07** が同じ Tailnet 上にあります。

gl-inet-07 を出口ノードとして設定する手順は以下のとおりです。カスタム出口ノードの別の設定方法については、[IPマスカレーディング](#ip-masquerading)を参照してください。

1. ルーターのLANサブネットルートを有効にし、承認します。

    GL-MT3000 のWeb管理パネルで **APPLICATIONS** -> **Tailscale** に移動し、**Advertise LAN Subnets** を有効にして **Apply** をクリックします。

    ![enable remote access lan](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/enable_allow_remote_access_lan.png){class="glboxshadow"}

    Tailscale Admin console を開き、GL-MT3000 の横にある三点アイコンをクリックして **Edit route settings** を選択します。

    ![tailscale edit route settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_subnet_alert_lan.png){class="glboxshadow"}

    ポップアップウィンドウでルーターのLANサブネットルートを承認し、**Save** をクリックします。

    ![tailscale enable subnet route](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_enable_subnet_routes.png){class="glboxshadow" width=500}

2. 出口ノードとして使いたいデバイス（この例では gl-inet-07）で **Run exit node** を選択します。以下は Windows OS での例です。

    ![tailscale windows run exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_run_exit_node.png){class="glboxshadow" width=600}

    次に **Yes** をクリックします。

    ![tailscale windows run exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_run_exit_node_alert.png){class="glboxshadow" width=500}

3. Tailscale Admin console で、gl-inet-07 の右側にある三点アイコンをクリックし、**Edit exit node** を選択します。

    ![tailscale edit route settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_exit_node_alert.png){class="glboxshadow"}

    ポップアップウィンドウで **Allow exit node routing for gl-inet-07** を選択し、**Save** をクリックします。

    ![tailscale use as exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_use_as_exit_node.png){class="glboxshadow" width=500}

4. GL-MT3000 のWeb管理パネルにログインし、**APPLICATIONS** -> **Tailscale** に移動して **Custom Exit Node** を有効にします。

    更新ボタンをクリックし、ドロップダウンメニューから gl-inet-07 のIPアドレスを選択して、**Apply** をクリックします。

    ![glinet tailscale custom exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/custom_exit_node.png){class="glboxshadow"}

    その後、ルーターに接続されたデバイスは出口ノード経由でインターネットへアクセスするようになり、すべてのインターネットトラフィックが出口ノードの場所から送信されているように見えます。

5. **トラブルシューティング**: **Custom Exit Node** を有効にした後、GL.iNet ルーターに接続されたデバイスがインターネットへアクセスできない場合は、Tailscale Admin console でルーターのLANサブネットルートが有効になっているか確認してください。

    以下のような案内が、ルーターのWeb管理パネルに表示される場合があります。

    ![exit node troubleshooting](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/troubleshooting.png){class="glboxshadow"}

    この場合は、上記 **手順1** を参照し、Tailscale Admin console でルーターのサブネットルートを有効にしてください。

## 出口ノードの実行 {#run-exit-node}

**注**: この機能はファームウェア v4.9 で導入されました。

ルーターで出口ノードを実行すると、tailnet 内の他のデバイスがすべての外向きインターネットトラフィックをこのルーターのパブリック IP 経由でルーティングできます。

次のトポロジーでは、ノート PC は Boston にあり、GL-MT3000 ルーターは Hong Kong に設置されています。どちらも同じ Tailscale tailnet に追加されています。GL-MT3000 を出口ノードに設定すると、ノート PC のすべての外向きトラフィックは Hong Kong のこのルーター経由でインターネットへ出て、ノート PC の外部公開 IP は Boston の IP アドレスではなく Hong Kong の IP アドレスとして解決されます。

![topology run exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/topology.png){class="glboxshadow" width=600}

***ヒント**: 認証キーの期限切れによる接続中断を避けるため、出口ノードのキー有効期限を無効にすることを推奨します。*

GL-MT3000 を出口ノードとして設定するには、以下の手順を行います。

1. GL-MT3000 とトラベル用ノート PC を同じ Tailscale tailnet に追加します。

    ![tailnet](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/tailnet.png){class="glboxshadow"}

2. GL-MT3000 の Web 管理パネルで **Run Exit Node** を有効にし、**Apply** をクリックします。

    ![run exit node1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node1.png){class="glboxshadow"}

3. Tailscale Admin Console で、GL-MT3000 の下に "Exit Node" タグが表示されます。

    ![run exit node2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node2.png){class="glboxshadow"}

4. GL-MT3000 の右側にある三点アイコンをクリックし、**Edit exit node** を選択します。

    ![run exit node3](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node3.png){class="glboxshadow"}

5. ポップアップウィンドウで **Allow exit node routing for gl-mt3000** を選択し、**Save** をクリックします。

    ![run exit node4](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node4.png){class="glboxshadow" width=600}

    変更が適用されると、GL-MT3000 の下にある Exit Node ラベルが青色に変わります。

    ![run exit node5](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node5.png){class="glboxshadow"}

6. キーの有効期限を無効にします。

    セキュリティ機能として、ユーザーは各デバイスで定期的に再認証する必要があります。出口ノードの認証キーが期限切れになったときの接続中断を避けるため、出口ノードのキー有効期限を無効にすることを推奨します。キー有効期限の詳細については、[こちら](https://tailscale.com/docs/features/access-control/key-expiry){target="_blank"} を参照してください。

    GL-MT3000 の右側にある三点アイコンをクリックし、**Disable key expiry** を選択します。

    ![disable key expiry1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/disable_key_expiry1.png){class="glboxshadow"}

    設定が適用されると、GL-MT3000 の下に "Expiry disabled" タグが表示されます。

    ![disable key expiry2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/disable_key_expiry2.png){class="glboxshadow"}

7. トラベル用ノート PC の出口ノードとして GL-MT3000 を選択します。

    トラベル用ノート PC で Tailscale を実行します。Tailscale アイコンが右下のシステムトレイに表示されます。

    アイコンを右クリックし、**Exit nodes** をクリックして **gl-mt3000** を選択します。

    ![run exit node6](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node6.png){class="glboxshadow" width=600}

    これで、このトラベル用ノート PC のすべての外向きトラフィックは GL-MT3000 経由でインターネットへ出ます。

8. 接続をテストします。

    1. トラベル用ノート PC で Web ブラウザを開き、[ipcheck.ing](https://ipcheck.ing/){target="_blank"} または他の IP 確認サイトにアクセスします。ページには Tailscale 出口ノードの公開 IP アドレスが表示され、ノート PC が出口ノード経由でインターネットへアクセスしていることを確認できます。この例では Hong Kong にある GL-MT3000 です。

        ![ip hk](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/ip_hk.png){class="glboxshadow"}

    2. `Win+R` を押し、`cmd` と入力してコマンドプロンプトを起動し、`tracert google.com` を実行して外向きトラフィックの経路を確認します。コマンド出力にはインターネットトラフィックのすべてのルーティングホップが表示されます。正しく設定されていれば、以下のように最初のホップに `100.79.239.16`（MT3000 のTailscale IPアドレス）が表示され、外向きインターネットトラフィックがこのルーター経由でルーティングされていることを確認できます。

        ![tracert](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/tracert.png){class="glboxshadow"}

    3. 比較テストのため、出口ノードを切断します。

        右下のシステムトレイにある Tailscale アイコンを右クリックし、**Exit nodes** をクリックして **None** を選択し、出口ノードの使用を停止します。

        ![comparative test](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/comparison_test.png){class="glboxshadow" width=600}

        新しいブラウザタブを開き、[ipcheck.ing](https://ipcheck.ing/){target="_blank"} または任意の IP 確認サービスにアクセスします。今度はノート PC 本来の公開 IP アドレスが表示され、このデバイスがローカルのインターネット接続を使用していることが確認できます。この例では Boston です。

        ![ip boston](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/ip_boston.png){class="glboxshadow"}

詳細は、[Exit Nodes (route all traffic)](https://tailscale.com/kb/1103/exit-nodes/){target="_blank"}を参照してください。

## IPマスカレーディング {#ip-masquerading}

**注**: この機能はファームウェア v4.9 で導入されました。

IPマスカレーディングは、ネットワークアドレスをマスカレードする仕組みです。ルーターでこのオプションを有効にすると、LANクライアントから送信されるパケットの送信元IPアドレスが、ルーターのTailscaleインターフェースのIPアドレスに自動的に書き換えられます。そのため、Tailscaleネットワーク内の他のノードは、サブネットルーターが転送するすべてのトラフィックを、元のLANクライアントではなくルーター自身からのトラフィックとして認識します。

IPマスカレーディングは、次の場合に推奨されます。

- カスタム出口ノードを設定する際に、Tailscale Admin console でサブネットルートを設定せず、より簡単な方法でルーターにすべてのクライアントトラフィックを転送させたい場合。

- LANデバイスにTailscaleをインストールできないものの、ルーター経由でTailscaleネットワークにアクセスする必要がある場合。

以下の例では、GL.iNetルーター GL-BE9300 と GL-MT3000 が同じ Tailnet 上にあります。

![tailnet](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailnet.png){class="glboxshadow"}

GL-BE9300 で **カスタム出口ノード** を設定するには、次の手順を実行します。

1. GL-BE9300 の Web 管理パネルにログインし、**APPLICATIONS** -> **Tailscale** に移動して **IP Masquerading** を有効にし、**Apply** をクリックします。

    ![iP masquerading](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/ip_masquerading.png){class="glboxshadow"}

    IPマスカレーディングを有効にすると、Tailscale Admin console でサブネットルートを設定する必要はありません。ルーターに接続されたLANクライアントは、ルーターのTailscale仮想IP経由でTailscaleネットワークに直接アクセスできます。

    この例では、GL-BE9300（100.90.133.4）と GL-MT3000（100.79.239.16）に Tailscale 仮想IPがあります。PCが GL-BE9300 に接続されている場合、GL-BE9300 の Tailscale インターフェースIPを送信元アドレスとして使用して、GL-MT3000 の Web管理パネルに直接アクセスできます。

    ![test iP masquerading](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/test_ip_masquerading.png){class="glboxshadow"}

2. 出口ノードとして使用するデバイス（この例では GL-MT3000）を選択し、**Run exit node** を有効にします。

    ![run exit node 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/run_exit_node_1.png){class="glboxshadow"}

    次に **Apply** をクリックします。

    ![run exit node 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/run_exit_node_2.png){class="glboxshadow"}

3. Tailscale Admin console で、GL-MT3000 を出口ノードとして設定します。

    GL-MT3000 の右側にある三点アイコンをクリックし、**Edit exit node** を選択します。

    ![tailscale exit node 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_1.png){class="glboxshadow"}

    ポップアップウィンドウで **Allow exit node routing for gl-mt3000** を選択し、**Save** をクリックします。

    ![tailscale exit node 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_2.png){class="glboxshadow" width=600}

    変更が適用されると、GL-MT3000 の下にある Exit Node ラベルが青色に変わります。

    ![tailscale exit node 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_3.png){class="glboxshadow"}

4. 出口ノードの認証キーが期限切れになったときの接続中断を避けるため、**Disable Key Expiry** を有効にできます。

    ![disable key expiry 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/disable_key_expiry_1.png){class="glboxshadow"}

    設定が適用されると、GL-MT3000 の下に "Expiry disabled" タグが表示されます。

    ![disable key expiry 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/disable_key_expiry_2.png){class="glboxshadow"}

5. GL-BE9300 の Web 管理パネルに戻り、**APPLICATIONS** -> **Tailscale** に移動して **Custom Exit Nodes** を有効にします。更新ボタンをクリックし、ドロップダウンメニューからGL-MT3000のIPアドレスを選択して、**Apply** をクリックします。

    ![custom exit nodes 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/custom_exit_nodes_1.png){class="glboxshadow"}

設定後、GL-BE9300に接続されたデバイスは、出口ノードのGL-MT3000経由でトラフィックをルーティングしてインターネットにアクセスします。すべてのインターネットトラフィックは、出口ノードの所在地から送信されたように見えます。

---

ご不明な点がある場合は、[コミュニティフォーラム](https://forum.gl-inet.com){target="_blank"} または [お問い合わせ](https://www.gl-inet.com/contacts/){target="_blank"} をご利用ください。
