# OpenVPN DCO {#openvpn-dco}

OpenVPN DCO（Data Channel Offload）は、OpenVPN の高速化機能です。この機能を使うと、データパケットの暗号化と復号をユーザー空間の OpenVPN プロセスからカーネルに移せるため、デバイスの VPN スループットが大幅に向上し、CPU 使用率が低下します。

ここでは、OpenVPN DCO の概要、GL.iNet ルーターでの動作、デバイスが対応しているかを確認する方法を説明します。

## 1. OpenVPN DCO とは {#1-what-is-openvpn-dco}

OpenVPN 接続は、次の 2 つのチャネルで構成されます。

* **制御チャネル**：TLS ハンドシェイク、認証、鍵のネゴシエーション、セッション管理を行います。

* **データチャネル**：トンネルを通過する各パケットの暗号化、復号、転送を行います。

従来は、両方のチャネルをユーザー空間の `openvpn` プロセスで処理します。各パケットをカーネルから OpenVPN プロセスへコピーし、暗号化または復号した後、再びカーネルにコピーして転送します。この 2 回のコピーと単一スレッドによる処理が、高性能なハードウェアでも OpenVPN のスループットが通常は数百 Mbps にとどまる主な理由です。

OpenVPN DCO（Data Channel Offload、`ovpn-dco` とも表記）は、専用のカーネルモジュールを使用して**データチャネル**をカーネルに移します。ユーザー空間の `openvpn` プロセスは**制御チャネル**のみを保持し、制御プレーンのアプリケーションとして動作します。

* パケットの暗号化、復号、転送をカーネル内で直接行うため、ユーザー空間のプロセスとの往復が不要になります。

* 処理を複数の CPU コアに分散できるため、単一プロセスによるスループットの制限がなくなります。

* 証明書、認証、完全前方秘匿性（Perfect Forward Secrecy）は従来どおり動作します。データチャネルには、対応する AEAD 暗号を使用する必要があります。

以下の表は違いをまとめたものです。

| | DCO なしの OpenVPN | DCO ありの OpenVPN |
| -------------------- | ------------------------------------------ | ------------------------------------------- |
| データチャネル | ユーザー空間（`openvpn` プロセス） | カーネル空間（DCO カーネルモジュール） |
| 制御チャネル | ユーザー空間 | ユーザー空間（変更なし） |
| パケットのコピー | カーネルとユーザー空間の間で往復 | 最小限。カーネル内で処理 |
| 複数コアの使用 | 単一スレッドで CPU 1 コアに制限 | 複数の CPU コアに分散して並列処理 |
| データチャネルの暗号 | AEAD および互換性のある非 AEAD 暗号 | AES-GCM や CHACHA20-POLY1305 などの AEAD 暗号のみ |
| 一般的なスループット | 数百 Mbps | ハードウェアによっては最大で数 Gbps |

OpenVPN DCO を使用するには、**OpenVPN 2.6.0 以降**と、それに対応する DCO カーネルモジュールが必要です。圧縮など DCO と併用できないオプションが設定に含まれている場合、OpenVPN は DCO を無効にして、従来のユーザー空間のデータチャネルを使用できます。

## 2. GL.iNet ルーターでの OpenVPN DCO {#2-openvpn-dco-on-glinet-routers}

### 2.1 利点 {#21-benefits}

GL.iNet ルーターでは、OpenVPN DCO はファームウェアに組み込まれており、追加パッケージのインストールは不要です。対応ファームウェアを使用し、対向機器とネゴシエーションしたトンネルが DCO に対応していれば、ルーターはカーネル内でデータチャネルを処理します。

主な利点は次のとおりです。

* **OpenVPN のスループット向上。** 機種によっては OpenVPN の速度が数百 Mbps、最大 1.5 Gbps に達するため、ギガビット回線でも OpenVPN を活用できます。

* **CPU 負荷と遅延の低減。** 暗号化が CPU 全体を占有しなくなるため、ルーターの応答性が保たれ、Wi-Fi、広告ブロック、トラフィック統計などの機能にも影響しません。

* **長時間のセッションの安定性向上。** カーネル空間で処理することで、高負荷時にユーザー空間のプロセスがボトルネックになるのを防ぎます。拠点間接続や常時接続のトンネルに役立ちます。

GL.iNet ルーターが **OpenVPN クライアント**として VPN サービスやリモートサーバーに接続する場合と、**OpenVPN サーバー**としてリモートクライアントからの接続を受け付ける場合の両方で DCO を使用できます。

OpenVPN の速度は対向機器にも依存します。相手側が DCO に対応していない場合はユーザー空間でパケットを処理するため、トンネルの速度が相手側の処理能力によって制限されます。

### 2.2 対応機種 {#22-supported-models}

OpenVPN DCO は、**ファームウェア v4.8 以降**にアップグレードできる GL.iNet ルーターで利用できます。これらの機種には、DCO の最低要件である **OpenVPN 2.6.0 以降**が搭載されています。

??? "対応機種"
    - GL-MT6000 (Fortify)
    - GL-MG1300 (Mango 2)
    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-E5800 (Mudi 7)
    - GL-MT3600BE (Beryl 7)
    - GL-MT5000 (Brume 3)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-MT6000 (Flint 2)
    - GL-AX1800 (Flint)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-SFT1200 (Opal)
    - ※ GL-X2000 (Spitz Plus)
    - ※ GL-MT2500/GL-MT2500A (Brume 2)
    - ※ GL-E750/E750V2 (Mudi)

    **注**：※の機種は、ベータ版ファームウェア v4.8.2 以降で OpenVPN DCO に対応します。

??? "非対応機種"

    - GL-B3000 (Marble)
    - GL-A1300 (Slate Plus)
    - GL-MT1300 (Beryl)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-X750 (Spitz)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-X300B (Collie)
    - GL-AP1300 (Cirrus)

### 2.3 有効にする方法 {#23-how-to-enable-it}

対応する GL.iNet ルーターでは、OpenVPN DCO はファームウェアに組み込まれており、自動的に使用されます。

GL.iNet ルーターが以下のすべての要件を満たしていれば、OpenVPN トンネルを確立するたびにルーター側で DCO が自動的に使用されます。対向機器も DCO を使用するかどうかは、その機器側で個別に確認してください。[3.2 互換性の確認](#32-compatibility-check)を参照してください。

1. 対応機種を使用します。[2.2 対応機種](#22-supported-models)を参照してください。
2. ファームウェアを v4.8 以降にアップグレードします。
3. GL.iNet ルーターに [OpenVPN クライアント](../interface_guide/openvpn_client.md)または [OpenVPN サーバー](../interface_guide/openvpn_server.md)を設定します。
4. **Tun** モードと、対応する TUN クライアントプロファイルを使用します。既定の暗号 **AES-256-GCM** を使うか、CHACHA20-POLY1305 など対応する別の AEAD 暗号を使います。プロファイルに `compress` や `disable-dco` などの DCO と互換性のないオプションがないかを確認してください。

## 3. 他のデバイスでの OpenVPN DCO {#3-openvpn-dco-on-other-devices}

### 3.1 一般的な構成例 {#31-typical-scenario}

一般的には、自宅やオフィスの GL.iNet ルーター、またはパブリック IP アドレスを持つトラベルルーターを **OpenVPN サーバー**として使用し、エクスポートしたクライアント設定ファイルを、OpenVPN DCO 対応の別のデバイスにインポートします。クライアントには次のようなデバイスを使用できます。

* 拠点間トンネルやリモートアクセストンネルのクライアントになる別の GL.iNet ルーター

* DCO カーネルモジュールと OpenVPN 2.6.0 以降を使用する Linux PC、ミニ PC、x86 サーバー

* DCO が有効な OpenVPN 2.6.0 以降がファームウェアに含まれるルーター、NAS、その他の機器

### 3.2 互換性の確認 {#32-compatibility-check}

対向機器が以下のすべての条件を満たしていることを確認してください。

??? "条件 1：対応するカーネルで DCO をサポートする OpenVPN 2.6.0 以降"

    デバイスで次のコマンドを実行します。

    ```
    openvpn --version
    ```

    バージョンが **2.6.0 以降**で、OpenVPN のビルドが DCO に対応し、実行中のカーネルに対応する DCO モジュールが利用できる必要があります。バージョン番号だけでは確認できません。

    OpenVPN 2.6 では、バージョン出力に `[DCO]` と表示されていれば、そのビルドは DCO に対応しています。この表示だけでは、カーネルモジュールを利用できるか、トンネルで DCO が使用されているかは確認できません。

    Linux では、トンネルを起動して OpenVPN の起動ログを確認します。`DCO device tun0 opened` などのメッセージは、OpenVPN が DCO インターフェースを開いたことを示します（インターフェース名が異なる場合があります）。「Kernel support for ovpn-dco missing, disabling data channel offload」と表示された場合、必要なカーネルサポートが利用できず、DCO は無効になっています。

??? "条件 2：暗号が AES-GCM または CHACHA20-POLY1305"

    DCO は AEAD 暗号のみに対応します。サーバーから配信される設定またはクライアントプロファイルの `data-ciphers` / `cipher` を確認します。

    ```
    data-ciphers AES-256-GCM:AES-128-GCM:CHACHA20-POLY1305
    ```

    GL.iNet ルーターでは、**Encryption Algorithm** の既定値は **AES-256-GCM** です。OpenVPN 2.6 では、両端の `data-ciphers` 設定を確認し、トンネルが対応する AEAD 暗号をネゴシエーションすることを確認してください。

    トンネルに AES-256-CBC などの古い暗号が設定されている場合、DCO は使用されません。

??? "条件 3：DCO と互換性のないオプションが設定に含まれていない"

    サーバーで **Device Mode** を **Tun** に設定し、対応する TUN クライアントプロファイルを使用します。次に、両端のローカル設定とサーバーから配信されるオプションに、DCO を無効にする設定が含まれていないかを確認します。

    * `disable-dco`

    * `compress`

    * その他の DCO と併用できないオプション

    このようなオプションがある場合、OpenVPN は DCO を自動的に無効にします。

**確認項目**

| 確認項目 | 条件 |
| ---------------------------- | ----------------------------------------------------------------- |
| `openvpn --version` | 2.6.0 以降 |
| DCO 対応 | OpenVPN のビルドが DCO に対応し、対応するカーネルモジュールが利用できる。起動ログで DCO の使用を確認できる |
| データの暗号 | AES-GCM または CHACHA20-POLY1305 |
| サーバー配信設定 / クライアントプロファイル | `disable-dco`、`compress`、その他の DCO と互換性のないオプションがない |

### 3.3 設定手順 {#33-setup-steps}

どのデバイスをクライアントにする場合も、手順は同じです。

1. GL.iNet ルーターで **VPN** -> **OpenVPN Server** を開きます。初期設定では **Generate Configuration** をクリックし、**Device Mode** が **TUN**、**Encryption Algorithm** が **AES-256-GCM** であることを確認して、**Export Client Configuration** をクリックします。
2. OpenVPN サーバーを起動します。
3. 別のデバイスに `.ovpn` ファイルをインポートします。認証情報がある場合は、あわせて入力します。
4. トンネルを起動します。それぞれのデバイスで[3.2 互換性の確認](#32-compatibility-check)の条件がチェックされ、条件を満たす場合はデータチャネルの処理をカーネルに移します。

以下の点に注意してください。

* **各エンドポイントは自身の設定を確認します。** OpenVPN のクライアントとサーバーは、それぞれ DCO に対応し、互換性のあるトンネル設定を使用する必要があります。
* **各エンドポイントは個別にオフロードします。** デバイスは、自身の設定とネゴシエーション済みのトンネル設定が対応している場合に DCO を使用します。対向機器が DCO に対応していなくても、トンネルは通常どおり確立され、手元のデバイスはオフロードを続けます。ただし、相手側はユーザー空間でパケットを処理するため、全体の速度が制限されます。
* **一般向けの VPN サービスは DCO を使用していないことがあります。** 多くの商用プロバイダーはサーバーで DCO を有効にしていません。ルーター側ではオフロードできますが、トンネルの速度はユーザー空間で処理するプロバイダー側のサーバーに制限されます。両端で確実にオフロードするには、GL.iNet ルーターなどの自分で管理するサーバーを使用します。

---

関連記事

* [OpenVPN クライアント](https://docs.gl-inet.com/router/en/4/interface_guide/openvpn_client/)
* [OpenVPN サーバー](https://docs.gl-inet.com/router/en/4/interface_guide/openvpn_server/)
* [OpenVPN Data Channel Offload（公式 README）](https://github.com/OpenVPN/openvpn/blob/master/README.dco.md){target="_blank"}
* [OpenVPN Data Channel Offload による VPN パフォーマンスの向上](https://openvpn.net/as-docs/openvpn-dco/#openvpn-data-channel-offload--unleashing-superior-vpn-performance){target="_blank"}

---

ご不明な点がある場合は、[コミュニティフォーラム](https://forum.gl-inet.com){target="_blank"}をご覧いただくか、[お問い合わせ](https://www.gl-inet.com/contacts/){target="_blank"}ください。
