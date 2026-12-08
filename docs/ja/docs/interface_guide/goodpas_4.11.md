# GoodPAS {#goodpas}

**注意**: このページはファームウェア **v4.11.1** 以降が対象です。お使いのファームウェアのバージョンが異なる場合は、以下のセレクターで対応するガイドに切り替えてください。

<div class="gl-link-select" data-label="ファームウェアバージョン" data-placeholder="ファームウェア v4.11.1 以降" markdown="1">

- [ファームウェア v4.11.0 以前](goodpas.md)

</div>

---

Web 管理パネルの左側で、**CLOUD SERVICES** -> **GoodPAS** に移動します。

GoodPAS は、ハードウェアとソフトウェアを組み合わせた GL.iNet のプライベートリモートアクセスソリューションです。GL.iNet ルーターでは、トラフィック難読化機能を備えた AmneziaWG プロトコルを使用し、外出先からでも安定した安全な接続でリモートアクセスできます。

GoodPAS は、メインノードと 1 台以上のクライアントノードの間に安全な接続を確立します。メインノードは自身のローカルネットワークへのアクセスを提供し、クライアントノードのインターネット出口ノードとして機能します。クライアントノードのインターネットトラフィックは、メインノードのネットワークを経由し、そのパブリック IP アドレスを使用します。

ホームルーターと GoodPAS ドングルはメインノードとしてのみ動作します。トラベルルーターと GoodPAS アプリを実行するデバイスは、クライアントノードとしてのみ動作します。

メインノードで生成した一時的なアクセスコードを使って、クライアントノードをメインノードとペアリングできます。アカウントの登録やログインは不要で、旅行中やリモートワーク中でも自宅のネットワークにアクセスできます。

**注意**:

1. GoodPAS アプリを実行するデバイス（クライアントノード）をルーター（メインノード）に接続するには、ルーターでファームウェア v4.11.1 以降が動作している必要があります。

2. ルーティングの競合を避けるため、GoodPAS と以下の機能の同時使用は推奨されません。対象は OpenVPN Client、WireGuard Client、GoodCloud Site to Site、ZeroTier、Tailscale、Tor です。

3. GoodPAS が有効な間は、Network Mode を使用できません。

4. GoodPAS を有効にすると、ルーティングの優先度が最も高くなり、VPNクライアントとのカスケード接続はできません。

    たとえば、ルーター A とルーター B が GoodPAS ネットワークを構成し、ルーター B が出口ノードの場合、GoodPAS 経由で転送されるトラフィックはルーター B の WAN パブリック IP アドレスを使ってインターネットに出ます。ルーター B で VPNクライアントが有効でも、このトラフィックはルーター B の VPNクライアントトンネルを通りません。

## クイックセットアップ {#quick-setup}

ここでは **Flint 2 (GL-MT6000)** と **Beryl AX (GL-MT3000)** を使って GoodPAS ネットワークを設定します。

Flint 2 はホームルーター（メインノード）として動作します。Beryl AX はトラベルルーター（クライアントノード）として動作し、インターネットに接続するためにネットワークトラフィックを Flint 2 へ転送します。

![ネットワーク構成](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/topology.png){class="glboxshadow"}

1. Flint 2 をインターネットに接続します。

    Flint 2 の Web 管理パネルにログインし、**INTERNET** ページを開きます。対応する接続方法（**Ethernet**、**Repeater**、**Tethering**、**Cellular**）のいずれかでインターネットに接続します。

    以下の例では、Flint 2 が Ethernet ケーブルでインターネットサービスプロバイダー（Hong Kong Broadband Network Ltd）のモデムに接続されています。

    ![ホームルーターのインターネット接続](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/home_internet.png){class="glboxshadow"}

2. アクセスコードを生成します。

    Flint 2 の Web 管理パネルで **CLOUD SERVICES** -> **GoodPAS** に移動し、**Get Started** をクリックします。

    ![メインノード](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/main-node.png){class="glboxshadow"}

    **Client Invitations** で **Generate Access Code** をクリックします。

    ![アクセスコードの生成ボタン](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/generate-access-node-1.png){class="glboxshadow"}

    アクセスコードが生成されます。このコードを使って、GL.iNet のトラベルルーターや GoodPAS アプリを実行するデバイスをこのメインノードに接続できます。

    モバイルデバイスで GoodPAS アプリを使用している場合は、QR コードを読み取って接続することもできます。

    **注意**: アクセスコードの有効期間は **30** 分です。有効期限が切れた場合は、新しいコードを生成してください。未使用で有効なアクセスコードは同時に 5 件まで保持できます。上限に達した場合は、未使用のコードを削除してから新しいコードを生成してください。

    ![生成されたアクセスコード](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/generate-access-node-2.png){class="glboxshadow"}

3. Beryl AX をインターネットに接続します。

    Beryl AX の Web 管理パネルにログインし、**INTERNET** ページを開きます。対応する接続方法（**Ethernet**、**Repeater**、**Tethering**、**Cellular**）のいずれかでインターネットに接続します。

    以下の例では、Beryl AX が深圳にある iPhone 17 のパーソナルホットスポットに接続されています。iPhone 17 は中国聯通（China Unicom）の広東省のネットワークを使用しています。

    ![トラベルルーターのインターネット接続](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/travel-network.png){class="glboxshadow"}

4. アクセスコードを入力します。

    Beryl AX の Web 管理パネルで **CLOUD SERVICES** -> **GoodPAS** に移動し、**Get Started** をクリックします。

    ![クライアントノード](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/client-node.png){class="glboxshadow"}

    手順 2 で取得したアクセスコードを入力します。

    ![アクセスコードの入力](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/enter-access-node.png){class="glboxshadow"}

    検証が完了するまで待ちます。

    ![検証中の画面](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/verifying.png){class="glboxshadow"}

    検証が完了すると Beryl AX が Flint 2 に接続され、自宅のネットワークを経由して安全にインターネットを利用できます。

5. GoodPAS の接続を管理します。

    トラベルルーターでは、接続状態の確認、リンク速度テスト、Wi-Fi 設定の同期ができます。

    ![トラベルルーターの接続状態](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/connect-success-1.png){class="glboxshadow"}

    ホームルーターでは、接続中のデバイスや接続時間を確認したり、デバイスを切断したり、期限切れのアクセスコードを管理したりできます。

    ![ホームルーターの接続状態](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/connect-success-2.png){class="glboxshadow"}

## 接続テスト {#test-connectivity}

1. ノートパソコンまたはスマートフォンを Beryl AX の Wi-Fi に接続します。

2. ブラウザーで [ipcheck.ing](https://ipcheck.ing/){target="_blank"} などの IP アドレス確認サイトを開きます。

    Flint 2 が使用しているパブリック IP アドレスが表示されます。これにより、Beryl AX が Flint 2 を経由してインターネットに接続していることを確認できます。

    ![Flint 2 のパブリック IP アドレス](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/ipcheck_hk.png){class="glboxshadow"}

3. Beryl AX で GoodPAS の接続を切断し、Web ページを再読み込みして IP アドレスを再確認します。

    Beryl AX が使用しているパブリック IP アドレスが表示されます。これにより、Beryl AX が自身のローカルネットワークを経由してインターネットに接続していることを確認できます。

    ![Beryl AX のパブリック IP アドレス](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/ipcheck_sz.png){class="glboxshadow"}

## リンク速度テスト {#link-speed-test}

**Link Speed Test** では、メインノードとクライアントノード間の GoodPAS リンクの接続速度を測定できます。

**注意**: 測定対象は GoodPAS リンクのスループットのみです。インターネット回線の実際の速度は測定対象外です。

![リンク速度テスト画面](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/link-speed-test-1.png){class="glboxshadow"}

**Run Speedtest** をクリックし、以下のように結果が表示されるまで待ちます。

![リンク速度テストの結果](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/link-speed-test-2.png){class="glboxshadow"}

- **Latency** は、接続の遅延をミリ秒（ms）で表示します。

- **Link Speed** は、接続速度をメガビット毎秒（Mbps）で表示します。

- **Last Time** は、直近のテストの実施日時を表示します。

## Wi-Fi 設定の同期 {#sync-wireless-settings}

**Sync Wireless Settings** を使用すると、トラベルルーター（クライアントノード）でホームルーター（メインノード）の Wi-Fi ネットワーク名（SSID）とパスワードを取得できます。これらの認証情報を保存済みのデバイスは、新しい Wi-Fi ネットワーク名やパスワードを入力せずに接続できます。

**注意**: この機能は、クライアントノードとして設定したルーターでのみ使用できます。

このセクションの **Get Now** をクリックすると、ホームルーターで利用可能な Wi-Fi ネットワークを取得できます。

![ホームルーターの Wi-Fi ネットワークを取得する画面](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-1.png){class="glboxshadow"}

同期するネットワークを 1 つ以上選択します。たとえば、ホームルーターの 5 GHz ネットワークだけを選択すると、その Wi-Fi ネットワーク名とパスワードがトラベルルーターの 5 GHz ネットワークに適用されます。選択後、**Sync** をクリックします。

![同期する Wi-Fi ネットワークの選択](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-2.png){class="glboxshadow" width=600}

以下のように、同期した Wi-Fi ネットワークがこのセクションに表示されます。

![同期済みの Wi-Fi ネットワーク](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-3.png){class="glboxshadow"}

トラベルルーターの **WIRELESS** ページでも更新後の Wi-Fi 設定を確認できます。選択しなかったネットワークには既存の設定が適用されます。

![更新後の Wi-Fi 設定](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/sync-wireless-settings-4.png){class="glboxshadow"}

!!! note

    1. 同期によって変更されるのは、トラベルルーターで選択した Wi-Fi ネットワークの設定のみです。対象ネットワークに接続中のデバイスは切断される場合があります。その場合は、同期後の認証情報を使って再接続してください。

    2. トラベルルーターで GoodPAS を切断またはリセットした後、以前の Wi-Fi 設定に戻す場合は、**WIRELESS** ページで手動で変更してください。

## アクセスモード {#access-mode}

トラベルルーターで **Access Mode** を展開し、必要に応じて **Visible on LAN** の有効・無効を切り替えます。

![LAN での表示設定](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/visible-on-lan.png){class="glboxshadow"}

- **有効**にすると、ローカルデバイスと直接通信できます。インターネットトラフィックは引き続きすべて安全なトンネルを経由します。ただし、メインノードのローカルネットワークにアクセスできない場合があります。

- **無効**にすると、クライアントノードが接続しているローカルネットワークの他のデバイスから、お使いのデバイスが見えなくなります。CarPlay、画面共有、スマートホーム機器との接続などのローカルサービスが動作しない場合があります。メインノードのローカルネットワークにはアクセスでき、インターネットトラフィックはすべて安全なトンネルを経由します。

## よくある質問 {#faq}

1. **動的アクセスコードの形式と有効期間を教えてください。**

    アクセスコードは英大文字のみの 8 文字で、有効期間は **30** 分です。

2. **同じアクセスコードを複数のデバイスで使用できますか？**

    1 つのアクセスコードで接続できるデバイスは 1 台のみです。別のデバイスを接続するには、新しいアクセスコードを生成してください。

3. **メインノードの GoodPAS クライアント一覧からクライアントノードを削除するとどうなりますか？**

    クライアントノードは GoodPAS から切断され、自身のローカルネットワーク経由でインターネットにアクセスします。再接続するには、メインノードで新しいアクセスコードを生成し、クライアントノードで入力してください。

4. **トラベルルーターが保留状態になるのはどのような場合ですか？**

    メインノードがインターネットに接続できなくなると、トラベルルーターは保留状態になります。

5. **トラベルルーターの GoodPAS ページ右上にある Reset ボタンを押すとどうなりますか？**

    トラベルルーターの GoodPAS 設定がすべて消去され、安全なリンクが切断されます。トラベルルーターの画面は **GoodPAS** ページに戻ります。リセットは取り消せません。

    ![クライアントノードのリセット](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/reset-client-node.png){class="glboxshadow"}

6. **ホームルーターで GoodPAS をリセットすると、トラベルルーターはどうなりますか？**

    ホームルーターで GoodPAS をリセットすると、接続中のクライアントは削除され、それぞれのローカルネットワーク経由でインターネットにアクセスします。ホームルーターの画面は **GoodPAS** ページに戻ります。

    ![メインノードのリセット](https://static.gl-inet.com/docs/router/en/4/interface_guide/goodpas_4.11/reset-main-node.png){class="glboxshadow"}

7. **GoodPAS アプリを実行するデバイスがホームルーターに接続できないのはなぜですか？**

    ホームルーターがファームウェア v4.11.1 以降を実行していることと、アクセスコードが未使用で有効期限内であることを確認してください。コードをすでに使用した場合や有効期限が切れた場合は、新しいコードを生成してください。

---

ご不明な点がある場合は、[コミュニティフォーラム](https://forum.gl-inet.com){target="_blank"}をご利用いただくか、[お問い合わせ窓口](https://www.gl-inet.com/contacts/){target="_blank"}へご連絡ください。
