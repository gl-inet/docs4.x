# GL.iNetルーターでOpenVPN TAP-S2Sモードを有効にする方法 {#how-to-enable-openvpn-tap-s2s-mode-on-glinet-routers}

OpenVPNのTAP-S2S（サイトツーサイト）モードは、OpenVPNトンネルを通じて2台のGL.iNetルーターのLANを接続します。

TAP-S2Sは、次のような場合に便利です。

- 2つの独立したLANを接続し、両方のLANのデバイスが相互に通信できるようにする。
- クライアントLANのインターネットトラフィックをサーバールーター経由でルーティングする。

このチュートリアルでは、**GL-MT6000**をOpenVPNサーバールーター、**GL-X3000**をOpenVPNクライアントルーターとして使用します。

## TAP-S2SとTUNモード {#tap-s2s-vs-tun-mode}

OpenVPNでは、TAPはレイヤー2のイーサネットブリッジを使用し、TUNはレイヤー3のIPルーティングを使用します。

それぞれのネットワークトポロジーは次のとおりです。

![TAP-S2Sのネットワークトポロジー](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/tap_s2s_topology.png){class="glboxshadow"}  
<small>（TAP-S2Sのネットワークトポロジー）</small>

![TUNのネットワークトポロジー](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/tun_topology.png){class="glboxshadow"}  
<small>（TUNのネットワークトポロジー）</small>

主な違いは次のとおりです。

| 動作 | TAP-S2Sモード | TUNモード |
|---|---|---|
| GL-X3000のLANからGL-MT6000の管理パネルにアクセス | 仮想IPアドレスを使用しない | 仮想IPアドレスを使用する |
| GL-X3000のLANからGL-X3000の管理パネルにアクセス | 仮想IPアドレスを使用する | 仮想IPアドレスを使用しない |
| GL-X3000のLANから、対象デバイスのIPを使ってGL-MT6000のLAN上のデバイスにアクセス | 直接アクセス可能 | 追加のルーティングまたは設定が必要 |
| GL-X3000のネットワークからのインターネットアクセス | トラフィックはGL-MT6000を経由する | トラフィックはGL-X3000のインターネット接続を直接使用する |
| クライアントネットワークに適用されるVPNポリシー | GL-MT6000のポリシーが適用される | GL-X3000のポリシーを適用できる |

2つのLAN間で直接通信する必要がある場合は、TAP-S2Sを選択してください。ルーティングによるVPNアクセスと、クライアント側の独立したネットワークポリシーが必要な場合は、TUNモードを選択してください。

## 前提条件 {#prerequisites}

開始前に、次の条件を確認してください。

- 両方のルーターでファームウェアv4.5以降を使用する必要があります。互換性を高め、最新の修正を利用するため、両方のルーターを最新のファームウェアに更新してください。
- サーバールーターにはパブリックIPアドレスが必要です。
- サーバールーターでOpenVPNサーバーを実行する必要があります。
- クライアントルーターでOpenVPNクライアントを実行する必要があります。
- 両方のルーターがインターネットに接続されていることを確認してください。

## OpenVPNサーバーの設定 {#set-up-openvpn-server}

1. GL-MT6000のWeb管理パネルにログインし、**VPN** -> **OpenVPN Server**に移動します。

2. デバイスモードとして**TAP-S2S**を選択し、**Apply**をクリックします。

    ![TAP-S2Sモードの選択](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/select_mode.png){class="glboxshadow"}

3. OpenVPN Serverページの下部にある**Export Client Configuration**をクリックします。

    ![クライアント設定のエクスポート](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/export_config1.jpg){class="glboxshadow"}

    ポップアップウィンドウで**Export**をクリックし、後で使用するクライアント設定ファイルをダウンロードします。

    ![クライアント設定のダウンロード](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/export_config2.jpg){class="glboxshadow"}

    !!! Tip "ヒント"

        1. 上に表示されるアドレスは、VPN設定で使用されるサーバーアドレスです。サーバーのパブリックIPアドレス、DDNSドメイン、または現在のWAN IPを使用できます。

        2. サーバーのパブリックIPが頻繁に変わる場合は、DDNSを有効にして、DDNSドメインをサーバーアドレスとして使用できます。

        3. ファームウェアv4.8以降では、パブリックIP、DDNSドメイン、現在のWAN IPからサーバーアドレスを指定できます。変更すると、設定ファイル内のサーバーアドレスも同時に更新されます。

4. 右上の**Start**をクリックしてサーバーを起動します。

    ![サーバーの起動](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/server_start.png){class="glboxshadow"}

## OpenVPNクライアントの設定 {#set-up-openvpn-client}

1. GL-X3000のWeb管理パネルにログインし、**VPN** -> **VPN Client Profile**に移動して、右上の**OpenVPN**タブを選択します。ファームウェアv4.8以前では、**VPN** -> **OpenVPN Client**に移動します。

2. **Add Manually**をクリックします。

    ![クライアントの手動追加](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_add_manually.png){class="glboxshadow"}

3. 左側のサイドバーにグループが自動作成されます。グループに分かりやすい名前を付け、チェックマークのアイコンをクリックします。

    右側のアップロード領域に設定ファイルをアップロードします。

    ![設定のアップロード](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/upload_config.png){class="glboxshadow"}

    設定ファイルが検証に合格するまで待ち、**Apply**をクリックします。

    ![アップロードした設定の適用](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/upload_config_apply.png){class="glboxshadow"}

4. 設定ファイルがこのクライアントルーターにアップロードされます。右側の3点アイコンをクリックし、**Start**をクリックして接続を開始します。

    ![接続の開始](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_start.png){class="glboxshadow"}

## 接続の確認 {#verify-the-connection}

TAP-S2S接続が確立すると、クライアントルーターのメインLANがサーバールーターのLANにブリッジ接続されます。IPアドレスを自動取得するよう設定されたデバイスは、サーバールーターのDHCPサーバーからアドレスを取得するはずです。

次の方法で接続を確認できます。

??? note "VPNの状態を確認する"

    クライアントルーターで**VPN** -> **VPN Dashboard**に移動し、OpenVPN接続がアクティブであることを確認します。

??? note "クライアントルーターのIPアドレスを確認する"

    TAP-S2Sが接続されると、クライアントルーターのIPアドレスが変わります。新しいIPアドレスを調べるには、サーバールーターのWeb管理パネルにログインし、**Clients**に移動します。

    以下のようにクライアントルーターを見つけ、割り当てられたIPアドレスを確認します。

    ![クライアントの新しいIPアドレス](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_new_ip.png){class="glboxshadow"}

    次のいずれかが発生すると、クライアントルーターは以前のネットワーク状態に戻り、元のIPアドレスが復元されます。

    - サーバールーターのネットワーク接続が失われた場合。
    - サーバールーターのWeb管理パネルでOpenVPNサーバーを無効にした場合。
    - クライアントルーターのWeb管理パネルでOpenVPNクライアントを無効にした場合。

??? note "接続されたデバイスのネットワーク設定を確認する"

    クライアントルーターのメインLANに接続されたコンピューターで、IPアドレス、サブネットマスク、デフォルトゲートウェイを確認します。

    コンピューターにはサーバールーターのLANサブネット内のIPアドレスが割り当てられ、デフォルトゲートウェイとしてサーバールーターのLAN IPアドレスが使用されるはずです。

    コンピューターにクライアントルーターの元のサブネットのアドレスが残っている場合は、ネットワークに再接続するか、DHCPリースを更新してください。

??? note "2つのサイト間のアクセスをテストする"

    クライアントルーターのLANに接続されたデバイスから、対象デバイスのIPアドレスを使用してサーバールーターのLAN上のデバイスにアクセスします。たとえば、NASのWebインターフェースや、利用可能な別のローカルサービスを開きます。

    逆方向でもテストを繰り返し、双方向のアクセスを確認します。

    対象デバイスがICMPエコー要求を許可している場合は、`ping`も使用できます。対象デバイスのファイアウォールがこれらの要求をブロックする場合があるため、pingの失敗だけでVPNの問題と判断することはできません。

## 制限事項 {#limitations}

TAP-S2Sは**Global Proxy**モードのみをサポートします。TAP-S2Sが有効な間は、クライアントルーターに設定されたVPNポリシーは適用されません。クライアントネットワークのインターネットトラフィックは、サーバールーターに設定されたVPNポリシーに従います。

TAP-S2SモードでOpenVPNトンネルが確立されると、クライアントルーターでは次の機能を使用できません。

- VPN server
- AdGuard Home
- Parental Control
- ZeroTier
- Tailscale
- Tor
- Firewall
- Multi-WAN
- LAN
- DNS
- Network Mode
- IPv6
- MAC Address
- Drop-in Gateway
- IGMP Snooping

---

ご不明な点がある場合は、[コミュニティフォーラム](https://forum.gl-inet.com){target="_blank"} または [お問い合わせ](https://www.gl-inet.com/contacts/){target="_blank"} をご利用ください。
