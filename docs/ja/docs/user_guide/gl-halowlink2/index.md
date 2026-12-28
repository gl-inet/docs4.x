# HaLowLink 2ユーザーガイド {#halowlink-2-user-guide}

## 製品概要 {#product-overview}

HaLowLink 2は、住宅、農場、倉庫、離れた建物などでのIoT接続向けに設計された、長距離対応のWi-Fi HaLowルーターです。IEEE 802.11ahに基づくWi-Fi HaLowは、1 GHz未満の帯域で動作し、従来の高い周波数を使用するWi-Fiに比べて、通信距離が長く、壁などの障害物を透過しやすいという特徴があります。HaLowLink 2は、Wi-Fi HaLowに加えて、2.4 GHz Wi-FiとWAN/LAN Ethernet接続を備えています。HaLow対応デバイスを接続するほか、2台をペアで使用して、離れた場所にある通常のWi-Fiデバイスや有線デバイスまでネットワークを拡張できます。

![HaLowLink 2の概要](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/product_overview.png){class="glboxshadow"}

## HaLowLink 2の設定方法 {#how-to-set-up-halowlink-2}

### 1. アンテナを取り付ける {#1-install-the-antenna}

1. ルーターのアンテナ端子にHaLowアンテナを取り付けます。
2. ルーターをスタンドに取り付け、アンテナを垂直に保ちます。
3. 5V/2A電源アダプターでルーターの電源を入れ、起動するまで待ちます。

![アンテナの取り付け](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/install_antenna.png){class="glboxshadow" width="450"}

### 2. デバイスを接続する {#2-connect-your-device}

コンピューターやスマートフォンなどのデバイスを、次のいずれかの方法で設定対象のHaLowLink 2に接続します。

- **Ethernet:** Ethernetケーブルでデバイスをルーターの**LAN**ポートに接続します。
- **Wi-Fi:** デバイスでSettings -> WLANを開き、利用可能なネットワークの一覧からHaLowLink 2のWi-Fiネットワーク名（**SSID**）を探します。**Wi-Fi Key**を入力して接続します。初期設定のネットワーク名とパスワードは、HaLowLink 2の底面ラベルに記載されています。

!!! Tip

    通常のスマートフォンやノートパソコンは、HaLowLink 2の2.4 GHz Wi-FiまたはLANポートに接続します。1 GHz未満のWi-Fi HaLowネットワークに接続するには、HaLow対応デバイスが必要です。

### 3. Web管理パネルにログインする {#3-log-in-to-web-admin-panel}

接続したデバイスでWebブラウザーを開き、アドレスバーに[http://192.168.8.1](http://192.168.8.1)を入力します。画面の案内に従って管理者パスワードとWi-Fiネットワークを設定し、初期設定を完了します。

![Webログイン：管理者パスワード](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/login1.png){class="glboxshadow"}
<small>（管理者パスワードの設定）</small>

![Webログイン：Wi-Fiネットワーク](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/login2.png){class="glboxshadow"}
<small>（Wi-Fiネットワークの設定）</small>

### 4. ルーターのインターネット接続を設定する {#4-router-internet-setup}

HaLowLink 2をEthernetまたはRepeaterでインターネットに接続します。Multi-WAN機能でインターネット接続のフェイルオーバーや負荷分散を使用する場合は、EthernetとRepeaterの両方を設定してください。

=== "Ethernet"

    1. EthernetケーブルでHaLowLink 2の**WAN**ポートをモデムまたは上流ルーターに接続します。
    2. 接続が有効になると、HaLowLink 2のステータスLEDが緑色に点灯します。
    3. HaLowLink 2のWeb管理パネルにログインし、**INTERNET** -> **Ethernet**セクションに移動します。接続が有効な場合、IPアドレスやゲートウェイなどのEthernet接続の詳細が表示されます。

=== "Repeater"

    1. HaLowLink 2のWeb管理パネルにログインし、**INTERNET** -> **Repeater**セクションに移動します。
    2. **Connect**をクリックし、周辺のWi-Fiネットワークを検索します。
    3. 利用可能なネットワークの一覧から上流ルーターのWi-Fiを選択し、正しいパスワードを入力して接続します。
    4. 接続が有効になると、HaLowLink 2のステータスLEDが緑色に点灯し、INTERNETページにIPアドレスやゲートウェイなどのRepeater接続の詳細が表示されます。

### 5. HaLowLink 2に接続する {#5-connect-to-halowlink-2}

カメラ、センサー、コンピューターなどのデバイスを、**Ethernetケーブル**、**2.4 GHz Wi-Fi**、または**1 GHz未満のHaLow Wi-Fi**でHaLowLink 2に接続します。

接続したデバイスがネットワークにアクセスできることを確認します。HaLowの接続が弱い、または不安定な場合は、デバイス同士を近づけ、大きな障害物や金属製キャビネットから離してください。

*Wi-Fi HaLowの通信距離は、障害物、干渉、設置環境に応じて最大1 km（0.6マイル）に達する場合があります。*

## 1台で通信範囲を拡張する {#using-a-single-unit-to-extend-coverage}

既存のメインルーターが1 GHz未満のWi-Fiに対応していない場合、離れたIoTデバイスまで電波が届かないことがあります。HaLowLink 2を追加すると、1 GHz未満のHaLow無線で最大1 km（0.6マイル）まで通信範囲を拡張し、離れたカメラ、センサーなどのスマートデバイスとの接続を維持できます。

![1台を使用したネットワーク構成](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-1.jpg){class="glboxshadow"}

上図のように、**HaLowLink 2** `192.168.20.0/24`は、EthernetケーブルまたはWi-Fiで上流のメインルーター**GL-BE9300 Flint 3** `192.168.8.0/24`に接続します。Wi-Fiで接続する場合は、リピーターとして設定します。これにより、離れた場所にあるカメラやセンサーなどのデバイスも、2.4 GHzまたは1 GHz未満の帯域でWi-Fiに接続できます。

## 2台でさらに遠くまで接続する {#using-two-units-for-further-distance}

カメラ、センサーなどのIoTデバイスがメインの建物から離れすぎている場合は、2台のHaLowLink 2をペアで使用できます。メイン側のユニットはEthernetでインターネットに接続します。リモート側のユニットは、最大1 km*の長距離に対応する1 GHz未満のHaLow Wi-Fiでメイン側に接続し、リモート拠点に2.4 GHz Wi-Fiを提供します。

![2台を使用したネットワーク構成](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-2.png){class="glboxshadow"}

*Wi-Fi HaLowの通信距離は、障害物、干渉、設置環境に応じて最大1 km（0.6マイル）に達する場合があります。*

!!! note "サブネットの競合を確認する"

    2台のHaLowLink 2を使用する場合は、上流ルーター（存在する場合）、メイン側のHaLowLink 2、リモート側のHaLowLink 2が、それぞれ異なるLANサブネットを使用していることを確認してください。競合が報告された場合は、そのユニットで**NETWORK** -> **Subnet**を開き、**Main Network**の**Edit**をクリックして、**Router IP Address**を未使用のサブネットに変更します。

    たとえば、`192.168.20.0/24`サブネットがこの構成内の他のルーターで使用されていない場合に限り、初期設定のIPアドレス`192.168.8.1`を`192.168.20.1`に変更します。変更を適用し、デバイスを再接続して、新しいアドレスでログインします。以降の設定手順では、そのアドレスを使用してください。

## ローカルでのカメラアクセス {#local-camera-access}

このセクションでは、メインルーターのLAN上のNVRやPCから、HaLowLink 2に接続されたカメラにアクセスする方法を説明します。次のいずれかの方法を選択してください。

![カメラへのアクセス構成](https://static.gl-inet.com/docs/router/en/4/user_guide/halowlink2/topology-3.png){class="glboxshadow"}

### 始める前に {#before-you-begin}

- メインルーターとHaLowLink 2の両方にログインします。
- メインルーターからHaLowLink 2に割り当てられたWAN IPアドレスを記録します。以降の設定で必要になる場合があります。
- カメラのMACアドレスと現在のIPアドレスを記録します。
- カメラが使用するポートを確認します。一般的なポートは次のとおりです。

    | ポート | プロトコル | 用途 |
    | --------- | -------- | ------------------------------------------------ |
    | 554 | TCP | RTSP映像ストリーム |
    | 80 / 8080 | TCP | HTTP / ONVIF制御 |
    | 8000 | TCP | メーカー独自のストリーミング（モデルによって異なります） |
    | 3702 | UDP | ONVIF WS-Discovery（マルチキャスト`239.255.255.250`） |

### 方法1. Access Pointモード {#method-1-access-point-mode}

この構成では、HaLowLink 2はアクセスポイントとして動作し、NATとDHCPの機能が無効になります。メインルーターがNATを処理し、DHCPサーバーとして動作します。メインルーターとHaLowLink 2に接続されたすべてのデバイスは、メインルーターからアドレスを取得し、同じサブネットに属します。

**注意**: Access Pointモードに切り替えると、HaLowLink 2の元のLAN IPアドレスではWeb管理パネルにアクセスできなくなります。上流ルーターにログインして、HaLowLink 2に割り当てられたIPアドレスを確認し、そのIPアドレスでHaLowLink 2のWeb管理パネルにアクセスしてください。上流ルーターにアクセスできない場合は、HaLowLink 2のResetボタンを**4秒間**押し続けると、初期設定のRouterモードに戻ります。

次の手順でHaLowLink 2をアクセスポイントとして設定します。

1. EthernetケーブルでメインルーターのLANポートとHaLowLink 2のWANポートを接続します。HaLowルーターのLANポートには何も接続しないでください。

2. HaLowLink 2のWeb管理パネルにログインし、**NETWORK** -> **Network Mode**に移動します。**Access Point**モードを選択し、**Apply**をクリックします。

3. メインルーターにログインし、リモートカメラ用のDHCP予約を作成します。ルーターやカメラの再起動でIPアドレスが変わらないように、`192.168.8.100`など、メインサブネット内の固定IPアドレスを割り当てます。

4. 自動検出またはIPアドレスの手動入力により、カメラをNVRに追加します。

**注意:** すべてのデバイスが同じブロードキャストドメインに属するため、この方法ではONVIFとmDNSの自動検出を維持できます。

### 方法2. 二重NATとポートフォワーディング {#method-2-double-nat-with-port-forwarding}

ブロードキャストトラフィックを分離するなど、HaLowLink 2の独立したサブネットを維持する場合は、この方法を使用します。

HaLowLink 2とメインルーターの両方でNATとDHCPが有効なままになるため、このネットワーク構成では二重NATになります。

1. EthernetケーブルでメインルーターのLANポートとHaLowLink 2のWANポートを接続します。HaLowルーターのLANポートには何も接続しないでください。

    メインルーターとHaLowLink 2をWi-Fiで接続する場合は、HaLowLink 2をリピーターとして設定します。

2. HaLowLink 2のWeb管理パネルにログインし、**NETWORK** -> **Subnet**に移動します。**Main Network**の**Edit**をクリックし、**Address Reservation**を探します。

3. カメラのDHCP予約を作成し、ルーターやカメラの再起動でIPアドレスが変わらないように、`192.168.20.100`などの固定IPアドレスを割り当てます。

4. **SECURITY** -> **Port Forwarding**を開きます。NVRで必要な各ポートの転送ルールを作成します。

    たとえば、`HaLowLink 2's WAN IP:554`を`Camera's IP:554`に転送します。HTTP、ONVIF、メーカー独自のストリーミングポートについても同様に設定します。カメラのポートをインターネットに公開しないでください。

5. NVRで、`rtsp://HaLowLink 2's WAN IP:554/...`などの転送先アドレスを使用して、カメラを手動で追加します。

### 接続を確認する {#verify-connection}

方法1を使用する場合は、メインルーターに接続したNVRまたはPCから`ping <camera-ip>`を実行します。

方法2を使用する場合は、メインルーターに接続したNVRまたはPCから、たとえば`nc -vz <halowlink2-wan-ip> 554`を実行して、転送したRTSPポートをテストします。転送先のRTSP URLをVLCで開き、ストリームが再生されることを確認します。

## インターネット {#internet}

以下のセクションでは、HaLowLink 2のWeb管理パネルの左側ナビゲーションバーにある各メニューを説明します。

Web管理パネルの左側で、**INTERNET**に移動します。

このページには、ルーターのインターネット接続状態、Wi-Fiの状態、接続デバイス数が表示されます。また、EthernetとRepeaterの2つのインターネット接続を設定できます。Setup Wizardを使用すると、案内に従ってインターネット接続を設定できます。詳細は、[Internet](../../interface_guide/internet.md)を参照してください。

## Wireless {#wireless}

Web管理パネルの左側で、**WIRELESS**に移動します。

Wirelessページでは、Main Network、HaLow Network（1 GHz未満）、Guest Network、IoT NetworkなどのWi-Fiネットワークを設定できます。対応するWi-Fi帯域はモデルによって異なります。詳細は、[Wireless](../../interface_guide/wireless.md)を参照してください。

## クライアント {#clients}

Web管理パネルの左側で、**CLIENTS**に移動します。

Clientsページには、接続中のデバイスに関する情報が表示されます。各クライアントの名前、IPアドレスとMACアドレス、ダウンロード速度とアップロード速度、総トラフィックを確認でき、クライアントのブロックやその他の操作も行えます。詳細は、[Clients](../../interface_guide/clients.md)を参照してください。

## クラウドサービス {#cloud-services}

Web管理パネルの左側で、**CLOUD SERVICES**に移動します。

=== "GL.iNet Account"

    GL.iNet Accountを使用すると、デバイスとクラウドサービスを接続して管理できます。GoodCloudとglinet Appの両方にシームレスにアクセスでき、安全で快適に利用できます。これにより、いつでもどこからでも、より便利にネットワークを管理できます。詳細は、[GL.iNet Account](../../interface_guide/glinet_account.md)を参照してください。

=== "GoodCloud"

    [GL.iNet GoodCloud](https://www.goodcloud.xyz){target="_blank"}を使用すると、GL.iNetルーターに簡単にリモートアクセスして管理できます。詳細は、[GoodCloud](../../interface_guide/cloud.md)を参照してください。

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

    OpenVPNは、仮想プライベートネットワークの技術を使用して、安全なサイトツーサイト接続またはポイントツーポイント接続を確立するオープンソースのVPNプロトコルです。

    HaLowLink 2およびその他のGL.iNetルーターはOpenVPNプロトコルに対応しており、OpenVPNサーバーとして設定できます。詳細は、[OpenVPN Server](../../interface_guide/openvpn_server.md)を参照してください。

=== "WireGuard Server"

    WireGuard®は、最新の暗号技術を利用する、シンプルで高速な現代的なVPNです。IPSecより高速で、シンプルかつ軽量で、使いやすく、複雑さを回避することを目指しています。

    HaLowLink 2およびその他のGL.iNetルーターはWireGuardプロトコルに対応しており、WireGuardサーバーとして設定できます。詳細は、[WireGuard Server](../../interface_guide/wireguard_server.md)を参照してください。

## ネットワーク {#network}

Web管理パネルの左側で、**NETWORK**に移動します。

=== "Multi-WAN"

    Multi-WANでは、EthernetとRepeaterのインターネット接続を設定できます。Failoverモードでは、使用中の接続で障害が発生すると、もう一方の利用可能な接続に自動的に切り替わります。詳細は、[Multi-WAN](../../interface_guide/multi-wan.md)を参照してください。

=== "Subnet"

    Subnetページでは、Main Network、Guest Network、IoT Network、カスタムVLANネットワークを一元的に設定・管理できます。複数のサブネットを作成・管理して、異なる種類のデバイスやトラフィックを分離できます。詳細は、[Subnet](../../interface_guide/subnet.md)を参照してください。

=== "Ethernet Port"

    Ethernet Portページには、ルーターのすべてのインターフェースが表示されます。各インターフェースの接続状態の確認、Ethernetポートの役割（WANまたはLAN）の管理、MACアドレス、ネゴシエート速度、現在のリンク状態などの詳細の確認ができます。また、作成済みの任意のサブネットに物理インターフェースを割り当てることもできます。詳細は、[Ethernet Port](../../interface_guide/ethernet_port_v4.10.md)を参照してください。

=== "DNS"

    DNSページでは、カスタムDNSサーバーの設定、DNSリバインディング攻撃対策の有効化、すべてのクライアントのDNS設定の上書き、カスタムDNSによるVPN DNSの上書きの許可を設定できます。上流デバイスから自動取得したDNSサーバーを使用するか、カスタムDNSサーバーを手動で指定できます。詳細は、[DNS](../../interface_guide/dns.md)を参照してください。

<br>

=== "IPv6"

    IPv6（Internet Protocol version 6）は、IPv4の後継として設計された最新のインターネットプロトコルです。アドレス空間が大幅に拡大され、事実上無制限の一意のIPアドレスを利用できます。これは、増え続けるインターネット接続デバイスへの対応に不可欠です。詳細は、[IPV6](../../interface_guide/ipv6.md)を参照してください。

=== "IGMP Snooping"

    IGMPスヌーピングは、Ethernetスイッチでマルチキャストトラフィックを管理・制御するためのネットワーク最適化技術です。詳細は、[IGMP Snooping](../../interface_guide/igmp_snooping.md)を参照してください。

=== "Network Mode"

    ネットワークモードは、デバイスがネットワークに接続し、他のデバイスと通信する方法を決定する設定です。詳細は、[Network Mode](../../interface_guide/network_mode.md)を参照してください。

=== "Network Acceleration"

    ネットワークアクセラレーションは、CPU負荷を減らし、トラフィックパケットの転送を高速化できます。詳細は、[Network Acceleration](../../interface_guide/network_acceleration.md)を参照してください。

## フロー制御 {#flow-control}

Web管理パネルの左側で、**FLOW CONTROL**に移動します。ここでParental Controlを有効にできます。

お子様がよく使用するスマートフォンやタブレットなどのデバイスで、インターネットをブロックする時間帯を設定できます。また、不適切なアプリやWebサイトをブロックし、お子様の睡眠の質とオンライン環境を守ることができます。詳細は、[Parental Control](../../interface_guide/parental_control_v4.9.md)を参照してください。

## セキュリティ {#security}

Web管理パネルの左側で、**SECURITY**に移動します。

=== "Port Forwarding"

    ポートフォワーディングを使用すると、インターネット上のリモートサーバーやデバイスからプライベートネットワーク内のデバイスにアクセスできます。詳細は、[Port Forwarding](../../interface_guide/port_forwarding.md)を参照してください。

=== "Admin Access"

    Admin Accessでは、不正アクセスからネットワークとルーターを保護するための各種セキュリティ設定を行えます。このページには次のオプションがあります。

    * Local Access Control: ローカルネットワークに接続されたデバイスからルーターの管理画面へのアクセスを管理・制限します。
    * Remote Access Control: インターネット経由のリモート拠点からルーターの管理画面へのアクセスを設定・制限し、外部の脅威に対するセキュリティを強化します。
    * Open Ports on Router: ルーターで開くポートを制御し、潜在的な脆弱性や不正アクセスを抑えます。

    詳細は、[Admin Access](../../interface_guide/admin_access.md)を参照してください。

=== "NAT Mode"

    NAT Modeページでは、Full Cone NATとSIP ALGの機能を有効または無効にできます。詳細は、[NAT Mode](../../interface_guide/nat_settings.md)を参照してください。

## アプリケーション {#applications}

Web管理パネルの左側で、**APPLICATIONS**に移動します。

=== "Plug-ins"

    プラグインは、既存のコンピュータープログラムに特定の機能を追加し、カスタマイズや機能拡張を可能にするソフトウェアコンポーネントです。詳細は、[Plug-ins](../../interface_guide/plugins.md)を参照してください。

=== "Dynamic DNS"

    Dynamic DNS（DDNS）は、ドメインに関連付けられたIPアドレスをリアルタイムで自動検出・更新します。ドメイン名をルーターの動的なパブリックIPアドレスに対応付けることで、固定IPアドレスがなくてもネットワークにリモートアクセスできます。詳細は、[Dynamic DNS](../../interface_guide/ddns.md)を参照してください。

## システム {#system}

Web管理パネルの左側で、**SYSTEM**に移動します。

=== "Overview"

    Overviewページでは、ルーターの現在の状態とパフォーマンス指標をまとめて確認できます。次の情報が表示されます。

    * CPU Average Load: ルーターのCPUの平均負荷を監視し、パフォーマンスの評価や潜在的なボトルネックの特定に役立てます。
    * Memory Usage: ルーターのメモリー使用量を確認し、リソースを管理します。
    * LED Control: ルーターのLEDをオンまたはオフにして、デバイスの表示をカスタマイズします。
    * Flash Usage: フラッシュストレージの使用量を確認し、ファームウェアと設定データ用の空き容量を確保します。
    * Device Info: 稼働時間、ホスト名、モデル、アーキテクチャ、OpenWrtバージョン、カーネルバージョン、デバイスID、デバイスMAC、デバイスS/Nなど、システムの詳細情報を確認します。
    * External Storage: USBドライブやTFカードなど、ルーターに接続された外部ストレージデバイスの状態を確認します。

    これらの情報と制御機能により、ルーターの動作を効果的に管理・監視できます。詳細は、[Overview](../../interface_guide/system_overview.md)を参照してください。

=== "Admin Password"

    Admin Passwordページでは、ルーターの管理画面のパスワードを管理し、許可されたユーザーのみが設定を変更できるようにします。詳細は、[Admin Password](../../interface_guide/admin_password.md)を参照してください。

=== "Upgrade"

    Upgradeページでは、ルーターのファームウェアを最新バージョンに更新し、パフォーマンス、セキュリティ、新機能の改善を適用できます。次の2つの更新方法があります。

    * Firmware Online Upgrade: メーカーのサーバーで最新のファームウェアを自動的に確認します。オンラインで入手可能な場合は、最新バージョンをインストールできます。
    * Firmware Local Upgrade: コンピューターからファームウェアファイルを手動でアップロードし、更新バージョンとタイミングを指定してルーターを更新します。

    これらの方法で、ルーターに最新の改善と修正を適用できます。詳細は、[Upgrade](../../interface_guide/upgrade.md)を参照してください。

=== "Scheduled Tasks"

    Scheduled Tasksページでは、あらかじめ設定したスケジュールに従って各種ルーター機能を自動化し、利便性と効率を高めることができます。主な機能は次のとおりです。

    * LED Display Schedule: ルーターのLEDを自動的にオンまたはオフにするスケジュールを設定し、特定の時間帯の不要な照明を減らします。
    * Schedule Reboot: 指定した間隔でルーターを自動再起動し、パフォーマンスと安定性を維持します。
    * Wi-Fi Status Schedule: 2.4GHz Wi-Fiを制御するスケジュールを設定し、ネットワークの可用性と消費電力を管理します。

    これらのスケジュール設定により、ルーターの動作をニーズや好みに合わせて細かく制御できます。詳細は、[Scheduled Tasks](../../interface_guide/scheduled_tasks.md)を参照してください。

<br>

=== "Time Zone"

    Time Zoneページでは、ルーターに正しいタイムゾーンを設定し、スケジュールされたタスク、ログ、システムイベントを現地時間に合わせて正確に記録します。この設定は、正確な記録と時間に依存する設定の適切な実行に重要です。詳細は、[Time Zone](../../interface_guide/time_zone.md)を参照してください。

=== "Reset Firmware"

    Reset Firmwareページでは、ルーターの現在のファームウェアを初期設定に戻し、すべてのカスタム設定を消去できます。インストール済みのファームウェアバージョンの初期設定が復元されます。継続的な問題の解決や、現在のファームウェアの初期設定からやり直す場合に役立ちます。詳細は、[Reset Firmware](../../interface_guide/reset_firmware.md)を参照してください。

=== "Log"

    Logページでは、ルーターの動作やイベントを記録する各種ログを確認でき、トラブルシューティングとパフォーマンスの監視に役立ちます。次のログがあります。

    * System Log: システムレベルのイベントや動作の詳細ログです。
    * Kernel Log: カーネルの処理やイベントに関するログです。
    * Crash Log: システムのクラッシュやエラーの記録で、重大な問題の診断に役立ちます。
    * Cloud Log: ルーターに統合されたGoodCloudサービスに関連するやり取りや動作のログです。
    * Nginx Log: ルーターがNginx Webサーバーを使用している場合に、Webトラフィックやサーバーの動作を記録するログです。

    また、Export Logボタンで収集したすべてのログをエクスポートし、テクニカルサポートに分析を依頼できます。この機能は、複雑な問題の診断や専門的な支援を受ける際に役立ちます。詳細は、[Log](../../interface_guide/log.md)を参照してください。

=== "Advanced Settings"

    Advanced Settingsページでは、OpenWrt LuCIインターフェースを通じて詳細な設定オプションにアクセスできます。経験豊富なユーザーは、基本画面の範囲を超えてルーターの設定や機能を調整できます。詳細なネットワーク設定、ファイアウォール設定、その他の高度なシステムカスタマイズなどが含まれます。詳細は、[Advanced Settings](../../interface_guide/advanced_settings.md)を参照してください。
