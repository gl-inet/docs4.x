# GL.iNetルーターでOpenVPNサーバーを設定する方法 {#how-to-set-up-openvpn-server-on-glinet-routers}

このチュートリアルでは、GL.iNetルーターでOpenVPNサーバーを設定する方法を紹介します。VPNサーバーを使うと、自宅やオフィスのネットワークへ安全にリモート接続できます。GL.iNetルーターなら、数分でOpenVPNサーバーを設定できます。

!!! note "開始前に、以下の要件を満たしていることを確認してください"

    - **パブリックIPアドレス**

        OpenVPNサーバーを設定するには、パブリックIPアドレスが必要です。所有しているか確認するには、[こちらのリンク](how_to_check_if_isp_assigns_you_a_public_ip_address.md)を参照してください。

    - **ポートフォワーディング**

        GL.iNetルーターが上位ルーターの配下に接続されている場合は、[上位ルーターでポートフォワーディングを設定](how_to_set_up_port_forwarding.md)してください。

## 1. ルーターにログインする {#1-log-in-to-your-router}

Webブラウザを開き、ルーターのWeb管理パネル（デフォルトIP: 192.168.8.1）にアクセスします。管理者パスワードでログインしてください。

![log in](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/router-login.png){class="glboxshadow"}

## 2. Dynamic DNSを有効にする（任意） {#2-enable-dynamic-dns-optional}

通常、OpenVPNサーバーの設定には、他のデバイスがVPNサーバーへアクセスするための固定された接続先となる**固定パブリックIPアドレス**が必要です。

ただし、固定パブリックIPアドレスがなく、代わりに動的IPアドレスを使用している場合は、GL.iNetルーターで**Dynamic DNS (DDNS)** を有効にする必要があることがあります。これにより、パブリックIPアドレスが変動してもOpenVPNサーバーへの接続を維持できます。

以下の手順でDynamic DNSを有効にしてください。

1. ルーターのWeb管理パネルで、**APPLICATIONS** -> **Dynamic DNS** に移動します。

2. **Enable DDNS** をオンにし、**Terms of Service & Privacy Policy** を確認して同意したうえで、**Apply** をクリックします。

    ![apply](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/dynamic-dns-click-apply.png){class="glboxshadow" width=600}

## 3. 設定ファイルをダウンロードする {#3-download-configuration-file}

1. ルーターのWeb管理パネルで、**VPN** -> **OpenVPN Server** に移動します。

2. **Generate Configuration** をクリックします。

3. デフォルト設定のまま、**Export Client Configuration** をクリックします。

    ![click export](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/click-export-client-configuration.png){class="glboxshadow"}

4. ポップアップウィンドウで、事前に**Dynamic DNS**を設定している場合は、**Use DDNS Domain** をオンにします。

5. **Download** をクリックし、ファイルを保存します。

6. **OpenVPN Server** ページ上部の **Start** をクリックします。

    ![click start](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/openvpn-server-click-start.png){class="glboxshadow"}

??? "（任意）VPNサーバーのローカルネットワークにアクセスするには、以下の設定を有効にしてください:"

    **ファームウェア v4.7 以前**:

    1. 左側のサイドバーで **VPN** -> **VPN Dashboard** をクリックします。

    2. Optionsアイコンをクリックします。

    3. **Remote Access LAN** をオンにします。

    4. **Apply** をクリックします。

        ![remote access lan](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/toggle-enable-remote-access-lan.png){class="glboxshadow"}

    **ファームウェア v4.8 以降**:

    1. 左側のサイドバーで **VPN** -> **OpenVPN Server** をクリックします。

    2. 右上の **Options** をクリックします。

    3. **Allow Remote Access to the LAN Subnet** をオンにします。

    4. **Apply** をクリックします。

        ![remote access lan](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/enable-remote-access-lan-4.9.png){class="glboxshadow"}

## 4. OpenVPNサーバーに接続する {#4-connect-to-openvpn-server}

OpenVPNサーバーに接続するには、OpenVPNクライアントが必要です。以下のいずれかの方法で設定できます。

??? "方法1: サードパーティ製OpenVPNクライアントアプリを使う（OpenVPNクライアントを設定できる追加のルーターがない場合はこちらを使用）"

    このチュートリアルでは、OpenVPN Inc が提供する公式アプリ **OpenVPN Connect** を例として使用します。

    1. 別のデバイスで別のWi-Fiネットワークに接続します（モバイルデバイスを使用している場合はモバイル通信でも構いません）。

    2. 先ほどダウンロードした設定ファイルを、そのデバイスに送信し（例: メール）、ダウンロードします。

    3. 使用するOS向けの **OpenVPN Connect** をダウンロードします。

        * [Windows](https://openvpn.net/client/)
        * [Mac](https://openvpn.net/client/)
        * [Android](https://play.google.com/store/apps/details?id=net.openvpn.openvpn&hl=en&gl=US&pli=1)
        * [iOS](https://apps.apple.com/us/app/openvpn-connect-openvpn-app/id590379981)
        * [Linux](https://openvpn.net/client/)

    4. アプリで利用規約を読み、**Agree** を選択します。

    5. **Upload File** を選択します。

        ![upload file](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/tap-upload-file.png){class="glboxshadow"}

    6. **Browse** を選択し、先ほどダウンロードした設定ファイルを選択します。

    7. **OK** を選択します。

        ![tap ok](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/tap-ok.png){class="glboxshadow"}

    8. **Connect** -> **OK** -> **Allow** を選択します。

        VPNプロファイルの上部に "Connected" と表示されます。

        ![connected status](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/connected-status.png){class="glboxshadow"}

??? "方法2: OpenVPNクライアントを設定できるルーターを使う"

    OpenVPNクライアントの手動設定に対応した任意のルーターを使用できます。このチュートリアルでは、GL.iNetのトラベルルーター [Beryl AX (GL-MT3000)](../user_guide/gl-mt3000/index.md){target="_blank"} を例として使用します。

    1. Beryl AXをOpenVPNサーバーとは別のネットワーク（スマートフォンのテザリングや別のWi-Fiネットワークなど）に接続し、パソコンやモバイル端末をWi-FiまたはイーサネットでBeryl AXに接続します。

        ここではノートパソコンを使用します。

    2. ノートパソコンでブラウザーを開き、アドレスバーにBeryl AXのIPアドレス（例：192.168.8.1）を入力し、管理者パスワードでログインします。

    3. Web管理パネルで**VPN** -> **VPN Client Profile**に移動し、右上の**OpenVPN**タブを選択します。ファームウェアv4.8以前では、**VPN** -> **OpenVPN Client**に移動します。次に**Add Manually**をクリックします。

        ![click add manually](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/ovpnclient_upload1.png){class="glboxshadow"}

    4. グループ名を設定し、構成ファイルをアップロードします。

        ![select a file](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/ovpnclient_upload2.png){class="glboxshadow"}

        アップロードが完了したら、**Apply**をクリックします。

        ![apply](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/ovpnclient_upload3.png){class="glboxshadow"}

    5. 三点アイコンをクリックし、**Start**を選択して接続します。

        ![start client](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/ovpnclient_start.png){class="glboxshadow"}

        約1分待ちます。ステータス表示が緑色になれば、VPN接続は成功です。

        ![ovpnclient connected](https://static.gl-inet.com/docs/router/en/4/tutorials/build_your_own_openvpn_server/ovpnclient_connected.png){class="glboxshadow"}

## 5. VPN接続を確認する {#5-verify-vpn-connection}

Webブラウザを開き、自分のIPアドレスと所在地を検索します。表示された情報がインターネットサービスプロバイダーのIPと所在地ではなく、VPNサーバーのIPと所在地に一致していれば、VPN接続は成功しています。

---

ご不明な点がある場合は、[コミュニティフォーラム](https://forum.gl-inet.com){target="_blank"} または [お問い合わせ](https://www.gl-inet.com/contacts/){target="_blank"} をご利用ください。
