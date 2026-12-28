# Slate 7 Pro (GL-BE10000) ユーザーガイド {#slate-7-pro-gl-be10000-user-guide}

## 製品概要 {#product-overview}

Slate 7 Pro (GL-BE10000) は、トライバンド Wi-Fi 7 対応のポータブルトラベルルーターです。Slate 7 (GL-BE3600) の上位モデルとして、上面に大型タッチスクリーンを搭載し、1GB DDR4 RAM と 512MB NAND フラッシュストレージにより、安定した動作とプラグイン互換性を実現します。WireGuard® は最大 1,100 Mbps、OpenVPN-DCO は最大 1,000 Mbps の高速 VPN に対応し、2× 2.5G Ethernet ポート（1 WAN + 1 LAN）、1× USB-C 3.0 ポート、PD 給電を備えているため、旅行やモバイル用途でも高い接続性と利便性を提供します。

![gl-be10000 interface](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/hardware/be10000_interface.png){class="glboxshadow"}

## パッケージ内容 {#package-contents}

パッケージには以下が含まれます。

- 1 x Slate 7 Pro (GL-BE10000)
- 1 x ユーザーマニュアル
- 1 x サンキューカード
- 1 x Ethernet ケーブル
- 1 x 電源ケーブル
- 1 x 電源アダプター
- 4 x 変換プラグ（US / EU / UK / AU）

![package contents](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/unboxing.png){class="glboxshadow"}

Slate 7 Proの開封動画を以下でご覧いただけます。

<iframe width="560" height="315" src="https://www.youtube.com/embed/zNxb5gl2tfg" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## タッチスクリーン {#touchscreen}

| 画面表示 | 説明 |
| :------- | :--- |
| ![booting](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/power_on.png){width="500"} | 起動中 |
| ![set admin password](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/set_admin.png){width="400"} | 管理者パスワードを設定 |
| ![set Wi-Fi](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/set_wifi.png){width="400"} | Wi-Fi を設定 |
| ![home](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/home.png){width="400"} | ホーム画面<br>**左側**: システム時刻、ネットワーク速度、および Wi-Fi、Clients、VPN、その他の機能へのショートカット。<br>**右側**: Ethernet、Repeater、Tethering、Cellular の 4 つの接続モード |
| ![internet](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/touchscreen/internet.png){width="400"} | ネットワーク状態<br>**青**: アクティブ / インターネットに接続済み<br>**黄**: 接続中 / ネットワーク障害<br>**白**: 非アクティブな接続 |

## Slate 7 Pro の設定方法 {#how-to-set-up-slate-7-pro}

### 1. 電源を入れる {#1-power-on}

2 ピース構成の電源アダプターを組み立てます。ルーターに接続し、コンセントに差し込みます。自動的に起動します。

### 2. デバイスを接続する {#2-connect-device}

デバイス（パソコン、ノート PC、スマートフォンなど）を Wi-Fi または Ethernet でルーターに接続します。

- Ethernet

    Ethernet ケーブルを使用して、デバイスをルーターの LAN ポートに接続します。

- Wi-Fi

    デバイスで利用可能なネットワーク一覧からルーターの Wi-Fi ネットワーク名を探し、パスワードを入力して接続します。デフォルトのネットワーク名（SSID）とパスワードは、ルーターのラベルに記載されています。

### 3. Web 管理パネルにログインする {#3-log-in-to-web-admin-panel}

Web ブラウザーを開き、アドレスバーに `192.168.8.1` を入力してログインします。言語を選択し、管理者パスワードを設定してから **Apply** をクリックします。

### 4. インターネットを設定する {#4-internet-setup}

対応しているインターネット接続方式（Ethernet、Repeater、Tethering、Cellular）のいずれかで Slate 7 Pro を設定します。[Multi-WAN](../../interface_guide/multi-wan.md) 機能を使用する場合は、複数のインターネット接続を設定してください。
=== "Ethernet"

    ![Ethernet Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/internet/be10000_ethernet.jpg){class="glboxshadow"}

    1. Slate 7 Pro の WAN ポートを Ethernet ケーブルで上位機器（ISP モデム、ネットワークスイッチ、壁面 Ethernet ジャックなど）に接続します。
    2. Slate 7 Pro は IP アドレス、ゲートウェイ、DNS サーバーなどのネットワークパラメーターを自動取得し、Ethernet 接続を確立します。
    3. インターネット接続に成功すると、タッチスクリーンのホーム画面にあるEthernetセクションが青色（アクティブ）になります。タッチスクリーンでEthernetをタップするか、Web管理パネルにログインして接続の詳細を確認できます。

=== "Repeater"

    ![Repeater Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/internet/be10000_repeater.jpg){class="glboxshadow"}

    1. タッチスクリーンで **Repeater** をタップします。利用可能な Wi-Fi ネットワークのスキャンが始まります。
    2. Slate 7 Pro で中継したい Wi-Fi ネットワークを選択します。
    3. パスワードを入力して **Apply** をタップします。
    4. インターネット接続に成功すると、タッチスクリーンのホーム画面にあるRepeaterセクションが青色（アクティブ）になります。タッチスクリーンでRepeaterをタップするか、Web管理パネルにログインして接続の詳細を確認できます。

=== "Tethering"

    ![Tethering Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/internet/be10000_tethering.jpg){class="glboxshadow"}

    1. モバイルデバイス（スマートフォンや USB ドングルなど）を USB ケーブルでルーターの USB ポートに接続します。
    2. モバイルデバイスの設定で **USB Tethering** または **Personal Hotspot** を有効にします。iPhone を使用している場合は、表示されたら **Trust This Device** をタップしてください。
    3. Slate 7 Proのタッチスクリーンで**Tethering**を選択し、**Connect**をタップします。ルーターがデバイスへ接続します。
    4. インターネット接続に成功すると、タッチスクリーンのホーム画面にあるTetheringセクションが青色（アクティブ）になります。タッチスクリーンでTetheringをタップするか、Web管理パネルにログインして接続の詳細を確認できます。

    **注：** 接続に失敗する場合は、9V/3Aまたは12V/2.5Aに対応したUSB PDアダプターを使用していることを確認してください。電力が不足すると、USBポートから接続デバイスに正常に給電できないことがあります。その後、上記の手順を繰り返すか、Web管理パネルにログインしてTethering接続の状態を確認してください。

=== "Cellular"

    ![cellular connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be10000/internet/be10000_cellular.jpg){class="glboxshadow"}

    1. セルラー USB モデムを Slate 7 Pro の USB ポートに接続します。USB モデムの回線を、接続されているすべてのデバイスで共有したい場合に便利です。
    2. インターネット接続に成功すると、タッチスクリーンのホーム画面にあるCellularセクションが青色（アクティブ）になります。タッチスクリーンでCellularをタップするか、Web管理パネルにログインして接続の詳細を確認できます。

---

以下のセクションでは、Slate 7 ProのWeb管理パネルの左側ナビゲーションバーにある各メニューを説明します。

## インターネット {#internet}

Web管理パネルの左側で、**INTERNET**に移動します。

このページには、ルーターのインターネット接続状態、Wi-Fiの状態、接続デバイス数が表示されます。また、ルーターのモデルに応じて最大4種類のインターネット接続方法（Ethernet、Repeater、Tethering、Cellular）を設定できます。Setup Wizardを使用すると、案内に従ってインターネット接続を設定できます。 詳細は、[Internet](../../interface_guide/internet.md)を参照してください。

## Wireless {#wireless}

Web管理パネルの左側で、**WIRELESS**に移動します。

Wireless ページでは、6GHz、5GHz、2.4GHz Wi-Fi ネットワークの設定を構成できます。Wi-Fi の有効化、TX 電力の設定、Wi-Fi 名（SSID）の指定、ランダム BSSID の有効化、Wi-Fi セキュリティモードとパスワードの選択、SSID 表示設定、Wi-Fi モード、帯域幅、チャネルの選択などが含まれます。

さらに、Slate 7 Pro は MLO Wi-Fi（Multi-Link Operation）にも対応しており、複数の無線ネットワークを同時に組み合わせることで、より高い帯域幅と信頼性の高い接続を実現できます。

Wireless の設定については、[Wireless](../../interface_guide/wireless.md) を参照してください。

## Clients {#clients}

Web管理パネルの左側で、**CLIENTS**に移動します。

Clients ページには、接続中のデバイスに関する情報が表示されます。各クライアントについて、名前、IP アドレス、MAC アドレス、ダウンロード速度、アップロード速度、合計トラフィックを確認でき、クライアントをブロックしたり、その他の操作を実行したりできます。

Clients の設定については、[Clients](../../interface_guide/clients.md) を参照してください。

## クラウドサービス {#cloud-services}

Web管理パネルの左側で、**CLOUD SERVICES**に移動します。

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} は、GL.iNet ルーターへ簡単にリモートアクセスして管理できるクラウドサービスです。

    GoodCloud の設定については、[GoodCloud](../../interface_guide/cloud.md) を参照してください。

=== "AstroWarp"

    AstroWarp は、GL.iNet ルーターに統合された高度なネットワーク機能です。登録やログインなしで自宅ネットワークへシームレスにリモートアクセスでき、トラフィック難読化を内蔵した AmneziaWG プロトコルにより、どこからでも安定かつ安全な接続を実現します。AstroWarp ネットワークは GL.iNet ルーターの管理パネルから直接設定できます。ルーター同士をアクセスコードでペアリングするだけで、トラベルルーターを自宅ネットワークへ数秒で安全に接続できます。

    AstroWarp の設定については、[AstroWarp](../../interface_guide/astrowarp.md) を参照してください。

## VPN {#vpn}

Web管理パネルの左側で、**VPN**に移動します。

VPN（仮想プライベートネットワーク）は、デバイスとVPNサーバーの間に安全な暗号化トンネルを作成します。VPNクライアントのプライバシーとセキュリティを強化し、VPNサーバー側のリモートネットワークへのアクセスを可能にします。

OpenVPN は、仮想プライベートネットワークの技術を使用して、安全なサイトツーサイト接続やポイントツーポイント接続を確立するオープンソースのVPNプロトコルです。

WireGuard® は、最先端の暗号技術を使用する、シンプルで高速な最新のVPNです。IPSec よりも高速で、シンプルかつ軽量で使いやすく、複雑な設定の手間を減らすことを目指しています。

以下のタブをクリックすると、GL.iNetルーターのVPN機能を確認できます。

=== "VPN Dashboard"

    VPN Dashboard には、ルーティングルール、接続先サーバー、トラフィック統計、クライアント仮想IP、接続ログなどのVPN接続情報が表示されます。また、VPNキルスイッチ、IPマスカレーディング、MTUなどの詳細設定も行えます。詳細は、[VPN Dashboard](../../interface_guide/vpn_dashboard.md)を参照してください。

=== "OpenVPN Client"

    OpenVPN Client ページでは、統合されているVPNサービス NordVPN にログインし、VPN接続に使用するプロファイルを簡単にダウンロードできます。他のVPNサービスを契約している場合は、設定ファイルを手動でアップロードすることもできます。詳細は、[OpenVPN Client](../../interface_guide/openvpn_client.md)を参照してください。

=== "OpenVPN Server"

    OpenVPN Server ページでは、ルーターをOpenVPNサーバーとして設定できます。トンネルIP、通信プロトコル、待受ポート、認証方法などのパラメーターを変更する場合は、クライアントの接続に使用する設定ファイルをエクスポートする前に、このページで直接設定できます。詳細は、[OpenVPN Server](../../interface_guide/openvpn_server.md)を参照してください。

=== "WireGuard Client"

    WireGuard Client ページでは、統合されている一部のVPNサービスにログインし、VPN接続に使用するプロファイルを簡単にダウンロードできます。他のVPNサービスを契約している場合は、設定ファイルを手動でアップロードすることもできます。詳細は、[WireGuard Client](../../interface_guide/wireguard_client.md)を参照してください。

=== "WireGuard Server"

    WireGuard Server ページでは、ルーターをWireGuardサーバーとして設定できます。Tunnel IP、Listen Port、PrivateKey&PublicKeyなどのパラメーターを変更する場合は、クライアントの接続に使用する設定ファイルをエクスポートする前に、このページで直接設定できます。詳細は、[WireGuard Server](../../interface_guide/wireguard_server.md)を参照してください。

## ネットワーク {#network}

Web管理パネルの左側で、**NETWORK**に移動します。

=== "Multi-WAN"

    Multi-WAN は、ルーターに複数のインターネット接続（Cellular、Repeater、Ethernet など）を同時に設定できるネットワーク機能です。現在のインターネット接続に障害が発生すると、ルーターは自動的に別のインターネット接続へ切り替え、安定したインターネットアクセスを維持します。

    Multi-WAN の設定については、[Multi-WAN](../../interface_guide/multi-wan.md) を参照してください。

=== "LAN"

    LAN（Local Area Network）は、自宅やオフィスなどの限られた範囲内でコンピューターやデバイスを接続するネットワークです。高速なデータ転送とリソース共有を可能にし、デバイス同士が効率的に通信できます。

    LANの設定については、[LAN](../../interface_guide/lan.md)を参照してください。

=== "Guest Network"

    ゲストネットワークでは、IPv4 プライベートアドレス範囲 192.168.0.0/16、172.16.0.0/12、または 10.0.0.0/8 内でサブネットを設定し、ゲートウェイやネットマスク IP アドレスを指定し、AP 分離などのセキュリティ設定を構成できます。

    ゲストネットワークの設定については、[Guest Network](../../interface_guide/guest_network.md) を参照してください。

<br>

=== "DNS"

    DNSページでは、カスタムDNSサーバーの設定、DNSリバインディング攻撃対策の有効化、すべてのクライアントのDNS設定の上書き、およびカスタムDNSによるVPN DNSの上書きの許可を設定できます。上流デバイスから自動的に取得したDNSサーバーを使用するか、カスタムDNSサーバーを手動で指定できます。

    DNS の設定については、[DNS](../../interface_guide/dns.md) を参照してください。

=== "Ethernet Port"

    Ethernet Portページでは、Ethernetポートの役割（WAN/LAN）を管理し、WANインターフェースのMACモードとMACアドレスを指定して、ネゴシエートされたネットワークポート速度を確認できます。

    Ethernet ポートの管理については、[Ethernet Port](../../interface_guide/ethernet_port.md) を参照してください。

=== "IPv6"

    IPv6（Internet Protocol version 6）は、IPv4 を置き換えるために設計された最新のインターネットプロトコルです。非常に大きなアドレス空間を提供し、インターネットに接続されるデバイス数の増加に対応するために不可欠な、ほぼ無制限の一意な IP アドレスを利用できます。

    IPV6 の設定については、[IPV6](../../interface_guide/ipv6.md) を参照してください。

<br>

=== "IGMP Snooping"

    IGMP スヌーピングは、Ethernet スイッチでマルチキャストトラフィックを管理・制御するためのネットワーク最適化技術です。

    IGMP スヌーピングの設定については、[IGMP Snooping](../../interface_guide/igmp_snooping.md) を参照してください。

=== "Network Mode"

    ネットワークモードとは、さまざまなネットワーク導入要件に対応するためにルーターが担う動作上の役割や機能を指します。ルーターの一般的なネットワークモードには、ルーターモード、エクステンダーモード、アクセスポイントモードがあります。

    ネットワークモードの設定については、[Network Mode](../../interface_guide/network_mode.md) を参照してください。

=== "Drop-in Gateway"

    Drop-in Gatewayは、既存のメインルーターを交換または再設定せずに機能を拡張できる柔軟な機能です。GL.iNetルーターをDrop-in Gatewayとして設定することで、既存のネットワークへAdGuard Home、VPN、暗号化DNSなどの高度な機能を追加できます。 詳細は、[Drop-in Gateway](../../interface_guide/drop-in_gateway.md)を参照してください。

=== "Network Acceleration"

    ネットワークアクセラレーションは、CPU 負荷を軽減し、トラフィックパケット転送を高速化できます。

    ネットワークアクセラレーションの設定については、[Network Acceleration](../../interface_guide/network_acceleration.md) を参照してください。

## フロー制御 {#flow-control}

Web管理パネルの左側で、**FLOW CONTROL**に移動します。

=== "DPI Engine"

    DPI（Deep Packet Inspection）は、インテリジェントなネットワーク管理を支える中核機能です。従来のルーターが送信元または宛先アドレスの識別にとどまるのに対し、パケットペイロードを詳細に解析し、シグネチャライブラリとの照合によってユーザーがアクセスしているアプリケーションや Web サイトを正確に識別できます。これにより、より細かなトラフィック分類と制御が可能になります。

    [Netify](https://www.netify.ai/){target="_blank"} と統合された GL.iNet の DPI 機能は、軽量な組み込みプラグインを採用して効率的な展開を実現しています。Netify のオンライン更新シグネチャデータベースにより、より正確かつ効率的なネットワーク管理を行えます。 詳細は、[DPI Engine](../../interface_guide/dpi_engine.md)を参照してください。

=== "Data Statistics"

    Data Statistics は、アプリケーション別にネットワーク使用量を分類して可視化するインテリジェントなトラフィック分析ダッシュボードです。リアルタイムおよび履歴トラフィックを監視し、ネットワークの状況把握と制御に役立ちます。 詳細は、[Data Statistics](../../interface_guide/data_statistics.md)を参照してください。

=== "Content Filter"

    Content Filter は、DPI ベースの分類により、有害または悪意のある Web サイトを自動的にブロックするオンライン安全機能です。ネットワークをクリーンで安全な状態に保つのに役立ちます。 詳細は、[Content Filter](../../interface_guide/content_filter.md)を参照してください。

<br>

=== "Parental Control"

    Parental Control は、子どものデバイスを管理・制御するための機能です。スクリーンタイムの制限や、特定コンテンツへのアクセス制限などが含まれます。 詳細は、[Parental Control](../../interface_guide/parental_control.md)を参照してください。

=== "QoS"

    QoS（Quality of Service）は、ネットワーク混雑時にビデオ通話やゲームなどの重要な通信を優先し、帯域配分を最適化することで、遅延を減らしてネットワーク全体のパフォーマンスを向上させます。これはローカルクライアントトラフィックと VPN クライアントトンネルトラフィックに適用されますが、ルーターが VPN サーバーとして受信するトラフィックには適用されません。 詳細は、[QoS](../../interface_guide/qos.md)を参照してください。

=== "SQM"

    SQM（Smart Queue Management）は、ルーターのネットワークトラフィックをインテリジェントに管理し、遅延やバッファブロートを最小限に抑えることで、ゲームや音声通話をより滑らかにします。 詳細は、[SQM](../../interface_guide/sqm.md)を参照してください。

## セキュリティ {#security}

Web管理パネルの左側で、**SECURITY**に移動します。

=== "Port Forwarding"

    ポートフォワーディングにより、インターネット上のリモートサーバーやデバイスが、プライベートネットワーク内のデバイスへアクセスできるようになります。 詳細は、[Port Forwarding](../../interface_guide/port_forwarding.md)を参照してください。

=== "Admin Access"

    Admin Accessでは、不正アクセスからネットワークとルーターを保護するための各種セキュリティ設定を行えます。このページには次の項目があります。

    * Local Access Control: ローカルネットワークに接続されたデバイスから、ルーターのインターフェースへのアクセスを管理・制限します。
    * Remote Access Control: インターネット経由でリモートからルーターのインターフェースへのアクセスを構成・制限し、外部からの脅威に対するセキュリティを強化します。
    * Open Ports on Router: ルーター上で開放するポートを管理し、潜在的な脆弱性や不正アクセスのリスクを抑えます。

    詳細は、[Admin Access](../../interface_guide/admin_access.md)を参照してください。

=== "NAT Mode"

    NAT Mode ページでは、Full Cone NAT と SIP ALG（Application Layer Gateway）機能の有効 / 無効を切り替えられます。 詳細は、[NAT Mode](../../interface_guide/nat_settings.md)を参照してください。

## アプリケーション {#applications}

Web管理パネルの左側で、**APPLICATIONS**に移動します。

=== "Plug-ins"

    プラグインは、既存のプログラムへ特定の機能を追加し、カスタマイズや機能拡張を可能にするソフトウェアコンポーネントです。

    プラグインの設定については、[Plug-ins](../../interface_guide/plugins.md) を参照してください。

=== "Dynamic DNS"

    Dynamic DNS（DDNS）は、ドメインに関連付けられた IP アドレスをリアルタイムで自動検出して更新します。ドメイン名をルーターの動的なパブリックIPアドレスに対応付けるため、固定IPアドレスがなくてもネットワークにリモートアクセスできます。

    Dynamic DNS の設定については、[Dynamic DNS](../../interface_guide/ddns.md) を参照してください。

=== "Network Storage"

    ネットワークストレージは、複数のユーザーやデバイスがネットワーク経由でファイルへアクセスし、共有できる集中型のデータ保存ソリューションです。

    ネットワークストレージの設定については、[Network Storage](../../interface_guide/network_storage.md) を参照してください。

<br>

=== "AdGuard Home"

    AdGuard Home は、家庭内ネットワーク全体で広告やトラッカーをブロックするソリューションであり、接続されたすべてのデバイスに対して不要なコンテンツをフィルタリングする DNS サーバーとして動作します。

    AdGuard Home の設定については、[AdGuard Home](../../interface_guide/adguardhome.md) を参照してください。

=== "Tailscale"

    Tailscale は、どこからでもデバイスやアプリケーションへアクセスできる VPN サービスです。

    Tailscale の設定については、[Tailscale](../../interface_guide/tailscale.md) を参照してください。

=== "ZeroTier"

    ZeroTier は、インターネット上に安全な仮想ネットワークを構築し、デバイスを同一のローカルネットワークにあるかのように接続できるソフトウェア定義ネットワーキングソリューションです。

    ZeroTier の設定については、[ZeroTier](../../interface_guide/zerotier.md) を参照してください。

=== "Tor"

    Tor（The Onion Router）は、匿名通信を実現するプライバシー重視のネットワークです。インターネットトラフィックを複数のボランティア運用ノード経由で中継することで、ユーザーの位置情報や利用状況を追跡しにくくします。

    Torの設定方法は[Tor](../../interface_guide/tor.md)を参照してください。

## システム {#system}

Web管理パネルの左側で、**SYSTEM**に移動します。

=== "Overview"

    Overview ページでは、ルーターの現在の状態やパフォーマンス指標を一目で確認できます。主な内容は以下のとおりです。

    * CPU Average Load: ルーター CPU の平均負荷を監視し、性能評価やボトルネック特定に役立ちます。
    * Memory Usage: ルーターで使用中のメモリ量を確認し、リソース管理に役立てられます。
    * Flash Usage: フラッシュストレージの使用状況を確認し、ファームウェアや設定データのための十分な空き容量を確保できます。
    * Device Info: 稼働時間、ホスト名、モデル、アーキテクチャ、OpenWrt バージョン、カーネルバージョン、デバイス ID、デバイス MAC、デバイス S/N などの詳細情報を確認できます。
    * External Storage: USB ドライブや TF カードなど、接続された外部ストレージデバイスの状態を確認できます。

    これらの機能により、ルーターの動作を効果的に管理・監視できます。 詳細は、[Overview](../../interface_guide/system_overview.md)を参照してください。

=== "Admin Password"

    Admin Passwordページでは、ルーターの管理インターフェース用パスワードを管理し、許可されたユーザーだけが設定を変更できるようにします。 詳細は、[Admin Password](../../interface_guide/admin_password.md)を参照してください。

=== "Upgrade"

    Upgrade ページでは、ルーターのファームウェアを最新バージョンへ更新できます。これにより、パフォーマンス、セキュリティ、新機能を改善できます。このページには次の 2 つのアップグレード方法があります。

    * Firmware Online Upgrade: メーカーのサーバーで最新のファームウェアバージョンを自動的に確認します。オンラインで利用できる場合はインストールできます。
    * Firmware Local Upgrade: コンピューターからファームウェアファイルを手動でアップロードし、アップグレードするバージョンやタイミングを管理できます。

    詳細は、[Upgrade](../../interface_guide/upgrade.md)を参照してください。

<br>

=== "Scheduled Tasks"

    Scheduled Tasks ページでは、あらかじめ設定したスケジュールに基づいて、さまざまなルーター機能を自動化できます。主な機能は次のとおりです。

    * LCD Display Schedule: ルーターの LCD 画面を自動的にオン / オフするスケジュールを設定し、特定時間帯の光を抑えられます。
    * Schedule Reboot: 指定した間隔でルーターを自動再起動するよう設定し、最適なパフォーマンスと安定性の維持に役立ちます。
    * Wi-Fi Status Schedule: 6GHz / 5GHz / 2.4GHz / MLO Wi-Fiバンドを制御するスケジュールを設定し、ネットワークの可用性を管理して消費電力を抑えます。

    これらの設定により、ルーターの動作をより柔軟にコントロールできます。 詳細は、[Scheduled Tasks](../../interface_guide/scheduled_tasks.md)を参照してください。

=== "Display Management"

    Display Management ページでは、タッチスクリーン表示と関連設定を幅広く管理できます。

    ‒ Wallpaper: 壁紙や画面ウェイク時の表示スタイルをカスタマイズします。
    ‒ Brightness: タッチスクリーンの明るさを調整します。スライダーまたは数値入力で周囲の明るさに合わせて設定できます。
    ‒ Auto Lock: 操作がない場合に画面を自動ロックするまでの時間を設定します。範囲は 1 分から 30 分です。
    ‒ Screen Always On: タッチスクリーンを常時点灯させるか、無操作時に消灯させるかを切り替えます。
    ‒ Enable Screen Passcode: タッチスクリーン用のパスコードを設定し、追加のセキュリティを確保します。

    詳細は、[Display Management](../../interface_guide/display_management.md)を参照してください。

=== "Time Zone"

    Time Zone ページでは、ルーターのタイムゾーンを正しく設定できます。これにより、すべてのスケジュールタスク、ログ、システムイベントに記録される時刻が現地時間に合わせて正確になります。この設定は、正確な記録の維持と、時間ベースの設定を正しく実行するために重要です。 詳細は、[Time Zone](../../interface_guide/time_zone.md)を参照してください。

<br>

=== "Toggle Button Settings"

    Toggle Button Settings ページでは、ルーターの物理トグルボタンに特定の機能を割り当て、すばやく操作できるように設定できます。よく使う機能へのショートカットとして利用でき、ルーター管理をより簡単にします。 詳細は、[Toggle Button Settings](../../interface_guide/toggle_button_settings.md)を参照してください。

=== "Reset Firmware"

    Reset Firmware ページでは、ルーターの現在のファームウェアバージョンをデフォルト設定にリセットし、すべてのカスタム設定を消去できます。この処理により、ルーターは現在インストールされているファームウェアバージョンのデフォルト設定に戻ります。継続的な問題のトラブルシューティングや、現在のファームウェアのデフォルト設定からやり直す場合に便利です。 詳細は、[Reset Firmware](../../interface_guide/reset_firmware.md)を参照してください。

=== "Log"

    Log ページでは、ルーターの動作やイベントを記録するさまざまなログを確認でき、トラブルシューティングやパフォーマンス監視に役立ちます。このページには以下が含まれます。

    * System Log: システムレベルのイベントや動作に関する詳細ログ
    * Kernel Log: カーネルの動作やイベントに関するログ
    * Crash Log: システムクラッシュやエラーの記録。重大な問題の診断に役立ちます。
    * Cloud Log: ルーターに統合された GoodCloud サービスに関する操作ログ
    * Nginx Log: ルーターで使用されている場合、Nginx Web サーバーのアクセスや動作に関するログ

    さらに、このページには Export Log ボタンがあり、収集したすべてのログをテクニカルサポートの分析用にエクスポートできます。この機能は、複雑な問題の診断や専門的なサポートを受ける際に非常に役立ちます。 詳細は、[Log](../../interface_guide/log.md)を参照してください。

=== "Advanced Settings"

    Advanced Settings ページでは、OpenWrt LuCI インターフェースを通じて高度な設定オプションにアクセスできます。基本インターフェースでは扱わない、詳細なネットワーク設定、ファイアウォール設定、システムカスタマイズなどを行いたい上級ユーザー向けの機能です。 詳細は、[Advanced Settings](../../interface_guide/advanced_settings.md)を参照してください。
