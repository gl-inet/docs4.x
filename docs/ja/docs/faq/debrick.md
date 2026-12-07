# U-Bootを使用してルーターをデブリックする {#using-uboot-to-unbrick-your-router}

DIYプロジェクトや誤ったファームウェアのフラッシュによってルーターがブリックした場合、ルーターにアクセスできなくなることがあります。その場合は、U-Bootフェイルセーフを使用してファームウェアを再インストールできます。

**注意:** U-Boot操作により、ルーターの設定とインストールされているプラグインが削除されます。

---

## 準備 {#preparation}

用意するもの

- イーサネットポートのあるパソコン。ポートがない場合は、USB イーサネットアダプターも必要です。
- イーサネットケーブル
- ピンまたはクリップ（必要な場合）。リセットボタンが小さな穴の奥にある機種では、ボタンを押すために使います。

**注意**: GL-E5800 (Mudi 7) は現在、U-Boot経由でのファームウェアフラッシュに対応していません。

## デブリック手順 {#unbrick-steps}

以下のビデオチュートリアルを参照するか、以下の手順に従ってU-Boot Web UIにアクセスし、ファームウェアを再インストールしてください。

<iframe width="560" height="315" src="https://www.youtube.com/embed/pz0DidfIXRk" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

<small>U-Bootを使用したファームウェア再インストールの手順はほぼ同じです。このビデオではMudi/Mudi V2を例にしています。他のモデルについては、以下の手順に従ってください。</small>

1. [ルーターのファームウェアダウンロードセンター](https://dl.gl-inet.com/){target="_blank"}から、U-Boot ファームウェアをパソコンにダウンロードします。

    一部のモデルでは2つのファームウェアバリアントが提供されています。U-Boot対応ファームウェアをダウンロードしてください。

2. ルーターへの電源供給を切ります。コンピュータをルーターの**イーサネットLANポート**に接続し、他のすべてのポートは接続しないでください。

    !!! note

        一部のモデルでは、特定のLANポートをWANに切り替えることができます。ファームウェアフラッシュにはこのLANポートを使用しないでください。例えば、GL-MT6000 (Flint 2)では、LAN 1を使用せず、LAN 2、LAN 3、またはLAN 4を使用してください。

3. リセットボタンをしっかり押したまま、**ルーターの電源を入れます**。**下記のモデル別の合図に従って、リセットボタンを離します**。タッチスクリーン搭載モデルでは、画面に指示が表示されてからボタンを離してください。

    !!! note "リセットボタンを離す合図（モデル別）"

        同じモデルでも、製造ロットによって LED の色や点滅パターンが異なる場合があります。U-Boot の復旧手順は同じです。LED の点滅状態の変化を確認してください。

        - **GL-MT6000 (Fortify)**の場合: 青色LEDが6回点滅し、その後白色に点灯します。

        - **GL-MG1300 (Mango 2)**の場合: 青色LEDが7回点滅し、その後白色に点灯します。

        - **GL-BE14000 (Flint 4)、GL-BE10000 (Slate 7 Pro)、および GL-BE3600 (Slate 7)**の場合: リセットボタンを約5秒間押し続けると、タッチスクリーンに5秒間のカウントダウンが表示されます。次の案内が画面に表示されるまでリセットボタンを押し続けてください（例：コンピュータのIPアドレスを192.168.1.2に手動で設定し、ブラウザでhttp://192.168.1.1にアクセスしてください）。詳細な手順については手順4に進んでください。

        - **GL-MT3600BE (Beryl 7)**の場合: 青色LEDが7回点滅し、その後白色に点灯します。
        
        - **GL-MT5000 (Brume 3)**の場合: 電源LEDが青色で7回点滅し、その後白色に点灯します。

        - **GL-BE6500 (Flint 3e)**の場合: 青色LEDが6回点滅し、その後白色に点灯します。
        
        - **GL-BE9300 (Flint 3)**の場合: 青色LEDが6回点滅し、その後白色に点灯します。

        - **GL-X2000 (Spitz Plus)**の場合: インターネットLEDが5回点滅し、その後Wi-Fi LEDが点灯し続けます。

        - **GL-B3000 (Marble)**の場合: 青色LEDが7回点滅し、その後白色に点灯します。

        - **GL-MT6000 (Flint 2)**の場合: 青色LEDが6回点滅し、その後白色に点灯します。

        - **GL-MT3000 (Beryl AX)**の場合: 青色LEDが6回点滅し、その後白色に点灯します。

        - **GL-MT2500/GL-MT2500A (Brume 2)**の場合: 電源LEDが青色で5回点滅し、その後白色に点灯します。

        - **GL-X3000 (Spitz AX)**の場合: インターネットLEDが5回点滅し、その後Wi-Fi LEDが点灯し続けます。

        - **GL-XE3000 (Puli AX)**の場合: インターネットLEDが5回点滅し、その後Wi-Fi LEDが点灯し続けます。
            
        - **GL-XE300 (Puli)**の場合: LAN LEDが5回点滅し、その後Wi-Fi LEDが点灯し続けます。

        - **GL-E750 (Mudi)**の場合: 画面には最初に「Booting」、次に「Reset Counting 1 to 4」、最後に「Please Open Web 192.168.1.1」と表示されます。

        - **GL-X750 (Spitz)**の場合: インターネットLEDが5回点滅し、その後Wi-Fi LEDが点灯し続けます。

        - **GL-AX1800 (Flint)**の場合: 青色LEDが5回点滅し、その後白色に点灯します。

        - **GL-AXT1800 (Slate AX)**の場合: 青色LEDが5回点滅し、その後白色に点灯します。

        - **GL-SFT1200 (Opal)**の場合: 青色LEDが5回点滅し、その後白色に点灯します。

        - **GL-MT1300 (Beryl)**の場合: 青色LEDがゆっくり2回点滅し、その後5回速く点滅して白色に点灯します。

        - **GL-A1300 (Slate Plus)**の場合: LEDがゆっくり5回点滅し、その後短時間点灯し、その後常に速く点滅します。

        - **GL-MT300N-V2 (Mango)** および **GL-AR300M (Shadow)**の場合: LEDが5回点滅します。 

        - **GL-X300B (Collie)**の場合: WAN LEDが5回点滅し、その後Wi-Fi LEDが点灯し続けます。

        - **GL-AP1300 (Cirrus)**の場合: 電源LEDがゆっくり5回点滅し、その後短時間点灯し、その後常に速く点滅します。

        - **GL-B1300 (Convexa-B)** および **GL-S1300 (Convexa-S, EOL)**の場合: LEDが4回点滅します。
            
            左端の電源LEDは常に点灯したままで、右端のWi-Fi LEDが4回点滅し、その後中央のMesh LEDが点灯し続けます。
            
            （一部の古いGL-B1300では、左端の電源LEDは常に点灯したままで、中央のLEDと右端のLEDが同時に5回点滅し、その後点灯し続けます。）

        - **GL-B2200 (Velica)**の場合: 2つのLEDは最初青色で、次に白色に変わり5回点滅し、その後青色に点灯します。

        - **GL-SF1200**の場合: 5G LEDが5回点滅し、その後点灯し続けます。

        - **GL-S200**の場合: シアン色LEDが5回点滅し、その後短時間紫色に変わり、その後シアン色に点灯します。
        
        - **GL-AR750 (Creta)** および **GL-AR750S-EXT (Slate)**の場合: LEDが5回点滅します。 
        
        - **GL-USB150 (Microuter)**、**microuter-N300** および **GL-AR150 (White)**の場合: LEDが5回点滅します。

        - **GL-MV1000/GL-MV1000W (Brume)**の場合: LEDの繰り返し点滅はありません。電源LEDとWAN LEDは常に点灯したままです。
        
        - **GL-MiFi**の場合: LEDが6回点滅します。

        - **GL-MT300N** および **GL-MT300A**の場合: LEDが3回点滅します。

4. コンピュータのIPアドレスを**192.168.1.2**に手動で設定します。OSごとの手順は以下を参照してください。

    ??? "Windows 7 / Windows 10"

        1. **コントロールパネル** -> **ネットワークとインターネット** -> **ネットワークと共有センター** -> **アダプター設定の変更**に移動します。

        2. **ローカルエリア接続**を右クリック -> **プロパティ**。

        3. **インターネットプロトコルバージョン4 (TCP/IPv4)**をクリック -> **プロパティ**。

        4. **IPアドレス**を`192.168.1.2`に手動で設定します。

        5. **サブネットマスク**を`255.255.255.0`に設定します。

            ![ipv4 properties](https://static.gl-inet.com/docs/router/en/4/faq/debrick/set_ip.jpg){class="glboxshadow"}

        6. **OK**ボタンをクリックします。

    ??? "Windows 11"

        1. 設定を開きます。

        2. **ネットワークとインターネット**をクリックします。

        3. **イーサネット**タブをクリックします。

            ![windows 11 ethernet](https://static.gl-inet.com/docs/router/en/4/faq/debrick/windwos11_ethernet.png){class="glboxshadow"}

        4. 「IP割り当て」セクションで、**編集**ボタンをクリックします。

            ![windows 11 ethernet edit](https://static.gl-inet.com/docs/router/en/4/faq/debrick/windows11_ethernet_ip_assignment_edit.png){class="glboxshadow"}

        5. **手動**オプションを選択します。

            ![windows 11 ethernet edit](https://static.gl-inet.com/docs/router/en/4/faq/debrick/windows11_ethernet_edit_ip_settings.png){class="glboxshadow"}

        6. **IPv4**トグルスイッチをオンにします。

        7. 固定**IPアドレス**を**192.168.1.2**に設定します。

            ![windows 11 ethernet edit](https://static.gl-inet.com/docs/router/en/4/faq/debrick/windows11_ethernet_edit_ip_settings_2.png){class="glboxshadow"}

        8. **サブネットマスク**を**255.255.255.0**に指定します。

        9. **保存**ボタンをクリックします。

    ??? "macOS"

        **注:** 以下の手順では、macOS Big Sur 11 の画面を例として使用します。ほかのバージョンをお使いの場合は、[Apple サポート](https://support.apple.com/guide/mac-help/mh11939/mac){target="_blank"}でお使いの macOS のバージョンを選択し、手順を確認してください。

        1. 画面左上の**Apple**アイコンをクリックし、**システム環境設定**を選択します。

            ![macos system preferences](https://static.gl-inet.com/docs/router/en/4/faq/debrick/macos_system_preferences.png){class="glboxshadow"}

        2. **ネットワーク**をクリックします。

            ![macos system preferences network](https://static.gl-inet.com/docs/router/en/4/faq/debrick/macos_system_preferences_network.png){class="glboxshadow"}

        3. 左側の**イーサネット**をクリックし、**IPv4の設定**の横にあるドロップダウンボックスをクリックして**手動**を選択します。USBイーサネットアダプターを使用している場合、イーサネットが見つからず、USBイーサネットアダプターの名前として表示される場合があります。

            ![macos ip manually](https://static.gl-inet.com/docs/router/en/4/faq/debrick/macos_ip_manually_1.png){class="glboxshadow"}

        4. **IPv4アドレス**に`192.168.1.2`、**サブネットマスク**に`255.255.255.0`、**ルーター**に`192.168.1.1`を入力し、右下の適用ボタンをクリックします。

            ![macos ip manually](https://static.gl-inet.com/docs/router/en/4/faq/debrick/macos_ip_manually_2.png){class="glboxshadow"}

    ??? "Linux"

        以下では Ubuntu 24.04 LTS Desktop を例に説明します。

        1. **Settings** -> **Network** を開き、**Wired** 接続の横にある歯車アイコンをクリックします。

            ![linux ip manually 1](https://static.gl-inet.com/docs/router/en/4/faq/debrick/linux_ip_manually_1.png){class="glboxshadow"}

        2. **IPv4** タブを選択し、**IPv4 Method** を **Manual** に設定します。**Addresses** の **Address** に `192.168.1.2`、**Netmask** に `255.255.255.0` を入力します。

            ![linux ip manually 2](https://static.gl-inet.com/docs/router/en/4/faq/debrick/linux_ip_manually_2.png){class="glboxshadow"}

        3. **Apply** をクリックします。設定を反映するには、有線接続をいったんオフにしてからオンに戻します。

5. Webブラウザーで**http://192.168.1.1**にアクセスします。これはU-Boot Web UIです。

    ![Uboot web ui](https://static.gl-inet.com/docs/router/en/4/faq/debrick/uboot_ui.png){class="glboxshadow"}
    
    !!! Note 
    
        - U-Boot Web UIにアクセスできない場合は、実行中のVPNまたはプロキシソフトウェアがないか確認してください。TailscaleやZeroTierを含む、すべてのVPNまたはプロキシソフトウェアを無効にしてください。
    
        - 上記のU-Boot Web UIは、製造日によってU-Bootバージョンが異なるため、実際に表示されるものと完全に同じではない場合があります。極端な場合には、U-Bootバージョンのアップグレードをお勧めします。[こちら](upgrade_uboot_version.md)のチュートリアルを参照してください。

6. **Choose file** をクリックしてファームウェアファイルを選択し、**Update firmware** をクリックします。

7. 約 3 分待ちます。**ファームウェアの更新中は、デバイスの電源を切らないでください。** 書き込みが正常に完了すると、ルーターは自動で再起動します。

    ![updating](https://static.gl-inet.com/docs/router/en/4/faq/debrick/updating.png){class="glboxshadow"}

    再起動後、[LED インジケーターの状態](led.md)を参照し、お使いのモデルの LED 表示を確認してください。

8. 手順 4 で変更した IP 設定を元に戻します。パソコンをイーサネットケーブルでルーターの LAN ポートに接続するか、Wi-Fi で接続します。**192.168.8.1** からルーターの Web 管理パネルに再度アクセスできます。

    **注:** アクセスするには、シークレットウィンドウや InPrivate ウィンドウを開くか、ブラウザーのキャッシュと Cookie を削除する必要がある場合があります。

---

ご不明な点がある場合は、[コミュニティフォーラム](https://forum.gl-inet.com){target="_blank"} または [お問い合わせ](https://www.gl-inet.com/contacts/){target="_blank"} をご利用ください。
