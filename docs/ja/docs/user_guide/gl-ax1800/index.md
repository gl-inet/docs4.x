# Flint (GL-AX1800) ユーザーガイド {#flint-gl-ax1800-user-guide}

## 製品概要 {#product-overview}

Flint（GL-AX1800）は、最大 600Mbps（2.4GHz）+ 1200Mbps（5GHz）の通信速度に対応したデュアルバンドWi-Fi 6ルーターです。VPN暗号化速度は最大667Mbpsで、VPNサーバーとしても利用できます。大容量データ転送、多数のデバイス接続、超低遅延ゲームに適しています。

![gl-ax1800 interface](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-ax1800/hardware_info/gl-ax1800_interface.jpg){class="glboxshadow"}

## パッケージ内容 {#package-contents}

- 1 x Flint (GL-AX1800)
- 1 x ユーザーマニュアル
- 1 x Ethernet ケーブル
- 1 x サンキューカード
- 1 x 電源アダプター
- 1 x 変換プラグ（配送先の国に応じた仕様）

![gl-ax1800 unboxing](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-ax1800/first_time_setup/ax1800_unboxing.png){class="glboxshadow"}

## Flint のセットアップ方法 {#how-to-set-up-flint}

以下のセットアップ動画を見るか、下の手順に従ってください。

<iframe width="560" height="315" src="https://www.youtube.com/embed/ZAVn92F5RV8" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
<small>（この動画では別の GL.iNet ルーターを使ってセットアップを説明していますが、手順は Flint やその他のルーターモデルでも同じです。）</small>

### 1. 電源を入れる {#1-power-on}

2 ピース式の電源アダプターを組み立てます。ルーターに接続し、コンセントに差し込むと自動的に起動します。

### 2. デバイスを接続する {#2-connect-device}

コンピューター、ノートパソコン、スマートフォンなどのデバイスを Wi-Fi または Ethernet でルーターに接続します。

- Ethernet

    Ethernet ケーブルを使用して、デバイスをルーターの LAN ポートに接続します。

- Wi-Fi

    デバイスで Settings -> WLAN に移動し、利用可能なネットワーク一覧からルーターの Wi-Fi ネットワーク名を探してパスワードを入力します。デフォルトのネットワーク名とパスワードは、ルーター底面のラベルに印刷されています。

### 3. Web 管理パネルにログインする {#3-log-in-to-web-admin-panel}

Web ブラウザを開き、アドレスバーに `192.168.8.1` と入力してログインします。言語を選択し、管理者パスワードを設定して **Apply** をクリックします。

Wi-Fi 情報を確認する際、Wi-Fi 情報を変更した場合は、更新後の認証情報を使用してデバイスをルーターの Wi-Fi に再接続する必要があります。

### 4. インターネット設定 {#4-internet-setup}

**注：** 以下の手順は、GL.iNet Web 管理パネルでルーターを設定するユーザー向けです。GL.iNet アプリを使用する場合は、[アプリをダウンロード](https://www.gl-inet.com/app/){target="_blank"}し、画面の指示に従ってください。

対応しているインターネット接続方式（Ethernet、Repeater、Tethering、Cellular）のいずれかを使用して、Flint を設定します。[Multi-WAN](../../interface_guide/multi-wan.md) 機能を使用する場合は、複数のインターネット接続を設定してください。

=== "Ethernet"

    ![Ethernet Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-ax1800/internet/ax1800_ethernet.png){class="glboxshadow"}

    ルーターの WAN ポートと、モデムなどの上位機器を Ethernet ケーブルで接続します。
    
    インターネットへの接続に成功すると、INTERNET ページの Ethernet セクションに緑のドットが表示されます。 詳細は、[Ethernet ケーブル経由でインターネットに接続する](../../interface_guide/internet_ethernet.md)を参照してください。

=== "Repeater"

    ![Repeater Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-ax1800/internet/ax1800_repeater.png){class="glboxshadow"}

    1. Web 管理パネルの INTERNET ページで Repeater セクションを探し、**Connect** をクリックします。
    2. 利用可能なネットワークから Wi-Fi ネットワークを選択します。
    3. パスワードを入力し、**Apply** をクリックします。
    
    インターネットへの接続に成功すると、INTERNET ページの Repeater セクションに緑のドットが表示されます。 詳細は、[既存の Wi-Fi ネットワーク経由でインターネットに接続する](../../interface_guide/internet_repeater.md)を参照してください。

=== "Tethering"

    ![Tethering Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-ax1800/internet/ax1800_tethering.png){class="glboxshadow"}

    1. モバイルデバイスを USB ケーブルでルーターの USB ポートに接続します。
    2. モバイルデバイスで Settings に移動し、USB Tethering を有効にします。
    3. Web 管理パネルの INTERNET ページで、Tethering セクションの **Connect** をクリックします。
    
    インターネットへの接続に成功すると、INTERNET ページの Tethering セクションに緑のドットが表示されます。 詳細は、[USB テザリング経由でインターネットに接続する](../../interface_guide/internet_tethering.md)を参照してください。

=== "Cellular"

    ![Cellular Connection](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-ax1800/internet/ax1800_cellular.png){class="glboxshadow"}

    セルラー対応の USB モデムをルーターの USB ポートに挿入します。USB モデムのインターネット接続を、接続中のすべてのデバイスで共有する場合に便利です。

    インターネットへの接続に成功すると、INTERNET ページの Cellular セクションに緑のドットが表示されます。 詳細は、[Cellular 経由でインターネットに接続する](../../interface_guide/internet_cellular.md)を参照してください。

---

以下のセクションでは、FlintのWeb管理パネルの左側ナビゲーションバーにある各メニューを説明します。

## インターネット {#internet}

Web管理パネルの左側で、**INTERNET**に移動します。

このページには、ルーターのインターネット接続状態、Wi-Fiの状態、接続デバイス数が表示されます。また、ルーターのモデルに応じて最大4種類のインターネット接続方法（Ethernet、Repeater、Tethering、Cellular）を設定できます。Setup Wizardを使用すると、案内に従ってインターネット接続を設定できます。 詳細は、[Internet](../../interface_guide/internet.md)を参照してください。

## Wireless {#wireless}

Web管理パネルの左側で、**WIRELESS**に移動します。

Wireless ページでは、5 GHz と 2.4 GHz の Wi-Fi ネットワークの設定を行えます。Wi-Fi の有効化、送信出力（TX power）の設定、Wi-Fi 名（SSID）の指定、ランダム化 BSSID の有効化、Wi-Fi セキュリティモードとパスワードの選択、SSID の表示設定、Wi-Fi モード、帯域幅、チャンネルの選択が含まれます。

Wireless の設定については、[Wireless](../../interface_guide/wireless_v4.8.md)を参照してください。

## Clients {#clients}

Web管理パネルの左側で、**CLIENTS**に移動します。

Clients ページには、接続中のデバイス情報が表示されます。各クライアントについて、名前、IP アドレス、MAC アドレス、ダウンロード/アップロード速度、総トラフィックが表示され、クライアントのブロックやその他の操作も行えます。

Clients の設定については、[Clients](../../interface_guide/clients.md)を参照してください。

## クラウドサービス {#cloud-services}

Web管理パネルの左側で、**CLOUD SERVICES**に移動します。

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"} サービスは、GL.iNet ルーターへリモートアクセスして管理するための簡単な方法を提供します。
    
    GoodCloud の設定については、[GoodCloud](../../interface_guide/cloud.md)を参照してください。

=== "AstroWarp"

    AstroWarpは、シームレスなリモートネットワーク接続とリモートデバイス管理のためのネットワークプラットフォームです。 GL.iNet ルーター連携向けに構築されており、ネットワーク全体にわたる包括的なデバイス管理をサポートし、上位デバイスと下位デバイスの両方を制御できます。ネットワーク全体の管理と将来的なハードウェアレベル制御を重視し、デバイス管理と安全で安定したネットワーク維持のための、より堅牢で信頼性の高いソリューションを提供します。

    AstroWarp の設定については、[AstroWarp](../../interface_guide/astrowarp.md)を参照してください。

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

    Multi-WAN は、Cellular、Repeater、Ethernet など複数のインターネット接続を同時に設定できるネットワーク機能です。現在のインターネット接続に障害が発生した場合、ルーターは自動的に別のインターネット接続へ切り替えます。これにより、スムーズで途切れにくいインターネットアクセスを維持できます。

    Multi-WAN の設定については、[Multi-WAN](../../interface_guide/multi-wan.md)を参照してください。

=== "LAN"

    LAN（Local Area Network）は、自宅やオフィスなど限られた範囲内でコンピューターやデバイスを接続するネットワークです。高速なデータ転送とリソース共有を可能にし、デバイス同士が効率的に通信できます。
    
    LANの設定については、[LAN](../../interface_guide/lan.md)を参照してください。

=== "Guest Network"

    IPv4 プライベートアドレス範囲 192.168.0.0/16、172.16.0.0/12、10.0.0.0/8 内でサブネットを設定し、ゲートウェイとネットマスク IP アドレスを指定し、ゲストネットワーク向けに AP isolation などのセキュリティ設定を構成できます。

    ゲストネットワークの設定については、[ゲストネットワーク](../../interface_guide/guest_network.md)を参照してください。

<br>

=== "DNS"

    DNSページでは、カスタムDNSサーバーの設定、DNSリバインディング攻撃対策の有効化、すべてのクライアントのDNS設定の上書き、およびカスタムDNSによるVPN DNSの上書きの許可を設定できます。上流デバイスから自動的に取得したDNSサーバーを使用するか、カスタムDNSサーバーを手動で指定できます。

    DNS の設定については、[DNS](../../interface_guide/dns.md)を参照してください。

=== "Ethernet Port"

    Ethernet Port ページでは、WAN/LAN ポートの設定、WAN/LAN インターフェースの Ethernet への設定、WAN インターフェースの MAC モードと MAC アドレスの指定、ネットワークポートのネゴシエート速度の確認を行えます。

    Ethernet Port の設定については、[Ethernet Port](../../interface_guide/ethernet_port.md)を参照してください。

=== "IPv6"

    IPv6（Internet Protocol version 6）は、IPv4 を置き換えるために設計された最新のインターネットプロトコルです。非常に大きなアドレス空間を提供し、インターネットに接続されるデバイス数の増加に対応するために必要な、ほぼ無制限の一意な IP アドレスを利用できます。
    
    IPv6 の設定については、[IPV6](../../interface_guide/ipv6.md)を参照してください。

<br>

=== "IGMP Snooping"

    IGMP スヌーピングは、Ethernet スイッチでマルチキャストトラフィックを管理・制御するためのネットワーク最適化技術です。
    
    IGMP Snooping の設定については、[IGMP Snooping](../../interface_guide/igmp_snooping.md)を参照してください。

=== "Network Mode"

    ネットワークモードは、デバイスがネットワークへ接続し、他のデバイスと通信する方法を決定する設定です。
    
    Network Mode の設定については、[Network Mode](../../interface_guide/network_mode.md)を参照してください。

=== "Drop-in Gateway"

    Drop-in Gateway は、AdGuard Home、暗号化 DNS、VPN など、メインルーターに備わっていない可能性のある機能を追加して、メインルーターの機能を拡張します。 詳細は、[Drop-in Gateway](../../interface_guide/drop-in_gateway.md)を参照してください。

## フロー制御 {#flow-control}

Web管理パネルの左側で、**FLOW CONTROL**に移動します。

Parental Controlは、子どものデバイスを管理および制御するための機能です。画面の使用時間を制限し、特定のコンテンツへのアクセスを制限できます。

Parental Controlの設定については、[Parental Control](../../interface_guide/parental_control.md)を参照してください。

## セキュリティ {#security}

Web管理パネルの左側で、**SECURITY**に移動します。

=== "Port Forwarding"

    ポートフォワーディングは、インターネット上のリモートサーバーやデバイスからプライベートネットワーク内のデバイスへアクセスできるようにします。
    
    ポートフォワーディングを設定するには、[Port Forwarding](../../interface_guide/port_forwarding.md) を参照してください。

=== "Management Control"

    Management Controlでは、ネットワークとルーターを不正アクセスから保護するためのさまざまなセキュリティ設定を構成できます。このページには以下のオプションがあります：

    * Local Access Control: ローカルネットワークに接続されたデバイスからルーターインターフェースへのアクセスを管理・制限します。
    * Remote Access Control: インターネット経由のリモートロケーションからルーターインターフェースへのアクセスを設定・制限し、外部脅威に対するセキュリティを強化します。
    * Open Ports on Router: ルーターで開いているポートを制御し、潜在的な脆弱性や不正アクセスを制限します。

    これらの設定は、安全なネットワーク環境を維持し、ルーターと接続デバイスの両方を保護するのに役立ちます。

=== "NAT Mode"

    NAT Modeページでは、Full Cone NATとSIP ALG（Application Layer Gateway）機能を有効または無効にできます。

    NAT設定については、[NAT Mode](../../interface_guide/nat_settings.md)を参照してください。

## アプリケーション {#applications}

Web管理パネルの左側で、**APPLICATIONS**に移動します。

=== "Plug-ins"

    プラグインは、既存のコンピュータープログラムに特定の機能を追加するソフトウェアコンポーネントで、機能のカスタマイズや拡張を可能にします。
    
    Plug-ins の設定については、[Plug-ins](../../interface_guide/plugins.md)を参照してください。

=== "Dynamic DNS"

    Dynamic DNS（DDNS）は、ドメインに関連付けられた IP アドレスをリアルタイムで自動検出し、更新します。ドメイン名をルーターの動的なパブリックIPアドレスに対応付けるため、固定IPアドレスがなくてもネットワークにリモートアクセスできます。
    
    Dynamic DNS の設定については、[Dynamic DNS](../../interface_guide/ddns.md)を参照してください。

=== "Network Storage"

    ネットワークストレージは、複数のユーザーやデバイスがネットワーク経由でファイルへアクセスし共有できる、集中型のデータストレージソリューションです。
    
    Network Storage の設定については、[Network Storage](../../interface_guide/network_storage.md)を参照してください。

<br>

=== "AdGuard Home"

    AdGuard Home は、ホームネットワークに接続されたすべてのデバイスで不要なコンテンツをフィルタリングする DNS サーバーとして動作する、ネットワーク全体の広告・トラッカーブロックソリューションです。
    
    AdGuard Home の設定については、[AdGuard Home](../../interface_guide/adguardhome.md)を参照してください。

=== "Tailscale"

    Tailscale は、どこからでもデバイスやアプリケーションにアクセスできる VPN サービスです。
    
    Tailscale の設定については、[Tailscale](../../interface_guide/tailscale.md)を参照してください。

=== "ZeroTier"

    ZeroTier は、インターネット上に安全な仮想ネットワークを作成し、デバイス同士を同じローカルネットワーク上にあるかのように接続できるソフトウェア定義ネットワーキングソリューションです。
    
    ZeroTier の設定については、[ZeroTier](../../interface_guide/zerotier.md)を参照してください。

=== "Tor"

    Tor は The Onion Router の略で、インターネット上で匿名通信を可能にするプライバシー重視のネットワークです。インターネットトラフィックを複数のボランティア運営サーバー（ノード）経由でルーティングし、ユーザーの場所や利用状況を分かりにくくすることで、オンライン活動の追跡を困難にします。
    
    * [Tor の設定方法](../../interface_guide/tor.md)

## システム {#system}

Web管理パネルの左側で、**SYSTEM**に移動します。

=== "Overview"

    Overview ページでは、ルーターの現在の状態とパフォーマンス指標をまとめて確認できます。このページでは次の情報を確認できます。

    * CPU Average Load: ルーター CPU の平均負荷を監視し、パフォーマンス評価や潜在的なボトルネックの把握に役立ちます。
    * Memory Usage: ルーターのメモリ使用量を確認し、リソース管理に役立ちます。
    * LED Control: ルーターの LED ライトをオンまたはオフに切り替え、表示をカスタマイズできます。
    * Flash Usage: ルーターのフラッシュストレージ使用量を確認し、ファームウェアや設定データ用の空き容量を把握できます。
    * Device Info: 稼働時間、ホスト名、モデル、アーキテクチャ、OpenWrt バージョン、カーネルバージョン、デバイス ID、デバイス MAC、デバイス S/N など、ルーターのシステム情報にアクセスできます。
    * External Storage: USB ドライブや TF カードなど、ルーターに接続された外部ストレージデバイスの状態を確認できます。
    
    これらの機能により、ルーターの動作を効果的に管理・監視するための重要な情報と制御を利用できます。 詳細は、[Overview](../../interface_guide/system_overview.md)を参照してください。

=== "Admin Password"

    Admin Passwordページでは、ルーターの管理インターフェースのパスワードを設定または変更できます。

    管理者パスワードは、次の要件を満たす必要があります。

    * 10文字以上63文字以下。
    * 文字（大文字小文字を区別）、数字、記号`` ! @ # $ % ^ & * ( ) _ + - = , . > < | ? / \ [ ] { } : ; " ' ` ~ ``を使用できます。
    * 大文字、小文字、数字、記号のうち少なくとも2種類が必要です。

    詳細は、[Admin Password](../../interface_guide/admin_password.md)を参照してください。

=== "Upgrade"

    Upgrade ページは、ルーターのファームウェアを最新バージョンへ更新し、性能、セキュリティ、新機能を向上させるために使用します。このページには 2 種類のアップグレード方法があります。

    * Firmware Online Upgrade: メーカーのサーバーで最新のファームウェアバージョンを自動的に確認します。オンラインで利用できる場合はインストールできます。
    * Firmware Local Upgrade: コンピューターからファームウェアファイルを手動でアップロードしてルーターを更新し、アップグレードバージョンとタイミングを制御できます。

    これらのオプションにより、ルーターを最新の改善や修正が含まれた状態に保てます。 詳細は、[Upgrade](../../interface_guide/upgrade.md)を参照してください。

=== "Scheduled Tasks"

    Scheduled Tasks ページでは、事前に定義したスケジュールに基づいて各種ルーター機能を自動化し、利便性と効率を高められます。このページの主な機能は次のとおりです。

    * LED Display Schedule: 特定の時間帯にルーターの LED ライトを自動的にオンまたはオフにするスケジュールを設定し、光害を減らせます。
    * Schedule Reboot: 指定した間隔でルーターを自動再起動するよう設定し、最適なパフォーマンスと安定性の維持に役立ちます。
    * 5GHz Wi-Fi Status Schedule: 5GHz Wi-Fi バンドを制御するスケジュールを設定し、ネットワーク可用性と消費電力を管理しやすくします。
    * 2.4GHz Wi-Fi Status Schedule: 2.4GHz Wi-Fi バンドを制御するスケジュールを設定し、ネットワーク可用性と消費電力を管理しやすくします。
    
    これらのスケジュール機能により、ルーターの動作をより細かく制御し、特定のニーズや好みに合わせられます。 詳細は、[Scheduled Tasks](../../interface_guide/scheduled_tasks.md)を参照してください。

<br>

=== "Time Zone"

    Time Zone ページでは、ルーターに正しいタイムゾーンを設定し、すべてのスケジュールタスク、ログ、システムイベントが現地時間に基づいて正確に記録されるようにします。この設定は、正確な記録の維持と時間ベース設定の適切な実行に重要です。 詳細は、[Time Zone](../../interface_guide/time_zone.md)を参照してください。

=== "Reset Firmware"

    Reset Firmware ページでは、現在のファームウェアバージョンをデフォルト設定へリセットし、すべてのカスタム設定を消去できます。この処理により、ルーターは現在インストールされているファームウェアバージョンのデフォルト設定に戻ります。継続的な問題のトラブルシューティングや、現在のファームウェアのデフォルト設定からやり直す場合に便利です。 詳細は、[Reset Firmware](../../interface_guide/reset_firmware.md)を参照してください。

=== "Log"

    Log ページでは、トラブルシューティングやパフォーマンス監視に役立つ、ルーターの動作やイベントを記録した各種ログへアクセスできます。このページには次の項目があります。

    * System Log: システムレベルのイベントや動作に関する詳細ログ。
    * Kernel Log: カーネルの処理やイベントに関するログ。
    * Crash Log: システムクラッシュやエラーの記録。重大な問題の診断に役立ちます。
    * Cloud Log: ルーターに統合された GoodCloud サービスに関連する操作や通信のログ。
    * Nginx Log: ルーターで Nginx Web サーバーを使用している場合のログ。Web トラフィックやサーバー動作の詳細を記録します。
    
    さらに、このページには Export Log ボタンがあり、収集されたすべてのログをテクニカルサポート分析用にエクスポートできます。この機能は、複雑な問題の診断や専門的な支援を受ける際に役立ちます。 詳細は、[Log](../../interface_guide/log.md)を参照してください。

=== "Advanced Settings"

    Advanced Settings ページでは、OpenWrt LuCI インターフェースを通じて高度な設定オプションへアクセスできます。経験豊富なユーザーは、基本インターフェースの範囲を超えてルーターの設定や機能を細かく調整できます。詳細なネットワーク設定、ファイアウォール設定、その他の高度なシステムカスタマイズが含まれます。 詳細は、[Advanced Settings](../../interface_guide/advanced_settings.md)を参照してください。
