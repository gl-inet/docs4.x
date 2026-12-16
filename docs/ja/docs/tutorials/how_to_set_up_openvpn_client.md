# GL.iNetルーターでOpenVPNクライアントを設定する方法 {#how-to-set-up-openvpn-client-on-glinet-routers}

このチュートリアルでは、GL.iNetルーターでOpenVPNクライアントを設定する方法を紹介します。

この動画を見るか、以下の手順を参照してください。

<iframe width="560" height="315" src="https://www.youtube.com/embed/04sW3l6_rDM" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

---

開始前に、OpenVPNの手動設定に対応したVPNサービスプロバイダーとの契約が有効であることを確認してください。設定ファイルの入手方法がわからない場合は、[こちらの手順](../interface_guide/openvpn_client.md#get-configuration-files-from-openvpn-service-providers)を参照するか、プロバイダーのサポート窓口にお問い合わせください。

以下は、ルーターのWeb管理パネルからOpenVPNクライアントを設定する手順です。

1. ルーターにログインします。

    Webブラウザを開き、ルーターのWeb管理パネル（デフォルトIP: 192.168.8.1）にアクセスします。管理者パスワードでログインしてください。

    ![log in](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/router-login.jpeg){class="glboxshadow"}

2. **VPN** -> **VPN Client Profile** に移動し、右上の **OpenVPN** タブを選択します。ファームウェア v4.8 以前の場合は、**VPN** -> **OpenVPN Client** に移動します。

    NordVPNを契約している場合は、**NordVPN** をクリックしてログインします。それ以外の場合は、**Add Manually** をクリックしてOpenVPNの設定ファイルをアップロードします。

    ![openvpn client initial](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/openvpn_client_initial.png){class="glboxshadow"}

    契約しているVPNサービスプロバイダーに応じて、以下の手順に従ってください。

    ??? "NordVPN"

        1. **NordVPN** をクリックします。

            ![nordvpn 1](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn1.png){class="glboxshadow"}

        2. サービス認証情報を入力し、**Save and Continue** をクリックします。

            注：NordVPNのWebサイトの NordVPN Dashboard で取得したサービス認証情報を使用してください。アカウントのメールアドレスとパスワードは使用しないでください。

            ![nordvpn 2](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn2.png){class="glboxshadow"}

        3. 接続先のVPNサーバーの所在地を選択し、**Apply** をクリックします。設定ファイルの一覧が表示されます。

            ![nordvpn 3](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn3.png){class="glboxshadow"}

        4. 接続先のVPNサーバーを選択し、右側の三点アイコンをクリックして **Start** を選択します。

            ![nordvpn 4](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn4.png){class="glboxshadow"}

    ??? "その他のOpenVPNサービスプロバイダー"

        1. **Add Manually** をクリックします。

            ![add manually 1](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual1.png){class="glboxshadow"}

        2. 左側のサイドバーにグループが自動的に作成されます。グループにわかりやすい名前を付け、チェックマークをクリックします。

            ![add manually 2](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual2.png){class="glboxshadow"}

        3. VPNサービスプロバイダーから提供された設定ファイルをダウンロードし、必要な場合は認証情報も取得していることを確認します。設定ファイルの入手方法がわからない場合は、[こちらの手順](../interface_guide/openvpn_client.md#get-configuration-files-from-openvpn-service-providers)を参照するか、プロバイダーのサポート窓口にお問い合わせください。

        4. ダウンロードした設定ファイルをアップロードします。必要に応じて認証情報を入力し、**Apply** をクリックします。

            ![add manually 3](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual3.png){class="glboxshadow"}

        5. 右側の三点アイコンをクリックし、**Start** をクリックして接続を開始します。

            ![add manually 4](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual4.png){class="glboxshadow"}

3. VPN接続を確認します。

    Webブラウザを開き、自分のIPアドレスと所在地を検索します。表示された情報がインターネットサービスプロバイダーのIPアドレスと所在地ではなく、VPNサーバーのIPアドレスと所在地に一致していれば、VPN接続は成功です。

---

ご不明な点がある場合は、[コミュニティフォーラム](https://forum.gl-inet.com){target="_blank"} または [お問い合わせ](https://www.gl-inet.com/contacts/){target="_blank"} をご利用ください。
