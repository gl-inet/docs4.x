# ネットワークストレージ {#network-storage}

## はじめに {#introduction}

ネットワークストレージを使うと、ルーターに接続した USB ドライブや microSD カードのファイルを共有できます。ネットワーク上のデバイスは、対応するファイル共有プロトコルを使用し、設定されたアクセス権限に従って共有フォルダーにアクセスできます。

GL.iNet ルーターには、モデルに応じて microSD (TF) カードスロット、USB フラッシュドライブやポータブル外付けハードドライブ用の USB ポート、またはその両方が搭載されています。モデルが対応するサービスに応じて、Samba、WebDAV、DLNA でファイルを共有できます。対応ファイルシステムには NTFS、FAT32、ext4 があります。

!!! Note

    1. USB ハードドライブは、ルーターの USB ポートが供給できる電力を超える電力を必要とする場合があります。ドライブに必要な場合は外部電源を使用してください。

    2. USB ポートを搭載していても、内蔵フラッシュストレージの容量が限られているため、ネットワークストレージに対応していないモデルがあります。

    3. Web 管理パネルでは共有フォルダーを設定できますが、ファイルの管理はできません。ストレージデバイス上のファイルを管理するには、以下で説明する対応クライアントか、[モバイルアプリ](https://www.gl-inet.com/app/#download-app-glinet){target="_blank"}を使用してください。

## 対応モデル {#supported-models}

次の表に、ネットワークストレージに対応するモデルと、各モデルで利用できるサービスを示します。

内蔵フラッシュストレージが 32 MB 以下のモデルは、ネットワークストレージに対応していません。

| ルーターモデル                           | Samba | WebDAV | DLNA | USBポート | MicroSDカード |
| :--------------------------------------- | :---: | :----: | :---: | :-------: | :-----------: |
| GL-MT6000 (Fortify) | √ | √ | √ | √ | - |
| GL-MG1300 (Mango 2) | √ | - | - | √ | - |
| GL-BE14000 (Flint 4) | √ | √ | √ | √ | - |
| GL-BE10000 (Slate 7 Pro)               | √     | √     | √     | √        | -            |
| GL-E5800 (Mudi 7)                      | √     | √     | √     | √        | -            |
| GL-MT3600BE (Beryl 7)                  | √     | √     | √     | √        | -            |
| GL-MT5000 (Brume 3)                    | √     | √     | √     | √        | -            |
| GL-BE9300 (Flint 3)                    | √     | √     | √     | √        | -            |
| GL-BE6500 (Flint 3e)                   | √     | √     | √     | √        | -            |
| GL-BE3600 (Slate 7)                    | √     | √     | √     | √        | -            |
| GL-X2000 (Spitz Plus)                  | √     | √     | √     | √        | -            |
| GL-MT6000 (Flint 2)                    | √     | √     | √     | √        | -            |
| GL-XE3000 (Puli AX)                    | √     | √     | √     | √        | √            |
| GL-X3000 (Spitz AX)                    | √     | √     | √     | √        | √            |
| GL-MT3000 (Beryl AX)                   | √     | √     | √     | √        | -            |
| GL-MT2500/GL-MT2500A (Brume 2)         | √     | √     | √     | √        | -            |
| GL-AXT1800 (Slate AX)                  | √     | √     | √     | √        | √            |
| GL-AX1800 (Flint)                      | √     | √     | √     | √        | -            |
| GL-A1300 (Slate Plus)                  | √     | √     | √     | √        | -            |
| GL-S1300 (Convexa-S)                   | √     | √     | √     | √        | -            |
| GL-SFT1200 (Opal)<br>**FW 4.8+**     | √     | -     | -     | √        | -            |
| GL-E750V2 (Mudi V2)<br>**FW 4.8+**   | √     | -     | -     | √        | √            |
| GL-AR750S-EXT (Slate)<br>**FW 4.7+** | √     | -     | -     | √        | √            |

## ストレージデバイスを接続する {#connect-storage-device}

microSD (TF) カードを挿入するには、ルーターの電源を切り、カードを挿入してから再び電源を入れます。

USB ドライブをルーターの USB ポートに接続します。ドライブに外部電源が必要な場合は、外部電源も接続してください。

ルーターの Web 管理パネルにログインし、**APPLICATIONS** -> **Network Storage** に移動します。

![network storage](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/network_storage_init.png){class="glboxshadow"}

ルーターがストレージデバイスを検出すると、以下のようにデバイスの詳細が表示されます。

![network storage, disk found](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/disk_found.png){class="glboxshadow"}

## Samba をセットアップする {#set-up-samba}

1. **Enable Samba** をオンにし、**Apply** をクリックします。

    ![enable samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba1.png){class="glboxshadow"}

    * **Allow Access Samba from WAN**: ルーターの WAN 側ネットワーク上のデバイスから Samba サービスへのアクセスを許可する場合は、このオプションを有効にします。

2. **Quick Setup Share** をクリックして共有フォルダーを設定します。

    ![samba quick setup share](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba2.png){class="glboxshadow"}

3. ユーザーを追加し、**Next** をクリックします。ファイル共有用のユーザーアカウントがすでに存在する場合、この手順はスキップされます。

    ![samba quick setup share, add a user](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba3.png){class="glboxshadow"}

4. 三角アイコンをクリックしてフォルダー一覧を展開します。共有するフォルダーを選択し、**Next** をクリックします。ストレージ項目内のすべてのフォルダーを共有するには、その項目名（例：`disk1_part1`）を選択します。

    ![samba quick setup share, add shared folder](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba4.png){class="glboxshadow"}

5. 共有フォルダーを設定します。

    新しいユーザーはデフォルトで **Read-Only User** に追加されます。ファイルの変更や削除を許可するには、ユーザーを **Read-Only User** から削除し、**Read-Write User** に追加します。**Apply** をクリックして設定を保存します。

    セキュリティのため、**Anonymous Access** は無効のままにしてください。

    ![samba quick setup share, shared folder settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba5.png){class="glboxshadow"}

6. フォルダーのアクセスリンクをコピーします。

    Windows と、macOS、Linux、Android、iOS などの Unix 系 OS 用のアクセスリンクが表示されます。

    適切なリンクを使用して共有フォルダーにアクセスします。手順については、[Samba クライアント](#samba-client)を参照してください。

    ![samba quick setup share, folder access link](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba6.png){class="glboxshadow"}

    **注意:** **Allow Access Samba from WAN** が有効で、ルーターの WAN 側ネットワークから共有フォルダーにアクセスする場合は、アクセスリンク内の LAN IP アドレス（デフォルトは 192.168.8.1）をルーターの WAN IP アドレスに置き換えます。WAN IP アドレスは、Web 管理パネルの **INTERNET** ページに表示されます。

---

## WebDAV をセットアップする {#set-up-webdav}

1. **Enable WebDAV** をオンにし、**Apply** をクリックします。

    ![enable webdav](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav1.png){class="glboxshadow"}

    * **Allow Access WebDAV from WAN**: ルーターの WAN 側ネットワーク上のデバイスから WebDAV サービスへのアクセスを許可する場合は、このオプションを有効にします。

    * **WebDAV Protocol**: **HTTP** は通信を暗号化しません。**HTTPS** は通信を暗号化し、自己署名証明書を使用します。

    * **WebDAV Port**: 他のサービスと競合しない限り、デフォルトのポートを使用してください。変更する場合は、推奨範囲の 1024–65535 内のポートを使用します。

2. **Quick Setup Share** をクリックして共有フォルダーを設定します。

    ![WebDAV の共有のクイック設定](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav2.png){class="glboxshadow"}

3. ユーザーを追加し、**Next** をクリックします。ファイル共有用のユーザーアカウントがすでに存在する場合、この手順はスキップされます。

    ![webdav quick setup share, add a user](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav3.png){class="glboxshadow"}

4. 三角アイコンをクリックしてフォルダー一覧を展開します。共有するフォルダーを選択し、**Next** をクリックします。ストレージ項目内のすべてのフォルダーを共有するには、その項目名（例：`disk1_part1`）を選択します。

    ![webdav quick setup share, add shared folder](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav4.png){class="glboxshadow"}

5. 共有フォルダーを設定します。

    新しいユーザーはデフォルトで **Read-Only User** に追加されます。ファイルの変更や削除を許可するには、ユーザーを **Read-Only User** から削除し、**Read-Write User** に追加します。**Apply** をクリックして設定を保存します。

    セキュリティのため、**Anonymous Access** は無効のままにしてください。

    ![webdav quick setup share, shared folder settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav5.png){class="glboxshadow"}

6. フォルダーのアクセスリンクをコピーします。

    Windows と、macOS、Linux、Android、iOS などの Unix 系 OS 用のアクセスリンクが表示されます。

    適切なリンクを使用して共有フォルダーにアクセスします。手順については、[WebDAV クライアント](#webdav-client)を参照してください。

    ![webdav quick setup share, folder access link](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav6.png){class="glboxshadow"}

    **注意:** **Allow Access WebDAV from WAN** が有効で、ルーターの WAN 側ネットワークから共有フォルダーにアクセスする場合は、アクセスリンク内の LAN IP アドレス（デフォルトは 192.168.8.1）をルーターの WAN IP アドレスに置き換えます。WAN IP アドレスは、Web 管理パネルの **INTERNET** ページに表示されます。

---

## DLNA をセットアップする {#set-up-dlna}

1. **Enable DLNA** をオンにし、**Apply** をクリックします。

    ![enable dlna](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/dlna1.png){class="glboxshadow"}

2. 必要に応じて **Share Path** を変更します。

    ![dlna share path](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/dlna2.png){class="glboxshadow"}

3. DLNA 対応のスマートテレビをルーターのネットワークに接続し、テレビのメディアプレーヤーで DLNA サーバーを検索します。

---

## Samba クライアント {#samba-client}

=== "Windows"

    以下では Windows 11 を例に説明します。Windows 10 でも手順は同様ですが、メニュー項目が異なる場合があります。

    File Explorer を開き、左ペインの **This PC** を右クリックします。表示されたコンテキストメニューから **Show more options** -> **Add a network location** を選択します。

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location.png){class="glboxshadow"}

    **Choose a custom network location** をクリックして、**Next** をクリックします。

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_2.png){class="glboxshadow"}

    Samba の設定に表示された Windows 用のアクセスリンクを入力し、**Next** をクリックします。

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_3.png){class="glboxshadow"}

    このネットワークの場所の名前を入力し、**Next** をクリックします。

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_4.png){class="glboxshadow"}

    **Finish** をクリックします。

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_5.png){class="glboxshadow"}

    入力を求められたら、ファイル共有用のユーザー名とパスワードを入力し、**OK** をクリックします。

    ![windows 11 add network location](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/windows11_add_network_location_6.png){class="glboxshadow"}

=== "macOS"

    Finder を使用して、SMB 経由で共有フォルダーにアクセスします。

    Finder を開き、メニューバーで **Go** -> **Connect to Server** を選択します。Samba の設定に表示された Unix 系 OS 用のアクセスリンクを貼り付けます。

    ![network storage, mac os finder connect to server](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_connect_to_server.png){class="glboxshadow"}

    入力を求められたら、共有フォルダーの設定時に作成したユーザー名とパスワードを入力します。

    **Anonymous Access** が有効な場合は、代わりに **Guest** を選択します。

    ![network storage, mac os finder connect to server username password](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_username_password.png){class="glboxshadow"}

    **Continue** をクリックします。接続したサーバーが Finder のサイドバーに表示されます。

    ![network storage, mac os finder samba connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/finder_samba_connected.png){class="glboxshadow"}

=== "Android"

    SMB ファイル共有に対応した Android アプリは多数あります。以下では [Cx File Explorer](https://play.google.com/store/apps/details?id=com.cxinventor.file.explorer&hl=en&gl=US){target="_blank"} を例に説明します。

    ホーム画面で **NETWORK** をタップします。

    ![cx file explorer home page](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_home.png){class="glboxshadow" width="400"}

    **New Location** をタップします。

    ![Cx File Explorer での新しい場所の追加](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_new_location.png){class="glboxshadow" width="400"}

    **SMB** をタップします。

    ![Cx File Explorer での SMB サービスの選択](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_remote.png){class="glboxshadow" width="350"}

    **Host**、**Username**、**Password** を入力します。匿名アクセスを使用する場合は、**Anonymous** チェックボックスを選択してください。

    ![Cx File Explorer の SMB 接続設定](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_smb.png){class="glboxshadow" width="350"}

=== "iOS"

    iOS の [Files](https://apps.apple.com/us/app/files/id1232058109){target="_blank"} アプリは SMB ファイル共有に対応しています。[Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"} など、ほかのアプリも使用できます。

    以下では、それぞれのアプリで共有フォルダーにアクセスする方法を説明します。

    - [Files](https://apps.apple.com/us/app/files/id1232058109){target="_blank"} アプリで Samba サーバーに接続する方法。

        **Files** アプリを開きます。削除している場合は、App Store から再インストールしてください。

        ![search files on iphone](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios15-iphone-12-pro-home-screen-search-files.jpg){class="glboxshadow" width="300"}

        画面下部の **Browse** タブをタップし、右上の **More**（3 点）ボタンをタップします。

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_1.png){class="glboxshadow" width="560"}

        **Connect to Server** をタップします。[Samba をセットアップする](#set-up-samba)で取得した Unix 系 OS 用のアクセスリンクを入力し、**Connect** をタップします。

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_2.png){class="glboxshadow" width="560"}

        **Registered User** を選択し、**Name** と **Password** にファイル共有用のユーザー名とパスワードを入力します。**Anonymous Access** が有効な場合は、代わりに **Guest** を選択します。

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_3.png){class="glboxshadow" width="560"}

        **Next** をタップしてサーバーに接続し、利用可能な共有フォルダーを表示します。

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_4.png){class="glboxshadow" width="560"}

        接続したサーバーは、**Browse** タブの **Shared** の下に表示されます。

        ![ios files set up SMB](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/ios_files_smb_5.png){class="glboxshadow" width="560"}

    - [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"} アプリで Samba サーバーに接続する方法。

        右下のプラスボタンをタップします。

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_1.png){class="glboxshadow" width="560"}

        **Add Connection** をタップします。

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_2.png){class="glboxshadow" width="560"}

        **Windows SMB** をタップします。

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_3.png){class="glboxshadow" width="560"}

        **Title** に接続名、**URL** にアクセスリンク、**Login** と **Password** にファイル共有用のユーザー名とパスワードを入力します。 **Anonymous Access** が有効な場合は、**Login** と **Password** を空欄のままにします。

        **Done** をタップして接続を保存します。

        ![documents samba](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/documents_4_samba.png){class="glboxshadow" width="560"}

## WebDAV クライアント {#webdav-client}

=== "Windows"

    WebDAV に対応したソフトウェアは多数あります。たとえば [RaiDrive](https://www.raidrive.com/){target="_blank"}、[Cyberduck](https://cyberduck.io/download/){target="_blank"}、[WinSCP](https://winscp.net/eng/index.php){target="_blank"} などがあります。

    ここでは RaiDrive を例に説明します。

    上部の **Add** ボタンをクリックします。

    ![RaiDrive WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/raidrive_add.png){class="glboxshadow"}

    **Storage** エリアで **NAS** -> **WebDAV** を選択します。

    **Address** エリアで、**Address** の横にあるチェックボックスをオンまたはオフにして HTTPS または HTTP を選択し、アドレスを入力します。ルーターの WebDAV 設定で指定したプロトコルを使用してください。

    **Account** エリアでファイル共有用のユーザー名とパスワードを入力します。ルーターで **Anonymous Access** が有効な場合は、代わりに **Anonymous** を選択します。

    **Connect** をクリックします。共有フォルダーが、選択したドライブ文字でエクスプローラーに表示されます。

    ![RaiDrive WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/raidrive_new_drive_webdav.png){class="glboxshadow"}

=== "macOS"

    WebDAV に対応したアプリは多数あります。たとえば [FE File Explorer](https://apps.apple.com/hk/app/fe-file-explorer/id1444382558?l=en&mt=12){target="_blank"} や [Cyberduck](https://cyberduck.io/download/){target="_blank"} などがあります。

    ここでは FE File Explorer を例に説明します。

    上部の **Add** ボタンをクリックします。

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_add.png){class="glboxshadow"}

    **WebDAV** を選択します。

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_webdav.png){class="glboxshadow"}

    接続設定を入力します。ルーターで **Anonymous Access** が有効な場合は、**User Name** と **Password** を空欄のままにします。**Save & Connect** をクリックします。

    ![FE File Explorer WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/fe_file_explorer_webdav_connection_setting.png){class="glboxshadow"}

    HTTPS で接続すると、ルーターが自己署名証明書を使用しているため、証明書の警告が表示される場合があります。証明書を受け入れる前に、サーバーのアドレスがルーターのアドレスと一致することを確認してください。

=== "Android"

    WebDAV に対応した Android アプリは多数あります。ここでは [Cx File Explorer](https://play.google.com/store/apps/details?id=com.cxinventor.file.explorer&hl=en&gl=US){target="_blank"} を例に説明します。

    **注意:** Cx File Explorer は WebDAV 接続での匿名アクセスに対応していません。

    ホーム画面で **NETWORK** をタップします。

    ![cx file explorer home page](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_home.png){class="glboxshadow" width="380"}

    **New Location** をタップします。

    ![Cx File Explorer での新しい場所の追加](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_new_location.png){class="glboxshadow" width="380"}

    **WebDAV** をタップします。

    ![Cx File Explorer での WebDAV サービスの選択](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/samba_client/cx_file_explorer_remote.png){class="glboxshadow" width="380"}

    **Host**、**Port**、**Username**、**Password** を入力します。

    ![Cx File Explorer の WebDAV 接続設定](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/cx_file_explorer_webdav.png){class="glboxshadow" width="380"}

=== "iOS"

    WebDAV に対応した iOS アプリは多数あります。ここでは [Documents](https://apps.apple.com/us/app/documents-file-reader-browser/id364901807){target="_blank"} を例に説明します。

    右下のプラスボタンをタップします。

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_1.png){class="glboxshadow" width="380"}

    **Add Connection** をタップします。

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_2.png){class="glboxshadow" width="380"}

    **WebDAV Server** をタップします。

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_3.png){class="glboxshadow" width="380"}

    **Title** に接続名、**URL** にアクセスリンク、**Login** と **Password** にファイル共有用のユーザー名とパスワードを入力します。

    **Done** をタップして接続を保存します。

    ![documents WebDAV](https://static.gl-inet.com/docs/router/en/4/interface_guide/network_storage/webdav_client/documents_4_webdav.png){class="glboxshadow" width="380"}

## モバイルアプリを使う {#using-mobile-app}

Web 管理パネルでは共有フォルダーを設定できますが、ファイルの管理はできません。ローカルネットワーク経由でルーターに接続している場合は、[モバイルアプリ](https://www.gl-inet.com/app/#download-app-glinet){target="_blank"}でファイルを管理できます。

- アプリから**ローカルネットワーク**経由でルーターに接続すると、ストレージデバイスとその容量を確認でき、ファイルの読み書きができます。

- アプリから**クラウド**経由でルーターに接続すると、ストレージデバイスとその容量を確認できますが、ファイルの読み書きはできません。

---

関連記事：

- [macOS で Samba 共有に書き込めない](../faq/macos_cannot_write_samba.md)
- [WinSCPを使って共有ファイルにアクセスする](../tutorials/winscp_share_file.md)

ご不明な点がある場合は、[コミュニティフォーラム](https://forum.gl-inet.com){target="_blank"} または [お問い合わせ](https://www.gl-inet.com/contacts/){target="_blank"} をご利用ください。
