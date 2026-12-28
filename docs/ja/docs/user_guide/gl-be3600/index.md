# Slate 7 (GL-BE3600) ユーザーガイド {#slate-7-gl-be3600-user-guide}

## 製品概要 {#product-overview}

Slate 7 (GL-BE3600) は、GL.iNet初のデュアルバンドWi-Fi 7ポータブルトラベルルーターです。Multi-Link Operation や 4K QAM などの先進的な Wi-Fi 7 技術を搭載し、理論値で 688Mbps（2.4GHz）+ 2882Mbps（5GHz）の通信速度を実現します。8Kストリーミングやモバイルゲームにも対応し、タッチスクリーンでネットワーク状態の確認や基本操作を直感的に行えます。

2× 2.5G Ethernet ポート（1 WAN + 1 LAN）と 1× USB 3.0 ポートを備え、高速な有線接続と柔軟なストレージ拡張に対応します。Type-C PD 電源（5V/3A、9V/3A、12V/2.5A）にも対応しており、コンパクトで軽量なため持ち運びにも便利です。AdGuard Home をプリインストールし、30種類以上のVPNサービスに対応しているため、ネットワークに高いセキュリティを提供します。モバイル性とプロ向け性能を兼ね備えた Slate 7 は、リモートワークやモバイルネットワーク共有に適しています。

![gl-be3600 interface](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/hardware_info/be3600_interface.jpg){class="glboxshadow"}

## パッケージ内容 {#package-contents}

- 1 x Slate 7 (GL-BE3600)
- 1 x ユーザーマニュアル
- 1 x サンキューカード
- 1 x Ethernetケーブル
- 1 x 電源コード
- 1 x US電源アダプター
- 3 x 変換プラグ（EU、UK、AU）

![package contents](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/first_time_setup/be3600_unboxing.jpg){class="glboxshadow"}

Slate 7 の開封動画は以下をご覧ください。

<iframe width="560" height="315" src="https://www.youtube.com/embed/bEuwGm0hQ5k" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## タッチスクリーン {#touchscreen}

| 画面表示 | 説明 |
| :--- | :--- |
| ![booting](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/booting.png){width="400"} | 起動中 |
| ![network](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/network.png){width="400"} | ネットワーク接続タイプと状態<br>**緑**：アクティブ / 接続済み<br>**黄**：接続中 / 異常 <br>**白**：非アクティブな接続 |
| ![wifi](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/wifi-details.png){width="400"} | SSID、パスワード、QRコード、オン/オフボタンを含むWi-Fi情報 |
| ![vpn](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/vpn_client.png){width="400"} | VPNの状態。Web管理パネルで事前設定が必要です |
| ![adguard home](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/adguard_home.png){width="400"} | AdGuard Home |
| ![tor](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/tor.png){width="400"} | Tor |
| ![traffic statistics](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/traffic_statistics.png){width="400"} | トラフィック統計<br>ルーターを通過する全トラフィックの平均速度を3秒ごとに計算して表示します |
| ![system usage](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/overview.png){width="400"} | システム使用状況 |
| ![time zone](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/time.png){width="400"} | タイムゾーン |
| ![system menu](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/system_settings.png){width="400"} | システムメニュー<br>上から下にスワイプするとシステムメニューにアクセスできます |
| ![unlock](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/slide-to-unlock.png){width="400"} | 画面をタップして点灯し、左から右へスライドしてロックを解除します |
| ![reboot](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/touchscreen/slide-to-reboot.png){width="400"} | 「Reboot」をクリックした後、左から右へスライドして確認します |

## Slate 7の設定方法 {#how-to-set-up-slate-7}

セットアップ動画を視聴するか、以下の手順に従ってください。

<iframe width="560" height="315" src="https://www.youtube.com/embed/YMHQK8wSQGM" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
<small>（この動画では、Slate 7 を Repeater として設定する方法を紹介しています。その他のインターネット接続方法で設定する場合は、以下の手順を参照してください。）</small>

### 1. 電源を入れる {#1-power-on}

2ピース式の電源アダプターを組み立てます。ルーターに接続し、コンセントに差し込むと自動的に起動します。

### 2. デバイスを接続する {#2-connect-device}

Wi-FiまたはEthernetを使用してデバイス（コンピュータ、ラップトップ、スマートフォンなど）をルーターに接続します。

- Ethernet

    Ethernetケーブルを使用してデバイスをルーターのLANポートに接続します。

- Wi-Fi

    デバイスで、利用可能なネットワークリストからルーターのWi-Fiネットワーク名を見つけ、パスワードを入力してネットワークに参加します。デフォルトのネットワーク名とパスワードはルーターのラベルに印刷されています。

### 3. Web管理パネルにログインする {#3-log-in-to-web-admin-panel}

Webブラウザーを開き、アドレスバーに`192.168.8.1`を入力してログインします。言語を選択し、管理者パスワードを設定して、**Apply**をクリックします。

### 4. インターネット設定 {#4-internet-setup}

**注：** 以下の手順は、GL.iNet Web管理パネルでルーターを設定するユーザー向けです。GL.iNetアプリを使用する場合は、[アプリをダウンロード](https://www.gl-inet.com/app/){target="_blank"}し、画面の指示に従ってください。

サポートされているインターネット接続方法（Ethernet、Repeater、Tethering、Cellular）のいずれかを使用してSlate 7を設定します。[Multi-WAN](../../interface_guide/multi-wan.md)機能を使用する場合は、複数のインターネット接続を設定してください。

=== "Ethernet"

    ![Ethernet Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/internet/be3600_ethernet.jpg){class="glboxshadow"}
    
    Slate 7 の WAN ポートを Ethernet ケーブルで上位機器（モデムなど）に接続します。
    
    インターネットに正常に接続されると、INTERNETページのEthernetセクションに緑色のドットが表示されます。 詳細は、[Ethernetケーブルでインターネットに接続する](../../interface_guide/internet_ethernet.md)を参照してください。

=== "Repeater"

    ![Repeater Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/internet/be3600_repeater.jpg){class="glboxshadow"}

    1. Web管理パネルのINTERNET画面で、Repeaterセクションを見つけ、**Connect**をクリックします。
    2. 利用可能なWi-Fiネットワークから選択します。
    3. パスワードを入力し、**Apply**をクリックします。
    
    インターネットに正常に接続されると、INTERNETページのRepeaterセクションに緑色のドットが表示されます。 詳細は、[既存のWi-Fiネットワークでインターネットに接続する](../../interface_guide/internet_repeater.md)を参照してください。

=== "Tethering"

     ![Tethering Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/internet/be3600_tethering.jpg){class="glboxshadow"}

    1. モバイルデバイス（スマートフォンやUSBドングルなど）をUSBケーブルでルーターのUSBポートに接続します。
    2. モバイルデバイスでSettingsを開き、USB Tetheringを有効にします。
    3. Web管理パネルのINTERNET画面で、Tetheringセクションの**Connect**をクリックします。
    
    インターネットに正常に接続されると、INTERNETページのTetheringセクションに緑色のドットが表示されます。 詳細は、[USBテザリングでインターネットに接続する](../../interface_guide/internet_tethering.md)を参照してください。

    **注意**: 接続できない場合は、9V/3Aまたは12V/2.5Aに対応したUSB PDアダプターを使用していることを確認してください。電力が不足すると、USBポートから接続機器に十分な電力を供給できない場合があります。その後、上記の手順を繰り返すか、Web管理パネルにログインしてテザリングの接続状態を確認してください。

=== "Cellular"

    ![cellular](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-be3600/internet/be3600_cellular.jpg){class="glboxshadow"}

    セルラー対応のUSBモデムをSlate 7のUSBポートに挿入します。USBモデムのインターネット接続を、接続中のすべてのデバイスで共有する場合に便利です。

    インターネットに正常に接続されると、INTERNETページのCellularセクションに緑色のドットが表示されます。 詳細は、[Cellularでインターネットに接続する](../../interface_guide/internet_cellular.md)を参照してください。

---

以下のセクションでは、Slate 7のWeb管理パネルの左側ナビゲーションバーにある各メニューを説明します。

## インターネット {#internet}

Web管理パネルの左側で、**INTERNET**に移動します。

このページには、ルーターのインターネット接続状態、Wi-Fiの状態、接続デバイス数が表示されます。また、ルーターのモデルに応じて最大4種類のインターネット接続方法（Ethernet、Repeater、Tethering、Cellular）を設定できます。Setup Wizardを使用すると、案内に従ってインターネット接続を設定できます。 詳細は、[Internet](../../interface_guide/internet.md)を参照してください。

## Wireless {#wireless}

Web管理パネルの左側で、**WIRELESS**に移動します。

Wirelessページでは、MLO Wi-Fi、Main Network、Guest Network、IoT Networkを設定できます。MLO Wi-Fiネットワークを作成する際は、2.4 GHzと5 GHzの両方を選択してください。Main Network、Guest Network、IoT Networkでは、各帯域を個別に設定できます。

Wirelessの設定については、[Wireless](../../interface_guide/wireless.md)を参照してください。

## Mesh {#mesh}

Web管理パネルの左側で、**MESH**に移動します。

Meshは、Wi-Fi EasyMesh™規格に基づいて家全体のWi-Fiカバレッジを拡張し、シームレスなローミングを実現する機能です。複数のGL.iNetルーターがある場合は、1台をメインルーター、残りをメッシュノードとして設定すると、家の中を移動してもシームレスにWi-Fiを利用できます。

Meshの設定については、[Mesh](../../interface_guide/mesh.md)を参照してください。

## Clients {#clients}

Web管理パネルの左側で、**CLIENTS**に移動します。

Clients ページには、接続中のデバイスに関する情報が表示されます。各クライアントについて、名前、IPアドレス、MACアドレス、ダウンロード速度、アップロード速度、合計トラフィックを確認でき、クライアントをブロックしたり、その他の操作を実行したりできます。

Clientsの設定については、[Clients](../../interface_guide/clients.md)を参照してください。

## クラウドサービス {#cloud-services}

Web管理パネルの左側で、**CLOUD SERVICES**に移動します。

=== "GL.iNet Account"

    GL.iNet Accountを使用すると、デバイスとクラウドサービスを接続して管理できます。GoodCloudとglinet Appの両方にシームレスにアクセスでき、安全で快適に利用できます。これにより、いつでもどこからでも、より便利にネットワークを管理できます。

    GL.iNet Accountの設定については、[GL.iNet Account](../../interface_guide/glinet_account.md)を参照してください。

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"}は、GL.iNetルーターへリモートアクセスして管理するための簡単な方法を提供します。
    
    GoodCloudの設定については、[GoodCloud](../../interface_guide/cloud.md)を参照してください。

=== "GoodPAS"

    GoodPASは、シームレスなリモートアクセスとデバイス管理のためのネットワーク機能です。トラフィック難読化機能を備えたAmneziaWGプロトコルを使用し、VPN接続が検出・傍受される可能性を低減します。GoodPASでは、Main Nodeと1つ以上のClient Nodesの間に安全な接続を確立できます。 Slate 7はClient NodeとしてMain Nodeに接続できます。ホームネットワークにMain Nodeを設定すると、Slate 7に接続されたデバイスからホームネットワークにリモートアクセスし、インターネットトラフィックを経由させることができます。 詳細は、[GoodPAS](../../interface_guide/goodpas.md)を参照してください。

## VPN {#vpn}

Web管理パネルの左側で、**VPN**に移動します。

VPN（仮想プライベートネットワーク）は、デバイスとVPNサーバーの間に、安全で暗号化されたトラフィックトンネルを作成します。VPNクライアントのプライバシーとセキュリティを強化し、VPNサーバー側のリモートネットワークへのアクセスを可能にします。

以下のタブをクリックすると、GL.iNetルーターのVPN機能を確認できます。

=== "VPN Dashboard"

    VPN Dashboardには、ルーティングルール、接続中のサーバー、トラフィック統計、クライアント仮想IP、接続ログなどのVPN接続の詳細が表示されます。また、VPNキルスイッチ、IPマスカレーディング、MTUなどの詳細設定も行えます。詳細は、[VPN Dashboard](../../interface_guide/vpn_dashboard.md)を参照してください。

=== "VPN Client Profile"

    VPN Client Profileページでは、VPNクライアント接続をより簡単に管理できます。統合されている一部のVPNサービスにログインして接続プロファイルをダウンロードしたり、他のVPNプロバイダーのWebサイトからエクスポートした設定ファイルを手動でアップロードしたりできます。詳細は、[VPN Client Profile](../../interface_guide/vpn_client_profile.md)を参照してください。

    - ルーターをOpenVPNクライアントとして設定するには、[OpenVPN Client](../../interface_guide/openvpn_client.md)を参照してください。
    - ルーターをWireGuardクライアントとして設定するには、[WireGuard Client](../../interface_guide/wireguard_client.md)を参照してください。

=== "OpenVPN Server"

    OpenVPNは、仮想プライベートネットワークの技術を使用して、安全なサイトツーサイト接続またはポイントツーポイント接続を確立するオープンソースのVPNプロトコルです。 ルーターをOpenVPNサーバーとして設定できます。 詳細は、[OpenVPN Server](../../interface_guide/openvpn_server.md)を参照してください。

=== "WireGuard Server"

    WireGuard®は、最新の暗号技術を利用する、シンプルで高速な現代的なVPNです。IPSecより高速で、シンプルかつ軽量で、使いやすく、複雑さを回避することを目指しています。 ルーターをWireGuardサーバーとして設定できます。 詳細は、[WireGuard Server](../../interface_guide/wireguard_server.md)を参照してください。

## ネットワーク {#network}

Web管理パネルの左側で、**NETWORK**に移動します。

=== "Multi-WAN"

    Multi-WAN は、ルーターに複数のインターネット接続（Cellular、Repeater、Ethernet など）を同時に設定できるネットワーク機能です。現在のインターネット接続に障害が発生すると、ルーターは自動的に別のインターネット接続へ切り替えます。これにより、スムーズで途切れにくいインターネットアクセスを維持できます。

    Multi-WANの設定については、[Multi-WAN](../../interface_guide/multi-wan.md)を参照してください。

=== "Subnet"

    このページでは、**Main Network**、**Guest Network**、**IoT Network**、カスタムの**VLAN Networks**を一元的に設定・管理できます。複数のサブネットを作成・管理して、異なる種類のデバイスやトラフィックを分離できます。 詳細は、[Subnet](../../interface_guide/subnet.md)を参照してください。

=== "Ethernet Port"

    Ethernet Portページでは、各ポートの接続状態の確認、Ethernetポートの役割（WAN/LAN）の管理、MACアドレスやネゴシエート速度などの詳細の確認ができます。また、作成済みの任意のサブネットに物理ポートを割り当てることもできます。

    Ethernet Portの設定については、[Ethernet Port](../../interface_guide/ethernet_port_v4.10.md)を参照してください。

<br>

=== "DNS"

    DNSページでは、カスタムDNSサーバーの設定、DNSリバインディング攻撃対策の有効化、すべてのクライアントのDNS設定の上書き、およびカスタムDNSによるVPN DNSの上書きの許可を設定できます。上流デバイスから自動的に取得したDNSサーバーを使用するか、カスタムDNSサーバーを手動で指定できます。

    DNSの設定については、[DNS](../../interface_guide/dns.md)を参照してください。

=== "IPv6"

    IPv6（Internet Protocol version 6）は、IPv4 を置き換えるために設計された最新のインターネットプロトコルです。ほぼ無制限の固有IPアドレスを提供する広大なアドレス空間を備え、インターネット接続デバイスの増加に対応するうえで不可欠です。
    
    IPV6の設定については、[IPV6](../../interface_guide/ipv6.md)を参照してください。

=== "IGMP Snooping"

    IGMPスヌーピングは、イーサネットスイッチでマルチキャストトラフィックを管理および制御するために使用されるネットワーク最適化技術です。
    
    IGMPスヌーピングの設定については、[IGMP Snooping](../../interface_guide/igmp_snooping.md)を参照してください。

<br>

=== "Network Mode"

    Network Modeページでは、さまざまなネットワーク展開要件に合わせてルーターの動作役割を設定できます。家庭のWi-Fiカバレッジから企業向けマルチリンクネットワークまで、用途に応じたモードを選択でき、各モードでは特定のルーター機能を有効または無効にして性能を最適化します。 詳細は、[Network Mode](../../interface_guide/network_mode.md)を参照してください。

=== "Drop-in Gateway"

    Drop-in Gatewayは、AdGuard Home、暗号化DNS、VPNクライアントを含むメインルーターの機能を拡張します。 詳細は、[Drop-in Gateway](../../interface_guide/drop-in_gateway.md)を参照してください。

=== "Network Acceleration"

    ネットワークアクセラレーションは、CPU負荷を削減し、トラフィックパケットの転送を高速化できます。
    
    ネットワークアクセラレーションの設定については、[Network Acceleration](../../interface_guide/network_acceleration.md)を参照してください。

## フロー制御 {#flow-control}

Web管理パネルの左側で、**FLOW CONTROL**に移動します。

=== "DPI Engine"

    DPI（Deep Packet Inspection）は、インテリジェントなネットワーク管理の中核となる機能です。送信元または宛先アドレスのみを識別する従来のルーターの制約を超え、パケットのペイロードを詳細に分析します。シグネチャライブラリとの照合により、ユーザーが利用するアプリケーションやWebサイトを正確に識別し、きめ細かなトラフィックの分類と制御を実現します。
    
    GL.iNetのDPI機能は[Netify](https://www.netify.ai/){target="_blank"}と統合され、効率的に導入できる軽量な組み込みプラグインを使用しています。Netifyのオンライン更新対応シグネチャデータベースにより、信頼性の高い管理と、より正確で効率的なネットワーク制御が可能になります。 詳細は、[DPI Engine](../../interface_guide/dpi_engine.md)を参照してください。

=== "Data Statistics"

    Data Statisticsは、アプリケーション別にネットワーク使用量を分類して可視化するインテリジェントなトラフィック分析ダッシュボードです。リアルタイムと過去のトラフィックを監視し、ネットワークの状態を把握して管理できます。 詳細は、[Data Statistics](../../interface_guide/data_statistics.md)を参照してください。

=== "Content Filter"

    Content Filterは、DPIベースの分類を利用したオンライン保護機能です。有害または悪意のあるWebサイトを自動的にブロックし、ネットワークを安全に保ちます。 詳細は、[Content Filter](../../interface_guide/content_filter.md)を参照してください。

<br>

=== "QoS"

    QoS（Quality of Service）は、ネットワークの混雑時にビデオ通話やゲームなどの重要な通信を優先し、帯域幅の割り当てを最適化します。これにより、遅延を軽減してネットワーク全体の性能を向上させます。この機能はローカルクライアントのトラフィックとVPNクライアントのトンネルトラフィックに適用されますが、ルーターがVPNサーバーとして受信するトラフィックには適用されません。 詳細は、[QoS](../../interface_guide/qos.md)を参照してください。

=== "SQM"

    SQM（Smart Queue Management）は、ルーターのネットワークトラフィックをインテリジェントに管理して遅延と「バッファブロート」を抑え、ゲームや音声通話をより滑らかにします。 詳細は、[SQM](../../interface_guide/sqm.md)を参照してください。

=== "Parental Control"

    Parental Controlでは、柔軟なスケジュール設定とコンテンツ制限により、お子様のオンライン活動を管理できます。不適切なアプリやWebサイトをワンクリックでブロックしたり、必要に応じてドメインを手動で入力したりできます。

    ペアレンタルコントロールの設定については、[Parental Control](../../interface_guide/parental_control_v4.9.md)を参照してください。

## セキュリティ {#security}

Web管理パネルの左側で、**SECURITY**に移動します。

=== "Port Forwarding"

    ポートフォワーディングは、インターネット上のリモートサーバーやデバイスからプライベートネットワーク内のデバイスへアクセスできるようにします。
    
    ポートフォワーディングの設定については、[Port Forwarding](../../interface_guide/port_forwarding.md)を参照してください。

=== "ACL"

    ACL（Access Control List）では、接続プロトコル、デバイスアドレス、ポートに基づくルールを作成し、ネットワークトラフィックを管理できます。ネットワークアクセスを許可するかブロックするかを制御します。複数のACLルールが競合する場合は、優先度の高いルールが適用されます。 詳細は、[ACL](../../interface_guide/acl.md)を参照してください。

=== "Admin Access"

    Admin Accessでは、不正なアクセスからネットワークとルーターを保護するための各種セキュリティ設定を行えます。このページには次の項目があります。

    * ローカルアクセス制御：ローカルネットワークに接続されたデバイスからルーターのインターフェースへのアクセスを管理・制限します。
    * リモートアクセス制御：インターネット上のリモート環境からルーターのインターフェースへアクセスする条件を構成・制限し、外部脅威に対するセキュリティを強化します。
    * ルーターで開いているポート：ルーター上で開いているポートを制御し、潜在的な脆弱性と不正アクセスを制限します。

    詳細は、[Admin Access](../../interface_guide/admin_access.md)を参照してください。

=== "NAT Mode"

    NAT Modeページでは、Full Cone NATとSIP ALG機能を有効または無効にできます。

    NAT設定については、[NAT Mode](../../interface_guide/nat_settings.md)を参照してください。

## アプリケーション {#applications}

Web管理パネルの左側で、**APPLICATIONS**に移動します。

=== "Plug-ins"

    プラグインは、既存のコンピュータープログラムに特定の機能を追加するソフトウェアコンポーネントで、機能のカスタマイズや拡張を可能にします。
    
    プラグインの設定については、[Plug-ins](../../interface_guide/plugins.md)を参照してください。

=== "Dynamic DNS"

    Dynamic DNS（DDNS）は、ドメインに関連付けられたIPアドレスをリアルタイムで自動的に検出して更新します。ドメイン名をルーターの動的なパブリックIPアドレスに対応付けるため、固定IPアドレスがなくてもネットワークにリモートアクセスできます。
    
    Dynamic DNSの設定については、[Dynamic DNS](../../interface_guide/ddns.md)を参照してください。

=== "Network Storage"

    ネットワークストレージとは、複数のユーザーとデバイスがネットワーク上でファイルにアクセスして共有できる集中型データストレージソリューションを指します。
    
    ネットワークストレージの設定については、[Network Storage](../../interface_guide/network_storage.md)を参照してください。

<br>

=== "AdGuard Home"

    AdGuard Homeは、ネットワーク全体の広告およびトラッカーブロッキングソリューションであり、家庭内ネットワークに接続されたすべてのデバイスで不要なコンテンツをフィルタリングするDNSサーバーとして機能します。
    
    AdGuard Homeの設定については、[AdGuard Home](../../interface_guide/adguardhome.md)を参照してください。

=== "Tailscale"

    Tailscale は、どこからでもデバイスやアプリケーションにアクセスできるVPNサービスです。
    
    Tailscale の設定については、[Tailscale](../../interface_guide/tailscale.md)を参照してください。

=== "ZeroTier"

    ZeroTier は、ソフトウェア定義ネットワーキングソリューションであり、インターネット上で安全な仮想ネットワークを構築し、デバイスを同一のローカルネットワーク上にあるかのように接続できます。
    
    ZeroTierの設定については、[ZeroTier](../../interface_guide/zerotier.md)を参照してください。

=== "Tor"

    Tor（The Onion Routerの略称）は、匿名通信を可能にするプライバシー重視のネットワークです。インターネットトラフィックを複数のボランティア運営サーバー（ノード）経由でルーティングし、ユーザーの位置情報や利用状況を分かりにくくすることで、オンライン活動の追跡を困難にします。 詳細は、[Tor](../../interface_guide/tor.md)を参照してください。

## システム {#system}

Web管理パネルの左側で、**SYSTEM**に移動します。

=== "Overview"

    Overview ページでは、ルーターの現在のパフォーマンス指標とステータスを含む概要を確認できます。このページでは以下を表示できます。

    * CPU平均負荷：ルーターのCPUの平均負荷を監視し、パフォーマンスの評価と潜在的なボトルネックの特定に役立ちます。
    * メモリ使用量：ルーターのメモリ使用量を確認し、リソース管理に役立ちます。
    * LEDコントロール：ルーターのLEDライトのオン/オフを切り替え、デバイスの視覚インジケーターのカスタマイズを可能にします。
    * フラッシュ使用量：ルーターのフラッシュストレージ使用率を確認し、ファームウェアや設定データのための十分な空き容量を確保します。
    * デバイス情報：ルーターのシステムに関する詳細情報（稼働時間、ホスト名、モデル、アーキテクチャ、OpenWrtバージョン、カーネルバージョン、デバイスID、デバイスMAC、デバイスS/N）にアクセスします。
    * 外部ストレージ：ルーターに接続されたUSBドライブやTFカードなどの外部ストレージデバイスの状態を確認します。
    
    これらの機能は、ルーターの動作を効果的に管理・監視するのに役立つ重要な情報と制御機能を提供します。 詳細は、[Overview](../../interface_guide/system_overview.md)を参照してください。

=== "Admin Password"

    Admin Passwordページでは、ルーターの管理インターフェース用パスワードを管理し、許可されたユーザーだけが設定を変更できるようにします。 詳細は、[Admin Password](../../interface_guide/admin_password.md)を参照してください。

=== "Upgrade"

    Upgrade ページでは、ルーターのファームウェアを最新バージョンへ更新できます。これにより、性能向上、セキュリティ強化、新機能の利用が可能になります。このページには次の2つのアップグレード方法があります。

    * ファームウェアオンラインアップグレード：メーカーのサーバーで最新のファームウェアバージョンを自動的に確認します。オンラインで利用できる場合はインストールできます。
    * ファームウェアローカルアップグレード：コンピューターからファームウェアファイルをアップロードしてルーターをアップデートし、アップグレードバージョンとタイミングを制御できます。

    これらのオプションにより、最新の改善や修正を適用した状態にルーターを保てます。 詳細は、[Upgrade](../../interface_guide/upgrade.md)を参照してください。

<br>

=== "Scheduled Tasks"

    Scheduled Tasks ページでは、事前定義したスケジュールに基づいてルーター機能を自動化でき、利便性と効率が向上します。主な機能は次のとおりです。

    * LED表示スケジュール：特定の時間帯にルーターのLEDライトを自動的にオンまたはオフに設定し、光害を軽減します。
    * スケジュール再起動：ルーターを指定した間隔で自動的に再起動するように設定し、最適なパフォーマンスと安定性の維持に役立ちます。
    * Wi-Fiステータススケジュール：5GHz / 2.4GHz / MLO Wi-Fiバンドを制御するスケジュールを設定し、ネットワーク可用性と消費電力の管理を改善できます。
    
    これらのスケジューリングオプションは、ルーターの操作をより詳細に制御し、特定のニーズと好みに合わせることができます。 詳細は、[Scheduled Tasks](../../interface_guide/scheduled_tasks.md)を参照してください。

=== "Display Management"

    Display Management ページでは、タッチスクリーン表示と関連設定を管理できます。
    
    - 機能管理：タッチスクリーンに表示される機能を管理し、表示をニーズに合わせてカスタマイズします。
    - ロックスクリーン：ロックスクリーン設定をカスタマイズします。壁紙とウェイク表示を設定できます。
    - 明るさ：タッチスクリーンの明るさを調整します。スライダーを使用するか、特定のレベル（1〜10）を入力して、照明条件に合わせて設定できます。
    - 自動ロック：操作がない場合にスクリーンが自動的にロックされるまでの時間を設定します。範囲は1〜30分です。
    - スクリーン常時点灯：タッチスクリーンを常にオンにするか、一定時間後にオフにするかを切り替えます。
    - スクリーンパスコードの有効化：タッチスクリーンのパスコードを有効にして、追加のセキュリティレイヤーを追加します。

    詳細は、[Display Management](../../interface_guide/display_management.md)を参照してください。

=== "Time Zone"

    Time Zone ページでは、ルーターに正しいタイムゾーンを設定し、すべてのスケジュールタスク、ログ、システムイベントが現地時間に基づいて正確に記録されるようにします。この設定は、正確な記録を維持し、時間ベースの設定を適切に実行するために重要です。 詳細は、[Time Zone](../../interface_guide/time_zone.md)を参照してください。

<br>

=== "Toggle Button Settings"

    Toggle Button Settings ページでは、ルーターの物理トグルボタンを設定し、特定の機能を割り当ててすばやく操作できるようにします。この機能は、よく使うタスクや設定への便利なショートカットを提供し、ユーザー体験を向上させ、ルーター管理を簡単にします。 詳細は、[Toggle Button Settings](../../interface_guide/toggle_button_settings.md)を参照してください。

=== "Reset Firmware"

    Reset Firmware ページでは、ルーターの現在のファームウェアバージョンをデフォルト設定にリセットし、すべてのカスタム設定を消去できます。この処理により、ルーターは現在インストールされているファームウェアバージョンのデフォルト設定に復元されます。持続的な問題のトラブルシューティングや、現在のファームウェアの初期設定からやり直したい場合に便利です。 詳細は、[Reset Firmware](../../interface_guide/reset_firmware.md)を参照してください。

=== "Log"

    Logページでは、トラブルシューティングやパフォーマンス監視に役立つ、ルーターの動作やイベントを記録した各種ログへアクセスできます。このページには次の項目があります。

    * システムログ：システムレベルのイベントとアクティビティの詳細なログ。
    * カーネルログ：カーネルの操作とイベントに関連するログ。
    * クラッシュログ：システムクラッシュとエラーの記録。重大な問題の診断に役立ちます。
    * クラウドログ：ルーターに統合されたGoodCloudサービスに関連する操作や通信のログ。
    * Nginxログ：ルーターでNginx Webサーバーを使用している場合のログ。Webトラフィックやサーバー動作の詳細を記録します。
    
    さらに、このページには Export Log ボタンがあり、収集したすべてのログをエクスポートして技術サポートによる分析に利用できます。複雑な問題の診断や専門的なサポートを受ける際に非常に便利です。 詳細は、[Log](../../interface_guide/log.md)を参照してください。

=== "Advanced Settings"

    Advanced Settings ページでは、OpenWrt LuCI インターフェースを通じて高度な設定オプションへアクセスできます。経験豊富なユーザーは、基本インターフェースの範囲を超えて、詳細なネットワーク設定、ファイアウォール設定、その他の高度なシステムカスタマイズを行えます。 詳細は、[Advanced Settings](../../interface_guide/advanced_settings.md)を参照してください。
