# PAS100 (GL-PAS100) ユーザーガイド {#pas100-gl-pas100-user-guide}

## 製品概要 {#product-overview}

PAS100 (GL-PAS100) は、自宅やオフィスのネットワークへのリモートアクセスと、そのネットワークを経由したインターネット接続に対応するプライベートアクセスドングルです。既存のルーターを交換せずに Ethernet または Wi-Fi で接続できます。内蔵タッチスクリーンでデバイスを設定し、Web ポータルを使わずにアクセスコードを生成できます。外出先では、GoodPAS アプリまたは対応する GL.iNet トラベルルーターから PAS100 に暗号化接続を確立できます。接続後は、ファイル、内部向け Web ページ、NAS など、通常は自宅やオフィスのネットワーク内でのみ利用できるリソースにアクセスできます。

![PAS100 の各部](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/pas100_interface.png){class="glboxshadow"}

## パッケージ内容 {#package-contents}

パッケージには以下のものが同梱されています。

- 1 x PAS100 (GL-PAS100)
- 1 x ユーザーマニュアル
- 1 x サンキューカード
- 1 x Ethernet ケーブル
- 1 x 電源ケーブル
- 1 x 電源アダプター
- 1 x 変換プラグ（配送先の国に応じた仕様）

## タッチスクリーン {#touchscreen}

| 画面表示 | 説明 |
| :------- | :--- |
| ![起動画面](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/booting.png){width="400"} | **起動中** |
| ![画面ロックのパスコード設定](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/set-passcode.png){width="400"} | **画面ロックのパスコード設定**<br>プライバシーを保護するため、PAS100 の画面ロックにパスコードを設定します。 |
| ![ネットワーク接続](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/network.png){width="400"} | **ネットワーク接続**<br>Ethernet または Wi-Fi でインターネット接続を設定します。 |
| ![ホーム画面](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/home.png){width="400"} | **ホーム画面**<br>**Account** では、PAS100 をアカウントに紐付けるためのコードを生成します。紐付けると、GoodPAS アプリから PAS100 をリモートで管理できます。<br>**Device** では、リモートアクセス用のコードの生成と、接続中のクライアントの管理ができます。<br>**Settings** では、タッチスクリーンのパスコード、ファームウェアの更新、ネットワーク設定を管理します。 |
| ![基本設定](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/settings.png){width="300"} | **基本設定**<br>**Passcode** では、タッチスクリーンのロックの有効・無効の切り替えと、パスコードの変更ができます。<br>**Update** では、デバイスのファームウェアを更新します。<br>**Network** では、インターネット接続とフェイルオーバーを設定します。 |
| ![ネットワーク設定](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/touchscreen/network-settings.png){width="300"} | **ネットワーク設定**<br>**Ethernet** では、有線ネットワーク接続を設定します。<br>**Wi-Fi** では、Wi-Fi ネットワークに接続します。<br>**Failover** を有効にすると、Ethernet 接続が切れた場合に自動的に Wi-Fi に切り替わります。 |

## PAS100 に接続する方法 {#how-to-connect-to-pas100}

### 1. 電源を入れる {#1-power-on}

電源アダプターの 2 つの部品を組み立てます。PAS100 に接続し、コンセントに差し込むと PAS100 が自動的に起動します。

### 2. インターネットに接続する {#2-connect-to-the-internet}

Ethernet または Wi-Fi で PAS100 のインターネット接続を設定します。

- Ethernet

    Ethernet ケーブルを使って、PAS100 の Ethernet ポートを、インターネットに接続できるルーター、ネットワークスイッチ、または壁面の Ethernet ポートに接続します。

- Wi-Fi

    タッチスクリーンで Wi-Fi アイコンをタップし、利用可能なネットワークを検索します。接続先のネットワークを選択してパスワードを入力し、**Apply** をタップします。

PAS100 がネットワークに接続すると、タッチスクリーンに「IP Obtained」と表示されます。

### 3. 画面ロックのパスコードを設定する {#3-set-a-screen-lock-passcode}

セキュリティのため、画面の案内に従って、PAS100 のタッチスクリーンをロックするパスコードを設定してください。**Settings** -> **Passcode** で、ロックの有効・無効を切り替えたり、パスコードを変更したりできます。

### 4. リモートアクセスを設定する {#4-set-up-remote-access}

GoodPAS ネットワークでは、PAS100 はメインノードとしてのみ動作し、1 台以上のクライアントノードとの間に安全な接続を確立します。接続したクライアントノードは、PAS100 が接続しているローカルネットワーク上のデバイスやサービスにアクセスできます。また、そのネットワークのパブリック IP アドレスを使ってインターネットにアクセスできます。

対応する GL.iNet トラベルルーターまたは GoodPAS アプリを実行するデバイスをクライアントノードとして使用できます。以下のいずれかの方法でリモートアクセスを設定してください。

#### GoodPAS アプリを使用する場合 {#using-the-goodpas-app}

ここでは、PAS100 と GoodPAS アプリを実行するノートパソコンを使用して GoodPAS ネットワークを設定します。

1. GoodPAS アプリをインストールします。

    GoodPAS アプリは Windows、macOS、Android、iOS に対応しています。タッチスクリーンに表示される QR コードを読み取るか、[GoodPAS アプリのダウンロードページ](https://www.gl-inet.com/pages/app-pas){target="_blank"}を開き、スマートフォンやパソコンなどのデバイスにアプリをダウンロードしてインストールします。

    ![GoodPAS アプリのダウンロード](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/download-app.png){class="glboxshadow"}

2. ノートパソコンを Wi-Fi または Ethernet で、インターネットに接続できるネットワークに接続します。

3. アクセスコードを生成します。

    以下のように PAS100 のタッチスクリーンで **Device** アイコンをタップし、アクセスコードを生成します。

    ![アクセスコードの生成](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/generate-access-code.png){class="glboxshadow"}

    **注意**: アクセスコードの有効期間は **30** 分です。有効期限が切れた場合は、接続する前に新しいアクセスコードを生成してください。

4. アクセスコードを入力します。

    ノートパソコンで GoodPAS アプリを開き、アクセスコードを入力します。GoodPAS アプリが自動的に PAS100 に接続します。

    モバイル版の GoodPAS アプリを使用する場合は、QR コードを読み取って接続することもできます。この方法ではアクセスコードの手入力は不要です。

    ![アクセスコードの入力](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/enter-access-code.png){class="glboxshadow"}

    接続が確立すると、GoodPAS アプリのホーム画面にインターネット出口の IP アドレスと接続状態が表示されます。

    ![GoodPAS アプリのホーム画面](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/home-page.png){class="glboxshadow"}

#### GL.iNet トラベルルーターを使用する場合 {#using-a-glinet-travel-router}

ここでは、**PAS100** と **Beryl AX (GL-MT3000)** を使用して GoodPAS ネットワークを設定します。

**注意**: トラベルルーターが GoodPAS に対応し、ファームウェア v4.11.1 以降を実行している必要があります。

1. 以下のように PAS100 のタッチスクリーンで **Device** アイコンをタップし、アクセスコードを生成します。

    ![アクセスコードの生成](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/generate-access-code.png){class="glboxshadow"}

    **注意**: アクセスコードの有効期間は **30** 分です。有効期限が切れた場合は、接続する前に新しいアクセスコードを生成してください。

2. Beryl AX の Web 管理パネルにログインし、**INTERNET** ページを開きます。対応する接続方法（**Ethernet**、**Repeater**、**Tethering**、**Cellular**）のいずれかでインターネットに接続します。

    以下の例では、Beryl AX が深圳にある iPhone 17 のパーソナルホットスポットに接続されています。iPhone 17 は中国聯通（China Unicom）の広東省のネットワークを使用しています。

    ![トラベルルーターのインターネット接続](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-network.png){class="glboxshadow"}

3. Beryl AX の Web 管理パネルで **CLOUD SERVICES** -> **GoodPAS** に移動し、**Get Started** をクリックします。

    ![GoodPAS の設定開始](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-router-1.png){class="glboxshadow"}

    手順 1 で取得したアクセスコードを入力します。

    ![アクセスコードの入力欄](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-router-2.png){class="glboxshadow"}

    検証が完了するまで待ちます。Beryl AX が PAS100 に接続すると、PAS100 が接続しているネットワークを経由してインターネットにアクセスできます。

    ![GoodPAS 接続の確立](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/travel-router-3.png){class="glboxshadow"}

    トラベルルーターの GoodPAS ページでは、接続状態の確認、リンク速度テスト、**Access Mode** の設定ができます。詳しくは [GoodPAS ガイド](../../interface_guide/goodpas_4.11.md)を参照してください。

## GoodPAS アプリで管理する {#goodpas-app-management}

GoodPAS は、GL.iNet が開発したリモートアクセスおよび PAS デバイス管理用のアプリです。アプリで PAS100 をアカウントに紐付けると、デバイス情報の確認やクライアントの管理をリモートで行えます。

### ログインしてデバイスを紐付ける {#sign-in-and-bind-a-device}

1. GoodPAS アプリの **Sign in** ページで、GL.iNet アカウントにログインします。アカウントをお持ちでない場合は、先に作成してください。

    ![ログイン画面](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/log-in.png){class="glboxshadow"}

2. 以下のように PAS100 のタッチスクリーンで **Account** アイコンをタップし、紐付けコードを生成します。

    ![紐付けコードの生成](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/binding-code.png){class="glboxshadow"}

    **注意**: 紐付けコードの有効期間は **1** 分です。有効期限が切れた場合は、新しいコードを生成してください。

3. GoodPAS アプリで **My Devices** ページを開き、紐付けコードを入力して PAS100 をアカウントに紐付けます。紐付けたアカウントは PAS100 のタッチスクリーンでも確認できます。

    ![紐付けコードの入力](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-device.png){class="glboxshadow"}

    複数の PAS100 をお持ちの場合は、画面右下の **+** ボタンをクリックし、各デバイスの紐付けコードを入力してアカウントに追加します。

    ![別のデバイスの紐付け](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/bind-other-devices.png){class="glboxshadow"}

    PAS100 をアカウントに紐付けたら、対象のデバイスをクリックして管理ページを開きます。このページでは、基本情報の表示、クライアントの接続状態の確認、新規クライアントの追加ができます。

### クライアントを管理する {#manage-clients}

クライアント一覧には、各クライアントの接続状態と、接続時間または最終接続日時が表示されます。このセクションでは、クライアントの追加、名前の変更、削除をリモートで行えます。

**注意**: 緑色のドットは接続中、灰色のドットは未接続のクライアントを示します。

![クライアント情報](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/client-info.png){class="glboxshadow"}

クライアント一覧で、名前を変更するには鉛筆アイコンを、削除するにはゴミ箱アイコンをクリックします。

外出先から新しいクライアントデバイスを PAS100 に接続するには、管理ページ上部の **Add Client** をクリックし、クライアント名を入力します。

![クライアントの追加](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-1.png){class="glboxshadow"}

アクセスコードが自動的に生成されます。**Copy** でコードをコピーし、**QR Code** で QR コードを表示し、**Share** でコードを共有できます。

![クライアントのアクセスコード](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-2.png){class="glboxshadow"}

新しいクライアントデバイスにアクセスコードを入力して PAS100 に接続します。接続すると、以下のようにクライアント一覧に表示されます。

![クライアント一覧に追加されたデバイス](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/add-client-3.png){class="glboxshadow"}

### デバイス情報を確認する {#view-device-information}

**Basic info** セクションを展開すると、PAS100 の名前、デバイス ID、MAC アドレス、ファームウェアバージョンを確認できます。

![デバイスの基本情報](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/basic-info.png){class="glboxshadow"}

デバイス名の横にある鉛筆アイコンをクリックすると、名前を変更できます。

![デバイス名の変更](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/edit-device-name.png){class="glboxshadow"}

### デバイスの紐付けを解除する {#unbind-the-device}

PAS100 とアカウントの紐付けを解除するには、ページ下部の **Unbind** をクリックします。PAS100 からもアカウントの紐付け情報が消去されます。

![デバイスの紐付け解除](https://static.gl-inet.com/docs/router/en/4/user_guide/gl-pas100/unbind.png){class="glboxshadow"}

## よくある質問 {#faq}

1. **GoodPAS とは何ですか？ PAS100 との関係を教えてください。**

    GoodPAS は、ハードウェアとソフトウェアを組み合わせた専用のプライベートアクセスシステム（Private Access System、PAS）です。暗号化トンネルを使って、外部ネットワークから自宅やオフィスのネットワーク上のデバイスとサービスにアクセスできます。

    PAS100 は、GoodPAS サーバーを構築するための独立したハードウェアです。GL.iNet ルーターの一部にも、モデルとファームウェアのバージョンに応じて GoodPAS 機能が搭載されています。

2. **PAS100 経由でどのようなデバイスやサービスにリモートアクセスできますか？**

    PAS100 に接続されている自宅やオフィスのネットワーク上で、通信可能なデバイスやサービスにリモートアクセスできます。例として、NAS、IP カメラ、プリンター、内部システムがあります。利用できるリソースはネットワーク設定とアクセス権限によって異なります。

3. **PAS100 を Ethernet と Wi-Fi に同時に接続できますか？ 使用する接続を手動で選べますか？**

    PAS100 は Ethernet と Wi-Fi の両方に同時に接続できます。インターネットアクセスに使用できるのは一度に 1 回線で、Ethernet が優先されます。手動切り替えには対応していません。フェイルオーバーを有効にすると、Ethernet 接続が切れた場合に自動的に Wi-Fi に切り替わります。

4. **手持ちのルーターをクライアントノードとして PAS100 に接続できますか？**

    GoodPAS に対応し、ファームウェア v4.11.1 以降を実行している GL.iNet トラベルルーターは、クライアントノードとして PAS100 に接続できます。ホームルーターはクライアントノードとして使用できません。
