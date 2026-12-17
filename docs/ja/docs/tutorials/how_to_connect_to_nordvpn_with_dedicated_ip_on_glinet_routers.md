# GL.iNetルーターでNordVPNのDedicated IPに接続する方法 {#how-to-connect-to-nordvpn-with-a-dedicated-ip-on-glinet-routers}

この記事では、GL.iNet ルーターで NordVPN の Dedicated IP を使った接続を設定する方法を説明します。

以下では Slate AX (GL-AXT1800) を例に説明します。ファームウェアのバージョンによって、メニューが若干異なる場合があります。

1. Nord アカウントにログインし、Dedicated IP の詳細を確認します。

    以下の例では、割り当てられた IP アドレスは **193.32.211.142**、サーバーは **United Kingdom 1625** です。

    ![nordvpn dedicated ip info](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/dedicated_ip_info.png){class="glboxshadow"}

2. [https://nordvpn.com/ovpn/](https://nordvpn.com/ovpn/){target="_blank"} にアクセスし、**United Kingdom 1625** の設定ファイルを探します。UDP または TCP の設定ファイルをダウンロードします。

    ![download nordvpn dedicated ip info](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/download_dedicated_ip_config.png){class="glboxshadow"}

3. Nord アカウントのページに戻り、**Manual Setup** に移動して **Set up NordVPN Manually** をクリックし、**サービス認証情報**を取得します。

    ![nordvpn manual setup](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/nordvpn_manual_setup.png){class="glboxshadow"}

    サービス認証情報は次のように表示されます。

    ![nordvpn manual setup service credential](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/nordvpn_manual_setup_service_credential.png){class="glboxshadow"}

4. ルーターの Web 管理パネルにログインします。**VPN** -> **VPN Client Profile** に移動し、右上の **OpenVPN** タブを選択します。ファームウェア v4.8 以前の場合は、**VPN** -> **OpenVPN Client** に移動します。次に、**Add Manually** をクリックします。

    ![add manually](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/add_manually.png){class="glboxshadow"}

5. 左側のサイドバーにグループが自動的に作成されます。必要に応じて、グループにわかりやすい名前を付けてから、チェックマークをクリックします。

    手順 2 でダウンロードした設定ファイルをアップロードし、手順 3 で取得したサービス認証情報を入力して、**Apply** をクリックします。

    ![upload config](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/upload_config_to_router.png){class="glboxshadow"}

6. 右側の三点アイコンをクリックし、**Start** をクリックして接続を開始します。

    ![接続の開始](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/start_connection.png){class="glboxshadow"}

    **VPN Dashboard** に移動し、設定ファイルを選択して VPN ポリシーを設定してから接続することもできます。

7. ルーターが NordVPN に接続したら、ブラウザを開き、[whatismyipaddress.com](https://whatismyipaddress.com/){target="_blank"} などの IP アドレス確認サイトにアクセスします。現在の IP アドレスが NordVPN の Dedicated IP と一致すれば、VPN 接続は成功です。

    ![IP アドレスの確認](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/verify_ip_address.png){class="glboxshadow"}

---

ご不明な点がある場合は、[コミュニティフォーラム](https://forum.gl-inet.com){target="_blank"} または [お問い合わせ](https://www.gl-inet.com/contacts/){target="_blank"} をご利用ください。
