# Velica 7 Mesh Hub（GL-VB7200BE）ユーザーガイド {#velica-7-mesh-hub-gl-vb7200be-user-guide}

## 製品概要 {#product-overview}

Velica 7 Mesh Hub（GL-VB7200BE）は、Velica 7 Mesh Systemのメインルーターとして機能するデュアルバンドWi-Fi 7ルーターです。Wi-Fi速度は合計で最大7.2 Gbpsです。2.5GbEイーサネットポートを5つ、USB 3.0ポートを1つ、ネットワーク状態の確認やMeshの基本設定ができる1.47インチのタッチスクリーンを搭載しています。単体で使用することも、Velica 7 Mesh NodeとペアリングしてWi-Fiのカバー範囲を広げることもできます。ご自宅の環境に合わせて、有線または無線のバックホールを選択できます。

![GL-VB7200BEのインターフェース](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/vb7200be_overview.png){class="glboxshadow"}

## タッチスクリーン {#touchscreen}

横方向にスクロールまたはスワイプすると、タッチスクリーンの各画面を確認できます。

<div class="gl-touchscreen-gallery" role="region" aria-label="タッチスクリーンの表示" tabindex="0" markdown="1">

<figure markdown="1">

![起動中](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/booting.png){width="200"}

<figcaption>起動中</figcaption>
</figure>

<figure markdown="1">

![言語の選択](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/language.png){width="200"}

<figcaption>言語を選択します。</figcaption>
</figure>

<figure markdown="1">

![接続](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/connect.png){width="200"}

<figcaption>初期設定を完了するには、Wi-Fiまたはイーサネットケーブルでデバイスをハブに接続します。</figcaption>
</figure>

<figure markdown="1">

![インターネット](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/internet.png){width="200"}

<figcaption>4つのインターネット接続の状態</figcaption>
</figure>

<figure markdown="1">

![Mesh](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/mesh.png){width="200"}

<figcaption>このハブに接続されているノード数が表示されます。<strong>Scan Nodes</strong>をタップすると、近くのMeshノードのスキャンが始まります。</figcaption>
</figure>

<figure markdown="1">

![速度テスト](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/speedtest.png){width="200"}

<figcaption>速度テストを実行すると、ダウンロード速度、アップロード速度、ping、バッファブロートを確認できます。</figcaption>
</figure>

<figure markdown="1">

![ネットワーク品質](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/network_quality.png){width="200"}

<figcaption>Network Qualityを有効にすると、ネットワークの遅延、DNS、パケット損失をリアルタイムで監視できます。</figcaption>
</figure>

<figure markdown="1">

![その他の設定](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/more_settings.png){width="200"}

<figcaption>Wi-Fi、クライアント、VPN、ポートなどの設定を管理できます。</figcaption>
</figure>

<figure markdown="1">

![画面ロック](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/lock_screen.png){width="200"}

<figcaption>画面上部から下にスワイプすると、画面の明るさを調整したり、画面をロックしたりできます。</figcaption>
</figure>

<figure markdown="1">

![スリープ解除時の画面](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/wakeup_screen.png){width="200"}

<figcaption>デフォルトでは、スリープ解除時の画面に曜日、日付、時刻が表示されます。この画面はWeb管理パネルでカスタマイズできます。</figcaption>
</figure>

<figure markdown="1">

![ネットワークの修復](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/repair.png){width="200"}

<figcaption><strong>Reset</strong>ボタンを4秒間長押ししてから離すと、ネットワークが修復されます。修復中はハブの電源を切らないでください。</figcaption>
</figure>

<figure markdown="1">

![工場出荷時の設定へのリセット](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/touchscreen/reset.png){width="200"}

<figcaption><strong>Reset</strong>ボタンを10秒間長押ししてから離すと、ハブが工場出荷時の設定に戻ります。リセット中はハブの電源を切らないでください。</figcaption>
</figure>

</div>

## Velica 7 Hubの設定方法 {#how-to-set-up-velica-7-hub}

購入した製品に応じて、以下の設定手順を選択してください。

- **Velica 7 Mesh Hub単体** の場合は、[ハブ単体の設定](#set-up-a-single-hub)を参照してください。
- **Velica 7 Mesh System**（ハブGL-VB7200BEが1台、ノードGL-VB3600BEが2台付属するキット）の場合は、[Meshシステムの設定](#set-up-the-mesh-system)を参照してください。

### ハブ単体の設定 {#set-up-a-single-hub}

1. Velica 7 Mesh Hubをインターネット回線に接続してから電源を入れます。

    モデムを使用する場合は、モデムの電源アダプターを抜いて1～2分待ちます。再び電源に接続し、モデムが起動するまで約2分待ちます。

    モデムのLANポートとハブのデフォルトの **WAN** ポートをイーサネットケーブルで接続します。壁のイーサネット端子からインターネットに接続する場合は、その端子とハブのデフォルトのWANポートを直接接続します。

    次に、付属の12V/3A電源アダプターを使用してハブの電源を入れます。

    ![モデムへの接続と電源投入](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/modem_connect.png){class="glboxshadow"}

2. 以下のいずれかの方法で、デスクトップパソコン、ノートパソコン、スマートフォンなどのデバイスをハブに接続します。ハブのタッチスクリーンに表示される手順に従って接続することもできます。

    - **イーサネット**　デバイスとハブのLANポートをイーサネットケーブルで接続します。  
        ![イーサネットによるクライアント接続](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/client_connect1.png){class="glboxshadow" width="460"}
    - **Wi-Fi用QRコード**　ハブ底面のラベルにあるQRコードをスキャンし、確認画面で **Join** をタップします。  
        ![QRコードによるWi-Fi接続](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/client_connect2.png){class="glboxshadow" width="460"}
    - **Wi-Fiへの手動接続**　デバイスのWi-Fi一覧からデフォルトのWi-Fiネットワークを探します。ハブ底面のラベルに記載されたWi-Fiパスワードを使用して接続します。正確なネットワーク名はハブのラベルを確認してください。  
        ![手動でのWi-Fi接続](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/client_connect3.png){class="glboxshadow" width="460"}

3. 接続したデバイスでWebブラウザーを開き、アドレスバーに[http://192.168.8.1](http://192.168.8.1){target="_blank"}を入力してWeb管理パネルにアクセスします。

    右上で使用する言語を選択し、管理者パスワードを作成します。

    ![管理者パスワード](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/web_login1.png){class="glboxshadow"}

    次に、Wi-Fiネットワークを設定し、初期設定を完了します。

    ![Wi-Fiの設定](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-vb7200be/web_login2.png){class="glboxshadow"}

    [GL.iNetアプリ](https://www.gl-inet.com/app/){target="_blank"}をインストールして設定することもできます。スマートフォンをハブのWi-Fiに接続してアカウントにログインします。新しいデバイスを追加し、アプリ内の設定手順に従います。

4. インターネット接続を確認します。

    接続したデバイスでWebサイトを開き、インターネットにアクセスできることを確認します。ハブのタッチスクリーンやWeb管理パネルでも接続状態を確認できます。

    接続できない場合は、モデムとイーサネットケーブルを確認してから、Web管理パネルのINTERNETページで接続設定を確認してください。詳しくは、[イーサネット接続の設定](../../interface_guide/internet_ethernet.md)を参照してください。

5. （任意）リピーター、テザリング、モバイル回線など、他の方法でインターネットに接続する場合は、以下の該当する手順を参照してください。

    - [リピーター接続の設定](../../interface_guide/internet_repeater.md)

    - [テザリング接続の設定](../../interface_guide/internet_tethering.md)

    - [モバイル回線接続の設定](../../interface_guide/internet_cellular_v4.10.md#non-cellular-routers)

### Meshシステムの設定 {#set-up-the-mesh-system}

Velica 7 Mesh Systemには、**ハブ（GL-VB7200BE）1台とノード（GL-VB3600BE）2台** が含まれています。3台は工場出荷時にペアリング済みのため、付属のノードは自動的にハブに接続できます。

1. まず、上記の[ハブ単体の設定](#set-up-a-single-hub)に従ってハブの初期設定を完了します。ハブがオンラインになっていることを確認してから、ノードの電源を入れてください。

2. 設置環境に合ったバックホール方式を選択します。

    - **無線バックホール**（推奨）　イーサネットケーブルは不要です。ハブのWi-Fiが届く範囲内で、カバー範囲を広げたい場所に各ノードを設置します。

    - **有線バックホール**（任意）　Cat6/Cat6A以上のケーブルを使用して、ハブのLANポートの1つとノードのイーサネットポートのいずれかを接続します。壁のイーサネット端子を使用する場合は、その端子がハブのLANに配線されていることを確認してください。

3. 付属の5V/3A USB-C電源アダプターを使用して各ノードの電源を入れます。

    ノードは自動的にMeshネットワークに参加し、ハブのWi-Fiネットワーク名とパスワードを同期します。ハブのタッチスクリーンまたはWeb管理パネルのMESHページで、両方のノードがオンラインになっていることを確認します。

4. Wi-FiまたはイーサネットケーブルでデバイスをMeshシステムに接続します。これで家中でWi-Fi 7のMeshネットワークを利用できます。

## Web管理パネルへのログイン {#log-in-to-web-admin-panel}

その他の設定を管理するには、Velica 7のWeb管理パネルにログインします。

まず、デスクトップパソコン、ノートパソコン、スマートフォンなどのデバイスを、Wi-FiまたはイーサネットケーブルでVelica 7のMeshネットワークに接続します。

次に、Webブラウザーを開き、アドレスバーに `192.168.8.1` を入力してログインページを開きます。管理者パスワードを入力すると、Velica 7のWeb管理パネルにログインできます。

以下では、Web管理パネルの左側のナビゲーションバーにある各メニューについて説明します。

## インターネット {#internet}

Web管理パネルの左側で、**INTERNET** を選択します。

このページには、ルーターのインターネット接続状態、Wi-Fiの状態、接続デバイス数が表示されます。ルーターのモデルに応じて、イーサネット、リピーター、テザリング、モバイル回線の最大4種類のインターネット接続方法を設定できます。Setup Wizardの案内に従ってインターネット接続を設定することもできます。詳しくは、[インターネット](../../interface_guide/internet.md)を参照してください。

## DNS {#dns}

Web管理パネルの左側で、**DNS** を選択します。

DNS（ドメインネームシステム）は、デバイスがインターネット上のリソースにアクセスできるよう、ドメイン名をIPアドレスに変換します。ルーターは接続デバイスからのDNSクエリを上流のリゾルバーに転送し、結果をデバイスに返します。結果をローカルにキャッシュすることもできます。

このページでは、上流ネットワークが自動的に割り当てたDNSサーバーを使用するか、独自のDNSサーバーを指定できます。DNSオプションの設定や静的ホストエントリの追加も可能です。詳しくは、[DNS](../../interface_guide/dns_v4.11.md)を参照してください。

## ワイヤレス {#wireless}

Web管理パネルの左側で、**WIRELESS** を選択します。

このページでは、MLO Wi-Fi、メインネットワーク、ゲストネットワーク、IoTネットワークを設定できます。MLO Wi-Fiネットワークを作成する場合は、2.4 GHzと5 GHzの両方を選択してください。メインネットワーク、ゲストネットワーク、IoTネットワークでは、周波数帯ごとに設定できます。詳しくは、[ワイヤレス](../../interface_guide/wireless.md)を参照してください。

## Mesh {#mesh}

Web管理パネルの左側で、**MESH** を選択します。

Meshは、Wi-Fi EasyMesh™規格に基づき、家全体のWi-Fiカバー範囲を広げてシームレスなローミングを可能にする機能です。Velica 7 Mesh Systemに付属する2台のノードは、工場出荷時にハブとペアリング済みで、[Meshシステムの設定](#set-up-the-mesh-system)時に自動的にネットワークに参加します。ノード管理の基本については、[Mesh](../../interface_guide/mesh.md#manage-nodes)を参照してください。

## クライアント {#clients}

Web管理パネルの左側で、**CLIENTS** を選択します。

このページには、接続デバイスの情報が表示されます。クライアントごとに名前、IPアドレス、MACアドレス、ダウンロード速度、アップロード速度、総通信量を確認でき、クライアントのブロックなどの操作も行えます。詳しくは、[クライアント](../../interface_guide/clients.md)を参照してください。

## クラウドサービス {#cloud-services}

Web管理パネルの左側で、**CLOUD SERVICES** を選択します。

=== "GL.iNet Account"

    GL.iNetアカウントでは、デバイスやクラウドサービスを接続して管理できます。GoodCloudとglinetアプリの両方にスムーズかつ安全にアクセスでき、いつでもどこからでもネットワークを手軽に管理できます。詳しくは、[GL.iNetアカウント](../../interface_guide/glinet_account.md)を参照してください。

=== "GoodCloud"

    GL.iNet [GoodCloud](https://www.goodcloud.xyz){target="_blank"}を使用すると、GL.iNetルーターに簡単にリモートアクセスして管理できます。詳しくは、[GoodCloud](../../interface_guide/cloud.md)を参照してください。

=== "GoodPAS"

    GoodPASは、シームレスなリモートアクセスとデバイス管理を実現する高度なネットワーク機能です。GL.iNetルーターとの統合専用に設計されており、トラフィック難読化機能を備えたAmneziaWGプロトコルを使用して、安全で安定した接続を確保します。GoodPASを使用すると、ホームネットワークにリモートアクセスできます。自宅のルーターがGoodPASの出口ノードとして機能している場合、GoodPAS経由で送信されるインターネットトラフィックには、そのルーターのWANパブリックIPアドレスが使用されます。詳しくは、[GoodPAS](../../interface_guide/goodpas.md)を参照してください。

## VPN {#vpn}

Web管理パネルの左側で、**VPN** を選択します。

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

    Velica 7 Mesh Hubおよびその他のGL.iNetルーターはOpenVPNプロトコルに対応しており、OpenVPNサーバーとして設定できます。詳細は、[OpenVPN Server](../../interface_guide/openvpn_server.md)を参照してください。

=== "WireGuard Server"

    WireGuard®は、最新の暗号技術を利用する、シンプルで高速な現代的なVPNです。IPSecより高速で、シンプルかつ軽量で、使いやすく、複雑さを回避することを目指しています。

    Velica 7 Mesh Hubおよびその他のGL.iNetルーターはWireGuardプロトコルに対応しており、WireGuardサーバーとして設定できます。詳細は、[WireGuard Server](../../interface_guide/wireguard_server.md)を参照してください。

## ネットワーク {#network}

Web管理パネルの左側で、**NETWORK** を選択します。

=== "Multi-WAN"

    Multi-WANでは、イーサネット、リピーター、USBテザリング、モバイル回線など、複数のインターネット接続を設定できます。フェイルオーバーモードでは、使用中の接続に障害が発生すると、ルーターは利用可能な別の接続に切り替えます。負荷分散モードでは、複数の回線を同時に使用して帯域幅を広げ、全体のスループットを向上させることができます。詳しくは、[Multi-WAN](../../interface_guide/multi-wan.md)を参照してください。

=== "LAN"

    LAN（ローカルエリアネットワーク）は、自宅やオフィスなどの限られた範囲でデバイスを接続するネットワークです。高速なデータ転送とリソースの共有により、デバイス同士が効率的に通信できます。

    このページでは、メインネットワーク、ゲストネットワーク、IoTネットワーク、カスタムVLANネットワークの設定と管理を一元化できます。複数のサブネットを作成・管理して、デバイスやトラフィックを種類ごとに分離できます。詳しくは、[LAN](../../interface_guide/lan_4.11.md)を参照してください。

=== "Ethernet Port"

    このページでは、各インターフェースの接続状態を確認し、イーサネットポートの役割（WANまたはLAN）を管理できます。MACアドレス、ネゴシエート速度、現在のリンク状態など、ポートの詳細も確認できます。また、作成した任意のサブネットに物理インターフェースを割り当てることもできます。詳しくは、[イーサネットポート](../../interface_guide/ethernet_port_v4.10.md)を参照してください。

=== "IPv6"

    IPv6（Internet Protocol version 6）は、IPv4 を置き換えるために設計された最新のインターネットプロトコルです。非常に大きなアドレス空間を提供し、インターネットに接続されるデバイス数の増加に対応するために必要な、ほぼ無制限の一意なIPアドレスを利用できます。詳しくは、[IPv6](../../interface_guide/ipv6.md)を参照してください。

---

=== "IGMP Snooping"

    IGMPスヌーピングは、イーサネットスイッチでマルチキャストトラフィックを管理・制御するためのネットワーク最適化技術です。詳しくは、[IGMP Snooping](../../interface_guide/igmp_snooping.md)を参照してください。

=== "Network Mode"

    ネットワークモードは、ネットワークの構成に応じてルーターが担う役割や機能を決めるものです。一般的なモードには、ルーターモード、エクステンダーモード、アクセスポイントモードがあります。詳しくは、[ネットワークモード](../../interface_guide/network_mode.md)を参照してください。

=== "Drop-in Gateway"

    Drop-in Gatewayは、既存のメインルーターを交換または再設定せずに機能を拡張できる柔軟な機能です。GL.iNetルーターをDrop-in Gatewayとして設定することで、既存のネットワークへAdGuard Home、VPN、暗号化DNSなどの高度な機能を追加できます。

    Drop-in Gatewayの設定方法は、次のリンクを参照してください。

    - [Drop-in Gateway](../../interface_guide/drop-in_gateway.md)
    - [ドロップインゲートウェイの設定方法](../../tutorials/how_to_set_up_drop_in_gateway.md)

=== "Network Acceleration"

    ネットワークアクセラレーションを使用すると、CPU負荷を軽減し、パケット転送を高速化できます。詳しくは、[ネットワークアクセラレーション](../../interface_guide/network_acceleration.md)を参照してください。

## フロー制御 {#flow-control}

Web管理パネルの左側で、**FLOW CONTROL** を選択します。

=== "Network Quality"

    Network Qualityダッシュボードは、インターネット接続の品質をリアルタイムで監視します。応答性、遅延、DNSのパフォーマンスを評価し、接続の切断やパケット損失を検出します。これらの指標により、帯域幅のテストだけでは分からないネットワークの不安定さや接続の問題を特定できます。詳しくは、[Network Quality](../../interface_guide/network_quality.md)を参照してください。

=== "Data Statistics"

    Data Statistics は、ネットワーク使用状況をアプリケーションごとに分類して可視化するインテリジェントなトラフィック分析ダッシュボードを提供します。リアルタイムおよび過去のトラフィックを監視でき、ネットワークの状況把握と制御に役立ちます。詳しくは、[Data Statistics](../../interface_guide/data_statistics.md)を参照してください。

=== "Content Filter"

    Content Filter は、DPI ベースの分類を活用したスマートなオンライン保護機能です。有害または悪意のあるWebサイトを自動的にブロックし、ネットワークをクリーンで安全な状態に保ちます。詳しくは、[Content Filter](../../interface_guide/content_filter.md)を参照してください。

---

=== "QoS"

    QoS（Quality of Service）は、ネットワークの混雑時にビデオ通話やゲームなどの重要な通信を優先して帯域幅の割り当てを最適化し、遅延を減らしてネットワーク全体のパフォーマンスを向上させます。この機能はローカルクライアントのトラフィックとVPNクライアントトンネルのトラフィックに適用されますが、ルーターがVPNサーバーとして動作している場合に受信するトラフィックには適用されません。詳しくは、[QoS](../../interface_guide/qos.md)を参照してください。

=== "SQM"

    SQM（Smart Queue Management）は、ルーターのネットワークトラフィックをインテリジェントに管理して遅延と「バッファブロート（bufferbloat）」を最小限に抑え、ゲームや音声通話をよりスムーズにします。詳しくは、[SQM](../../interface_guide/sqm.md)を参照してください。

=== "Parental Control"

    Parental Controlでは、柔軟なスケジュール設定とコンテンツ制限により、お子様のオンライン活動を管理できます。不適切なアプリやWebサイトをワンクリックでブロックしたり、必要に応じてドメインを手動で入力したりできます。詳細は、[Parental Control](../../interface_guide/parental_control_v4.9.md)を参照してください。

## セキュリティ {#security}

Web管理パネルの左側で、**SECURITY** を選択します。

=== "Security Scan"

    Security Scanは、ルーターのセキュリティ設定を評価し、セキュリティスコア、リスクの警告、改善案を表示します。スキャン結果に基づいて設定を調整し、ルーターのセキュリティを強化できます。詳しくは、[セキュリティスキャン](../../interface_guide/security_scan.md)を参照してください。

=== "ACL"

    ACL（Access Control List）では、接続プロトコル、デバイスのアドレス、ポートに基づいてネットワークトラフィックを管理するルールを作成し、ネットワークアクセスを許可するかブロックするかを制御できます。複数のACLルールが競合する場合は、優先度の高いルールが適用されます。詳しくは、[ACL](../../interface_guide/acl.md)を参照してください。

=== "Port Forwarding"

    ポート転送は、インターネット上のリモートサーバーやデバイスからプライベートネットワーク内のデバイスへアクセスできるようにします。詳しくは、[Port Forwarding](../../interface_guide/port_forwarding.md)を参照してください。

---

=== "UPnP"

    UPnP（Universal Plug and Play）を使用すると、対応するLANデバイスやアプリケーションがGL.iNetルーターにポートマッピングを自動的に要求できます。これらのマッピングは、受信したWANトラフィックを指定されたLAN IPアドレスとポートに転送します。これにより、ポート転送ルールを手動で設定せずに、外部クライアントがローカルサービスに接続できます。詳しくは、[UPnP](../../interface_guide/upnp.md)を参照してください。

=== "Admin Access"

    Admin Access では、不正アクセスからネットワークとルーターを保護するための各種セキュリティ設定を構成できます。このページには次のオプションがあります。

    * Local Access Control: ローカルネットワークに接続されたデバイスからルーターインターフェースへのアクセスを管理・制限します。
    * Remote Access Controlでは、インターネット経由で外部からルーターの管理画面にアクセスする際の設定や制限を行い、外部の脅威に対するセキュリティを強化します。
    * Open Ports on Router: ルーターで開いているポートを制御し、潜在的な脆弱性や不正アクセスを制限します。

    詳細は、[Admin Access](../../interface_guide/admin_access.md)を参照してください。

=== "NAT Mode"

    NAT Modeページでは、Full Cone NATとSIP ALG（アプリケーション層ゲートウェイ）を有効または無効にできます。詳しくは、[NATモード](../../interface_guide/nat_settings.md)を参照してください。

## アプリケーション {#applications}

Web管理パネルの左側で、**APPLICATIONS** を選択します。

=== "Plug-ins"

    プラグインは、既存のコンピュータープログラムに特定の機能を追加するソフトウェアコンポーネントで、機能のカスタマイズや拡張を可能にします。詳しくは、[Plug-ins](../../interface_guide/plugins.md)を参照してください。

=== "Dynamic DNS"

    ダイナミックDNS（DDNS）は、変動するルーターのパブリックIPアドレスにドメイン名を対応付けます。リモートアクセスには、パブリックIPアドレスと有効なリモートアクセスプロトコルが必要です。詳しくは、[ダイナミックDNS](../../interface_guide/ddns.md)を参照してください。

=== "Network Storage"

    ネットワークストレージは、複数のユーザーやデバイスがネットワーク経由でファイルへアクセスし共有できる、集中型のデータストレージソリューションです。詳しくは、[Network Storage](../../interface_guide/network_storage.md)を参照してください。

---

=== "AdGuard Home"

    AdGuard Home は、ホームネットワークに接続されたすべてのデバイスで不要なコンテンツをフィルタリングするDNSサーバーとして動作する、ネットワーク全体の広告・トラッカーブロックソリューションです。詳しくは、[AdGuard Home](../../interface_guide/adguardhome.md)を参照してください。

=== "Tailscale"

    Tailscaleは、どこからでもデバイスやアプリケーションにアクセスできるVPNサービスです。詳しくは、[Tailscale](../../interface_guide/tailscale.md)を参照してください。

=== "ZeroTier"

    ZeroTier は、インターネット上に安全な仮想ネットワークを作成し、デバイス同士を同じローカルネットワーク上にあるかのように接続できるソフトウェア定義ネットワーキングソリューションです。詳しくは、[ZeroTier](../../interface_guide/zerotier.md)を参照してください。

=== "Tor"

    Tor（The Onion Router）を使用すると、接続デバイスからインターネットに向かうTCPトラフィックを、ルーターが自動的にTorネットワーク経由で転送します。デバイスごとにプロキシを設定する必要はありません。Tor経由でアクセスした公開Webサイトには、利用者のパブリックIPアドレスの代わりにTor出口ノードのIPアドレスが表示されます。詳しくは、[Tor](../../interface_guide/tor.md)を参照してください。

## システム {#system}

Web管理パネルの左側で、**SYSTEM** を選択します。

=== "Overview"

    Overviewページでは、ルーターの現在の状態とパフォーマンスを示す以下の情報をひと目で確認できます。

    * CPU Average Load：ルーターCPUの平均負荷を監視し、性能を評価してボトルネックを特定できます。
    * Memory Usage：ルーターのメモリ使用量を確認し、リソース管理に役立てられます。
    * Flash Usage：ルーターのフラッシュストレージ使用量を確認し、ファームウェアや設定データの保存に十分な空き容量があるかを把握できます。
    * Device Info: 稼働時間、ホスト名、モデル、アーキテクチャ、OpenWrt バージョン、カーネルバージョン、デバイス ID、デバイス MAC、デバイス S/N など、ルーターのシステム情報にアクセスできます。
    * External Storage: USB ドライブや TF カードなど、ルーターに接続された外部ストレージデバイスの状態を確認できます。

    これらの機能により、ルーターの動作状況を効果的に管理・監視するために必要な情報と操作を利用できます。詳しくは、[Overview](../../interface_guide/system_overview.md)を参照してください。

=== "Admin Password"

    Admin Passwordページでは、許可されたユーザーのみが設定を変更できるよう、ルーターの管理画面のパスワードを管理できます。詳しくは、[管理者パスワード](../../interface_guide/admin_password.md)を参照してください。

=== "Upgrade"

    Upgradeページでは、ルーターのファームウェアを最新バージョンに更新して、パフォーマンスやセキュリティを向上させ、新機能を利用できます。

    * Firmware Online Upgradeでは、メーカーのサーバーで最新のファームウェアバージョンを自動的に確認します。オンラインで最新版が提供されている場合は、インストールできます。
    * Firmware Local Upgrade: コンピューターからファームウェアファイルを手動でアップロードしてルーターを更新し、アップグレードバージョンとタイミングを制御できます。
    * DPI Online Upgradeでは、DPIエンジンとシグネチャデータベースの更新を確認して適用し、Data Statistics、Content FilterなどのDPIベースの機能でトラフィックを正確に識別できるようにします。

    詳細は、[Upgrade](../../interface_guide/upgrade.md)を参照してください。

---

=== "Scheduled Tasks"

    Scheduled Tasksページでは、あらかじめ設定したスケジュールに基づいて各種ルーター機能を自動化でき、利便性と運用効率を高められます。このページの主な機能は次のとおりです。

    * LCD Display Scheduleでは、ルーターの液晶画面を自動でオンまたはオフにする時間を設定し、特定の時間帯に画面の光が周囲に与える影響を抑えます。
    * Schedule Reboot：指定した間隔でルーターを自動再起動させ、最適な性能と安定性の維持に役立てます。
    * Wi-Fi Status Scheduleでは、5GHz / 2.4GHz / MLO Wi-Fiの動作時間を設定し、ネットワークの利用時間を管理して消費電力を抑えます。

    これらのスケジュール機能により、ルーターの動作を用途や好みに合わせてより細かく制御できます。詳しくは、[Scheduled Tasks](../../interface_guide/scheduled_tasks.md)を参照してください。

=== "Display Management"

    Display Managementページでは、タッチスクリーンの表示や関連する設定を管理できます。

    - Function Managementでは、用途に合わせてタッチスクリーンに表示する機能を選択できます。
    - Wallpaperでは、壁紙とスリープ解除時の表示スタイルをカスタマイズできます。
    - Brightnessでは、タッチスクリーンの明るさを調整できます。周囲の明るさに合わせて、スライダーを動かすか、パーセント値を直接入力してください。
    - Auto Lockでは、操作がない状態が続いたときに画面が自動でロックされるまでの時間を1分から30分の範囲で設定できます。
    - Screen Always Onでは、タッチスクリーンを常時点灯させるか、一定時間操作がないと消灯するかを切り替えられます。
    - Enable Screen Passcodeでは、タッチスクリーンにパスコードを設定してセキュリティを強化できます。

    詳細は、[Display Management](../../interface_guide/display_management.md)を参照してください。

=== "Time Zone"

    タイムゾーンのページでは、ルーターに正しいタイムゾーンを設定できます。これにより、スケジュールされたタスク、ログ、システムイベントに記録される時刻が、現地時間に合わせて正確になります。この設定は、正確な記録管理と、時間に依存する各種設定を正しく動作させるために重要です。

    詳細は、[Time Zone](../../interface_guide/time_zone.md)を参照してください。

---

=== "Reset Firmware"

    ファームウェアのリセットページでは、現在インストールされているファームウェアバージョンの設定を初期状態に戻し、すべてのカスタム設定を消去できます。この操作により、現在のファームウェアバージョンのデフォルト設定に復元されます。継続的な不具合の切り分けや、現在のファームウェアを初期状態から使い始めたい場合に便利です。詳しくは、[Reset Firmware](../../interface_guide/reset_firmware.md)を参照してください。

=== "Log"

    ログのページでは、ルーターの動作やイベントを記録した各種ログを確認でき、トラブルシューティングや性能監視に役立ちます。このページでは、次のログを利用できます。

    * System Log：システムレベルのイベントや動作の詳細ログです。
    * Kernel Log：カーネルの動作やイベントに関するログです。
    * Crash Log：システムクラッシュやエラーの記録で、重大な問題の診断に役立ちます。
    * Cloud Log：ルーターに統合された GoodCloud サービスとのやり取りや動作に関するログです。
    * Nginx Log：ルーターで Nginx Web サーバーを使用している場合のログで、Web トラフィックやサーバー動作の詳細を確認できます。

    さらに、このページには Export Log ボタンがあり、収集したすべてのログを技術サポート向けにエクスポートできます。この機能は、複雑な問題の診断や専門的なサポートを受ける際に非常に有用です。

    詳細は、[Log](../../interface_guide/log.md)を参照してください。

=== "Advanced Settings"

    詳細は、[Advanced Settings](../../interface_guide/advanced_settings.md)を参照してください。
