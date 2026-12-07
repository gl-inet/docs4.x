# サブネット {#subnet}

**注**: Subnet ページはファームウェア v4.9 の Flint 4 (GL-BE14000) で利用でき、v4.10 で対応機種が追加されました。別のバージョンをお使いの場合は、以下の一覧から対応するガイドを選択してください。

<div class="gl-link-select" data-label="ファームウェアバージョン" data-placeholder="ファームウェア v4.10" markdown="1">

- [ファームウェア v4.9 以前](lan.md)
- [ファームウェア v4.11 以降](lan_4.11.md)

</div>

---

Web 管理パネルの左側で、**NETWORK** -> **Subnet** に移動します。

このページでは、**Main Network**、**Guest Network**、**IoT Network**、カスタムの**VLAN Networks**を一元的に設定・管理できます。複数のサブネットを作成・管理して、異なる種類のデバイスやトラフィックを分離できます。

## メインネットワーク {#main-network}

**Main Network** は、メイン Wi-Fi または Ethernet ケーブルでデバイスが接続されるネットワークです。

Main Network では、すべてのインターフェース状態、VLAN ID、ルーター IP アドレス、DHCP Range を直接確認できます。

![main network 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/subnet/main-network-1.png){class="glboxshadow"}

右下の **Edit** をクリックして Main Network を設定します。

![main network 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/subnet/main-network-2.png){class="glboxshadow"}

設定ページには、基本設定、DHCP サーバー設定、アドレス予約が含まれます。

### 基本設定 {#basic-settings}

IPv4 プライベートアドレス範囲 `192.168.0.0/16`、`172.16.0.0/12`、`10.0.0.0/8` 内でサブネットを設定できます。

![main network basic settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/subnet/main-network-basic.png){class="glboxshadow" width=700}

- **Router IP Address**

    ルーターの管理ページにアクセスするために、ブラウザーのアドレスバーに入力するアドレスです。

    デフォルトは **192.168.8.1** です。ネットワークと競合する場合は変更できます。

- **Netmask**

    デフォルトは **255.255.255.0** です。より多くの IP アドレスを持つ大きなサブネットが必要な場合は、**255.255.0.0** も選択できます。

- **VLAN ID**

    Main Network のデフォルト VLAN ID は **1** で、変更できません。

- **AP Isolation**

    クライアントデバイスを別のネットワークセグメントに分離できます。これらのデバイスは同じネットワーク上のほかのデバイスと通信できなくなります。

### DHCP Server {#dhcp-server}

**DHCP Server** はデフォルトで有効です。DHCP サーバーは、各クライアントデバイスに IP アドレスやその他の通信パラメーターを自動的に割り当てます。

DHCP サーバーを無効にした場合、クライアントデバイスのネットワーク設定を手動で構成する必要があります。静的 IP を手動で設定する方法については、[こちら](../tutorials/manually_configure_static_ip.md)をクリックしてください。

ネットワークの拡張や縮小、IP アドレス競合の発生、サブネットマスク範囲の変更などに応じて、開始 IP アドレスと終了 IP アドレスを変更できます。

![main network dhcp simple settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/subnet/main-network-dhcp-server-1.png){class="glboxshadow" width=700}

必要に応じて **Advanced** をクリックし、詳細設定を行います。

![main network dhcp advanced settings 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/subnet/main-network-dhcp-server-2.png){class="glboxshadow" width=700}

![main network dhcp advanced settings 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/subnet/main-network-dhcp-server-3.png){class="glboxshadow" width=700}

- **Lease Time**: DHCP により割り当てられた IP アドレスがデバイスに対して有効である期間です。

- **Gateway**: ローカルネットワークとインターネットなどの外部ネットワークの間でトラフィックをルーティングするデバイスです。

- **DNS Server 1**：ドメイン名をIPアドレスに変換するプライマリサーバーです。

- **DNS Server 2**：プライマリDNSサーバーが利用できない場合に名前解決に使用されるセカンダリサーバーです。

- **LPR Server** (Line Printer Remote Server): 印刷ジョブを管理し、ネットワークデバイスがリモートプリンターへ印刷要求を送信できるようにするサービスです。複数の LPR プリンターポートを設定できます。

### アドレス予約 {#address-reservation}

LAN 内のクライアントに予約 IP アドレスを指定すると、そのクライアントはルーターの DHCP サーバーにアクセスするたびに同じ IP アドレスを受け取ります。恒久的な IP 設定が必要なコンピューターやサーバーに、予約 IP アドレスを割り当てることができます。

**注記:** 設定済みのクライアントは、有効化するためにルーターへ再接続する必要があります。

IP を予約するには **Add** をクリックします。

![main network address Reservation 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/subnet/address-reservation-1.png){class="glboxshadow" width=700}

ポップアップウィンドウが表示されます。

![main network address Reservation 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/subnet/address-reservation-2.png){class="glboxshadow" width=600}

ドロップダウンリストから **MAC** を選択します。対応する利用可能な **IP** が自動入力されます。識別しやすくするために、必要に応じて **hostname** とカスタム **name** を入力できます。その後、**Submit** をクリックします。

![main network address Reservation 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/subnet/address-reservation-3.png){class="glboxshadow" width=600}

新しい IP アドレス予約を追加すると、以下のページが表示されます。これは設定が正常に完了したことを示します。

![main network address Reservation 4](https://static.gl-inet.com/docs/router/en/4/interface_guide/subnet/address-reservation-4.png){class="glboxshadow" width=700}

## ゲストネットワーク {#guest-network}

**Guest Network** は、訪問者向けの専用 Wi-Fi ネットワークを提供します。プライマリネットワークから分離されるため、セキュリティを高めながら便利なインターネットアクセスを提供できます。

**注記**: 一部のモデル（例: GL-MT5000、GL-MT2500/GL-MT2500A）は Wi-Fi 機能を搭載していないため、Web 管理パネルに Guest Network 設定は表示されません。

Guest Network では、インターフェース状態、VLAN ID、Gateway、DHCP Range を直接確認できます。

![guest network 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/subnet/guest-network-1.png){class="glboxshadow"}

右下の **Edit** をクリックすると、Guest Network の設定パネルがページ右側に開きます。

![guest network 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/subnet/guest-network-2.png){class="glboxshadow"}

設定ページには、基本設定と DHCP サーバー設定が含まれます。

### 基本設定 {#basic-settings_1}

IPv4 プライベートアドレス範囲 `192.168.0.0/16`、`172.16.0.0/12`、`10.0.0.0/8` 内でサブネットを設定できます。

![guest network basic setting](https://static.gl-inet.com/docs/router/en/4/interface_guide/subnet/guest-network-basic.png){class="glboxshadow" width=650}

- **Gateway**

    Guest Network の**デフォルトゲートウェイ**は **192.168.9.1** です。ローカルネットワークと競合する場合は別のアドレスに変更してください。

- **Netmask**

    デフォルトは **255.255.255.0** です。より多くの IP アドレスを持つ大きなサブネットが必要な場合は、**255.255.0.0** も選択できます。

- **VLAN ID**

    Guest Network のデフォルト VLAN ID は **9** で、必要に応じて変更できます。

- **AP Isolation**

    この機能はファームウェア v4.5 以降で利用できます。

    クライアントデバイスを別のネットワークセグメントに分離できます。これらのデバイスは同じネットワーク上のほかのデバイスと通信できなくなります。

- **WAN Access Control**

    WAN Access Control は、ローカルサブネットから WAN 側ネットワークへのアクセスを管理します。これにはインターネットやほかの WAN サブネットが含まれます。

    WAN アクセス制御には次の 3 つのモードがあります。

    - **Unrestricted**: このサブネットからインターネットおよびほかの WAN 側サブネットへ制限なくアクセスできます。

    - **Block WAN Subnet**: ほかの WAN 側サブネットへのアクセスをブロックします。インターネットアクセスは引き続き利用できます。

    - **Block Internet Access**: インターネットおよび WAN 側サブネットを含む、すべての外向きアクセスをブロックします。

### DHCP Server {#dhcp-server_1}

**DHCP Server** はデフォルトで有効です。DHCP サーバーは、各クライアントデバイスに IP アドレスやその他の通信パラメーターを自動的に割り当てます。

DHCP サーバーを無効にした場合、クライアントデバイスのネットワーク設定を手動で構成する必要があります。静的 IP を手動で設定する方法については、[こちら](../tutorials/manually_configure_static_ip.md)をクリックしてください。

ネットワークの拡張や縮小、IP アドレス競合の発生、サブネットマスク範囲の変更などに応じて、開始 IP アドレスと終了 IP アドレスを変更できます。

![guest network dhcp simple settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/subnet/guest-network-dhcp-server-1.png){class="glboxshadow" width=700}

必要に応じて **Advanced** をクリックし、詳細設定を行います。

![guest network dhcp advanced settings 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/subnet/guest-network-dhcp-server-2.png){class="glboxshadow" width=700}

![guest network dhcp advanced settings 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/subnet/guest-network-dhcp-server-3.png){class="glboxshadow" width=700}

- **Lease Time**: DHCP により割り当てられた IP アドレスがデバイスに対して有効である期間です。

- **Gateway**: ローカルネットワークとインターネットなどの外部ネットワークの間でトラフィックをルーティングするデバイスです。

- **DNS Server 1**：ドメイン名をIPアドレスに変換するプライマリサーバーです。

- **DNS Server 2**：プライマリDNSサーバーが利用できない場合に名前解決に使用されるセカンダリサーバーです。

- **LPR Server** (Line Printer Remote Server): 印刷ジョブを管理し、ネットワークデバイスがリモートプリンターへ印刷要求を送信できるようにするサービスです。複数の LPR プリンターポートを設定できます。

## IoT Network {#iot-network}

IoT Network は、IoT デバイス専用の Wi-Fi ネットワークを作成します。プライマリネットワークから分離されるため、互換性とセキュリティが向上します。

**注記**: 一部のモデル（例: GL-MT5000、GL-MT2500/GL-MT2500A）は Wi-Fi 機能を搭載していないため、Web 管理パネルに IoT Network 設定は表示されません。

IoT Network では、インターフェース状態、VLAN ID、Gateway、DHCP Range を直接確認できます。

![iot network 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/subnet/iot-network-1.png){class="glboxshadow"}

右下の **Edit** をクリックすると、IoT Network の設定パネルがページ右側に開きます。このパネルでは、基本設定と DHCP サーバー設定を構成できます。

![iot network 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/subnet/iot-network-2.png){class="glboxshadow"}

### 基本設定 {#basic-settings_2}

IPv4 プライベートアドレス範囲 `192.168.0.0/16`、`172.16.0.0/12`、`10.0.0.0/8` 内でサブネットを設定できます。

![iot network basic setting](https://static.gl-inet.com/docs/router/en/4/interface_guide/subnet/iot-network-basic.png){class="glboxshadow" width=650}

- **Gateway**

    IoT Network の**デフォルトゲートウェイ**は **192.168.10.1** です。ローカルネットワークと競合する場合は別のアドレスに変更してください。

- **Netmask**

    デフォルトは **255.255.255.0** です。より多くの IP アドレスを持つ大きなサブネットが必要な場合は、**255.255.0.0** も選択できます。

- **VLAN ID**

    IoT Network のデフォルト VLAN ID は **10** で、必要に応じて変更できます。

- **AP Isolation**

    この機能はファームウェア v4.5 以降で利用できます。

    クライアントデバイスを別のネットワークセグメントに分離できます。これらのデバイスは同じネットワーク上のほかのデバイスと通信できなくなります。

- **WAN Access Control**

    WAN Access Control は、ローカルサブネットから WAN 側ネットワークへのアクセスを管理します。これにはインターネットやほかの WAN サブネットが含まれます。

    WAN アクセス制御には次の 3 つのモードがあります。

    - **Unrestricted**: このサブネットからインターネットおよびほかの WAN 側サブネットへ制限なくアクセスできます。

    - **Block WAN Subnet**: ほかの WAN 側サブネットへのアクセスをブロックします。インターネットアクセスは引き続き利用できます。

    - **Block Internet Access**: インターネットおよび WAN 側サブネットを含む、すべての外向きアクセスをブロックします。

### DHCP Server {#dhcp-server_2}

**DHCP Server** はデフォルトで有効です。DHCP サーバーは、各クライアントデバイスに IP アドレスやその他の通信パラメーターを自動的に割り当てます。

DHCP サーバーを無効にした場合、クライアントデバイスのネットワーク設定を手動で構成する必要があります。静的 IP を手動で設定する方法については、[こちら](../tutorials/manually_configure_static_ip.md)をクリックしてください。

ネットワークの拡張や縮小、IP アドレス競合の発生、サブネットマスク範囲の変更などに応じて、開始 IP アドレスと終了 IP アドレスを変更できます。

![iot network dhcp simple settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/subnet/iot-network-dhcp-server-1.png){class="glboxshadow" width=700}

必要に応じて **Advanced** をクリックし、詳細設定を行います。

![iot network dhcp advanced settings 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/subnet/iot-network-dhcp-server-2.png){class="glboxshadow" width=700}

![iot network dhcp advanced settings 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/subnet/iot-network-dhcp-server-3.png){class="glboxshadow" width=700}

- **Lease Time**: DHCP により割り当てられた IP アドレスがデバイスに対して有効である期間です。

- **Gateway**: ローカルネットワークとインターネットなどの外部ネットワークの間でトラフィックをルーティングするデバイスです。

- **DNS Server 1**：ドメイン名をIPアドレスに変換するプライマリサーバーです。

- **DNS Server 2**：プライマリDNSサーバーが利用できない場合に名前解決に使用されるセカンダリサーバーです。

- **LPR Server** (Line Printer Remote Server): 印刷ジョブを管理し、ネットワークデバイスがリモートプリンターへ印刷要求を送信できるようにするサービスです。複数の LPR プリンターポートを設定できます。

## VLAN Networks {#vlan-networks}

メインページの上部で、必要に応じて追加の **VLAN networks** を作成し、異なる種類のデバイスや訪問者トラフィックを分離できます。

![vlan networks 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/subnet/vlan-networks-1.png){class="glboxshadow"}

ページ右側の **+ Add** ボタンをクリックして、新しいネットワークを設定します。

![vlan networks 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/subnet/vlan-networks-2.png){class="glboxshadow"}

### 基本設定 {#basic-settings_3}

このページでは、**VLAN Networks** の基本情報を設定できます。

![vlan networks basic setting](https://static.gl-inet.com/docs/router/en/4/interface_guide/subnet/vlan-networks-basic-settings.png){class="glboxshadow" width=700}

- **Name**

    新しく作成するサブネットを識別しやすくするため、名前をカスタマイズします。

- **Gateway**

    新しいサブネットのゲートウェイを手動で設定します。このゲートウェイが既存の LAN セグメントと競合する場合は変更してください。

- **Netmask**

    デフォルトは **255.255.255.0** です。より多くの IP アドレスを持つ大きなサブネットが必要な場合は、**255.255.0.0** も選択できます。

- **VLAN ID**

    サブネットを作成する際は、**9** から **4000** の間で VLAN ID を割り当てる必要があります。ネットワーク競合を防ぐため、すでに使用されている VLAN ID は避けてください。

- **AP Isolation**

    この機能はファームウェア v4.5 以降で利用できます。

    クライアントデバイスを別のネットワークセグメントに分離できます。これらのデバイスは同じネットワーク上のほかのデバイスと通信できなくなります。

- **WAN Access Control**

    WAN Access Control は、ローカルサブネットから WAN 側ネットワークへのアクセスを管理します。これにはインターネットやほかの WAN サブネットが含まれます。

    WAN アクセス制御には次の 3 つのモードがあります。

    - **Unrestricted**: このサブネットからインターネットおよびほかの WAN 側サブネットへ制限なくアクセスできます。

    - **Block WAN Subnet**: ほかの WAN 側サブネットへのアクセスをブロックします。インターネットアクセスは引き続き利用できます。

    - **Block Internet Access**: インターネットおよび WAN 側サブネットを含む、すべての外向きアクセスをブロックします。

### DHCP Server {#dhcp-server_3}

**DHCP Server** はデフォルトで有効です。DHCP サーバーは、各クライアントデバイスに IP アドレスやその他の通信パラメーターを自動的に割り当てます。

DHCP サーバーを無効にした場合、クライアントデバイスのネットワーク設定を手動で構成する必要があります。静的 IP を手動で設定する方法については、[こちら](../tutorials/manually_configure_static_ip.md)をクリックしてください。

ネットワークの拡張や縮小、IP アドレス競合の発生、サブネットマスク範囲の変更などに応じて、開始 IP アドレスと終了 IP アドレスを変更できます。

![vlan networks dhcp simple settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/subnet/vlan-networks-dhcp-server-1.png){class="glboxshadow" width=700}

必要に応じて **Advanced** をクリックし、詳細設定を行います。

![vlan networks dhcp advanced settings 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/subnet/vlan-networks-dhcp-server-2.png){class="glboxshadow" width=700}

![vlan networks dhcp advanced settings 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/subnet/vlan-networks-dhcp-server-3.png){class="glboxshadow" width=700}

- **Lease Time**: DHCP により割り当てられた IP アドレスがデバイスに対して有効である期間です。

- **Gateway**: ローカルネットワークとインターネットなどの外部ネットワークの間でトラフィックをルーティングするデバイスです。

- **DNS Server 1**：ドメイン名をIPアドレスに変換するプライマリサーバーです。

- **DNS Server 2**：プライマリDNSサーバーが利用できない場合に名前解決に使用されるセカンダリサーバーです。

- **LPR Server** (Line Printer Remote Server): 印刷ジョブを管理し、ネットワークデバイスがリモートプリンターへ印刷要求を送信できるようにするサービスです。複数の LPR プリンターポートを設定できます。

設定が完了すると、新しい VLAN ネットワークが現在のページに表示され、サブネット情報を確認できます。

---

ご不明な点がある場合は、[コミュニティフォーラム](https://forum.gl-inet.com){target="_blank"} または [お問い合わせ](https://www.gl-inet.com/contacts/){target="_blank"} をご利用ください。

