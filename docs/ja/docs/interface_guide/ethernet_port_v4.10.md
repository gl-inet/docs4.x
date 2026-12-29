# イーサネットポート {#ethernet-port}

**注**：このページは、ファームウェア v4.10 以降に適用されます。デバイスで別のファームウェアバージョンを使用している場合は、次の選択メニューから対応するガイドへ切り替えてください。

<div class="gl-link-select" data-label="ファームウェアバージョン" data-placeholder="ファームウェア v4.10 以降" markdown="1">

- [ファームウェアv4.9以前](ethernet_port.md)

</div>

---

Web管理パネルの左側で、**NETWORK** -> **Ethernet Port** の順に移動します。

このページには、ルーターのすべてのインターフェースが表示されます。各インターフェースの接続状態を確認し、Ethernetポートの役割（WANまたはLAN）を管理できるほか、MACアドレスやネゴシエート速度など、ポートの詳細を確認できます。また、作成済みの任意のサブネットに物理インターフェースを割り当てることもできます。

以下の例では、Slate 7（GL-BE3600）を使用します。利用できるポートはモデルによって異なります。

![ethernet port](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/ethernet_port.png){class="glboxshadow"}

- **Link Up**：ポートアイコンが青色で強調表示されている場合、物理リンクは有効です。

- **Link Down**：ポートアイコンがグレーの場合、物理リンクは無効です。

- **Speed**：Ethernetポートのネゴシエートされた伝送速度です。

- **MAC**：ポートのMACアドレスです。

- **VLAN Mode**：LANポートの動作モードをStandard ModeまたはMultiple VLANs Modeに設定できます。

- **Native Network**：LANポートに割り当てられる、タグなしのデフォルトサブネットです。

- **Allowed VLANs**：Multiple VLANs Modeで、このポートの通過を許可するタグ付きVLANを指定します。

- **Settings**：クリックすると、各ポートの設定ページが開きます。

## WAN {#wan}

このセクションには、ポートモード（WANまたはLAN）、MACアドレス、ネゴシエート速度が表示されます。

![wan](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/wan_1.png){class="glboxshadow" width=600}

- **Port Mode**：物理WANポートの現在の動作モードです。必要に応じてLANに設定できます。

- **MAC Mode**：デフォルトはFactory Modeです。Clone ModeまたはRandom Modeに切り替えることができます。

- **MAC Address**：WANインターフェースのMACアドレスです。

- **Negotiated Network Port Rate**：WANインターフェースのネゴシエート速度です。有効なリンクが検出された場合にのみ表示されます。

## LAN {#lan}

このセクションでは、LANポートのネゴシエート速度を確認し、VLANモードとネットワークの割り当てを設定できます。

![lan](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan.png){class="glboxshadow" width=600}

- **Port Mode**：物理LANポートの動作上の役割を指定します。デフォルトは**LAN**です。

    対応モデルでは、所定のLANポートを2つ目のWANポートとして設定できます。詳細は[Dual-Ethernet WAN](#dual-ethernet-wan)を参照してください。

- **Negotiated Network Port Rate**：LANインターフェースのネゴシエート速度です。有効なリンクが検出された場合にのみ表示されます。

- **Mode**：必要に応じて、2つのVLANモード（**Standard Mode**と**Multiple VLANs Mode**）から選択できます。詳細は以下を参照してください。

    ??? "Standard Mode"

        Standard Modeでは、1つのポートで単一のVLANのタグなしトラフィックを伝送できます。通常は、コンピューター、プリンター、IPカメラなどの端末を接続する場合に使用します。

        ![lan 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan1.png){class="glboxshadow" width=600}

        - **Native Network**：このポートで受信したタグなしトラフィックを割り当てるネットワークを指定します。選択したVLANに属するトラフィックは、このポートからVLANタグなしで送信されます。ドロップダウンリストから、デフォルトのネットワーク（`main (1)`、`guest (9)`、`iot (10)`）または作成済みのサブネットを選択できます。

            たとえば、このLANポートのNative Networkとして`guest (9)`を選択し、コンピューターを接続すると、コンピューターから受信したタグなしトラフィックは`VLAN 9`に割り当てられます。コンピューターはゲストネットワークに参加し、そのネットワークのアクセス制御ルールに従います。

    ??? "Multiple VLANs Mode"

        Multiple VLANs Modeでは、1つのポートで複数のVLANのタグ付きトラフィックを伝送でき、必要に応じてネイティブネットワークのタグなしトラフィックも伝送できます。通常は、VLAN対応のスイッチやアクセスポイントを接続する場合に使用します。

        ![lan 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/lan2.png){class="glboxshadow" width=600}

        - **Native Network**：このポートのタグなしトラフィックに使用するデフォルトのネットワークを指定します。ドロップダウンリストからネットワークを選択するか、**Drop Untagged Packets**を選択して、VLANタグのない受信トラフィックをすべて破棄できます。

        - **Allowed Tagged Networks**：タグ付きモードでこのポートの通過を許可するVLANを指定します。リストからVLANネットワークを選択でき、一致するトラフィックのみが転送されます。

            たとえば、Native Networkを`main (1)`に設定し、Allowed Tagged Networksで`guest (9)`と`iot (10)`を選択します。このポートは、1本のEthernetケーブルで、メインネットワークのタグなしトラフィックと、ゲストネットワークおよびIoTネットワークのタグ付きトラフィックを伝送します。

## Dual-Ethernet WAN {#dual-ethernet-wan}

Dual-Ethernet WAN機能では、デフォルトのLAN Ethernetポートを2つ目のWANポートへ切り替えて、2本のEthernet回線でインターネットに接続できます。信頼性の高いバックアップ接続を提供し、対応する構成では、帯域幅を多く使用する処理向けに帯域幅の集約もサポートします。また、仕事用と個人用など、独立した2つのネットワークへ同時に接続できるため、追加のハードウェアを使用せずに柔軟性を高められます。

??? "対応モデル"

    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-MG1300 (Mango 2)
    - ※ GL-E5800 (Mudi 7)
    - GL-MT3600BE (Beryl 7)
    - GL-MT5000 (Brume 3)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-X2000 (Spitz Plus)
    - GL-MT6000 (Flint 2)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)

    **注**：GL-E5800（Mudi 7）は、1つのEthernetポート（デフォルトはLAN、WANへ切り替え可能）と**OTG対応USB-Cポート**を搭載しています。Dual-Ethernet WAN用の2つ目のEthernetポートを追加するには、別売りのUSB‑C - EthernetアダプターをUSB‑Cポートに接続してください。

??? "非対応モデル"
    - GL-B3000 (Marble)
    - GL-AX1800 (Flint)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-SFT1200 (Opal)
    - GL-A1300 (Slate Plus)
    - GL-MT1300 (Beryl)
    - GL-E750/E750V2 (Mudi)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-X750 (Spitz)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-X300B (Collie)

以下では、Slate 7（GL-BE3600）を例に、LANポートをWANポートへ切り替える手順を説明します。

1. **Ethernet Port**ページで、設定するLANポートの**Settings**をクリックします。
   
    ![dual ethernet wan ](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan.png){class="glboxshadow"}

    次に、ポートの役割を**WAN**へ切り替え、**Apply**をクリックします。

    ![dual ethernet wan 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan_1.png){class="glboxshadow" width=600}

2. Ethernet Portページに戻り、ポートの役割がWANへ切り替わったことを確認します。
   
    ![dual ethernet wan 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/dual_ethernet_wan_2.png){class="glboxshadow"}

3. 選択したポートがWANポートとして動作します。続いて、[こちら](multi-wan.md)からMulti-WANを設定できます。

## VLAN {#vlan}

### VLANとは {#what-is-vlan}

VLAN（Virtual Local Area Network）は、物理ネットワークを複数の論理ネットワークに分割する技術です。異なるデバイスグループのトラフィックを分離し、各グループのネットワークアクセス権限を個別に管理できます。

同じスイッチに接続されたデバイスを、異なるVLANに割り当てることができます。同じVLAN内のデバイスは通常、直接通信できますが、異なるVLANはレイヤー2で分離されます。VLAN間の通信にはレイヤー3のルーティングが必要であり、適用されるファイアウォールまたはアクセス制御ルールで許可されている必要があります。

![vlan overview](https://static.gl-inet.com/docs/router/en/4/interface_guide/ethernet_port_v4.10/vlan.png){class="glboxshadow"}

### VLANの使用例 {#vlan-use-cases}

次のような場合にVLANの使用を推奨します。

- **オフィスネットワークとゲストネットワークの分離**：オフィスのデバイスとゲストのデバイスを異なるVLANに割り当てます。ゲストにはインターネットへのアクセスを許可しながら、アクセス制御ルールを使用して、オフィスのコンピューターやNASデバイスなどの内部リソースへのアクセスを制限します。

- **IoTデバイスの個別管理**：カメラ、スマートホームデバイス、その他のIoTデバイスを、専用のアクセス権限を設定した別のネットワークに配置します。

- **1本のEthernetケーブルで複数のネットワークを伝送**：VLAN対応のスイッチまたはAPを接続し、オフィス、ゲスト、その他のネットワークを1本のケーブルで伝送することで、配線を減らします。

### VLAN IDとVLANタグの違い {#vlan-id-vs-vlan-tag}

ネットワークデバイスは、**VLAN ID**でVLANを識別し、**VLANタグ**でEthernetフレーム内にVLAN情報を格納して伝送します。

- **VLAN ID**は、VLANを識別する**1**から**4094**までの数値です。たとえば、`VLAN 8`や`VLAN 20`などです。

- **VLANタグ**は、Ethernetフレームに挿入される、VLAN IDを含むフィールドです。これにより、ネットワークデバイスはトラフィックが属するVLANを判断できます。

トラフィックは、VLANタグの有無によって**タグなし**または**タグ付き**に分けられます。

- **タグなしトラフィック**：VLANタグのないトラフィックです。コンピューターやプリンターなどの端末は通常、タグなしトラフィックを送信します。受信ポートは、その設定に基づいてトラフィックをVLANに割り当てます。たとえば、ポートのNative NetworkをVLAN ID 20のネットワークに設定すると、受信したタグなしトラフィックは`VLAN 20`に割り当てられます。

- **タグ付きトラフィック**：VLANタグを含むトラフィックです。1本のEthernetケーブルで複数のVLANを伝送するために、ルーター、スイッチ、AP間の接続でよく使用されます。各タグのVLAN IDでトラフィックを識別します。接続されるデバイスは、対応するVLANを処理するように設定する必要があります。

---

ご不明な点がある場合は、[コミュニティフォーラム](https://forum.gl-inet.com){target="_blank"} または [お問い合わせ](https://www.gl-inet.com/contacts/){target="_blank"} をご利用ください。
