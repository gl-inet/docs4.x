# GL.iNet ルーターで WireGuard クライアントを設定する {#set-up-wireguard-client-on-glinet-routers}

このページは、ファームウェア v4.7 以降に適用されます。デバイスで別のファームウェアバージョンを使用している場合は、次の選択メニューから対応するガイドへ切り替えてください。

<div class="gl-link-select" data-label="ファームウェアバージョン" data-placeholder="ファームウェア v4.7 以降" markdown="1">

- [ファームウェアv4.6以前](wireguard_client_v4.6.md)

</div>

---

WireGuard® は、最先端の暗号技術を利用した、非常にシンプルで高速かつモダンな VPN です。IPsec の煩雑さを避けながら、IPsec よりも高速・簡潔・軽量で使いやすいことを目指しており、OpenVPN よりも大幅に高いパフォーマンスを期待できます。

GL.iNet ルーターで WireGuard クライアントを設定するには、以下の動画を見るか、下記の手順に従ってください。

<iframe width="560" height="315" src="https://www.youtube.com/embed/VIRcjB9k62A" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

---

Web管理パネルで**VPN** -> **VPN Client Profile**に移動し、右上の**WireGuard**タブを選択します。v4.7 / v4.8：**VPN** -> **WireGuard Client**

GL.iNet ルーターでは、以下の VPN プロバイダー向けに WireGuard の組み込みサポートを提供しています。有効な契約がある場合は、以下からVPNプロバイダーを選択すると手順を確認できます。

* [AzireVPN を設定する](#set-up-azirevpn)
* [Hide.me を設定する](#set-up-hideme)
* [IPVanish を設定する](#set-up-ipvanish)
* [Mullvad を設定する](#set-up-mullvad)
* [NordVPN を設定する](#set-up-nordvpn)
* [PIA (Private Internet Access) を設定する](#set-up-pia-private-internet-access)
* [PureVPN を設定する](#set-up-purevpn)
* [Surfshark を設定する](#set-up-surfshark)
* [Windscribe を設定する](#set-up-windscribe)
* [X-VPN を設定する](#set-up-x-vpn)

他の WireGuard サービスプロバイダーを契約している場合は、プロバイダーの Web サイトから設定ファイルをダウンロードし、ルーターにアップロードして VPN 接続を確立してください。

* [WireGuard クライアントを手動で設定する（その他のプロバイダー向け）](#set-up-wireguard-client-manually-for-other-providers)

## AzireVPN を設定する {#set-up-azirevpn}

[AzireVPN](https://www.azirevpn.com/aff/9x7wisg4){target="_blank"} は、WireGuard のような安全でモダンかつ堅牢なトンネルを提供する、プライバシー重視の VPN サービスです。

Web 管理パネルまたはモバイルアプリを使って、GL.iNet ルーターで AzireVPN を設定する方法は以下の動画でも確認できます。

<iframe width="560" height="315" src="https://www.youtube.com/embed/Ra93wlDIekA" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

または、以下の手順で Web 管理パネルから AzireVPN を設定できます。

Web管理パネルで**VPN** -> **VPN Client Profile**に移動し、右上の**WireGuard**タブを選択します。次に**AzireVPN**をクリックします。

1. AzireVPN にログインする際の **Username** と **Password** を入力し、**Save and Continue** をクリックします。各サーバー用の設定ファイルが生成されます。

    ![azirevpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn1.png){class="glboxshadow"}

2. 接続を開始します。

    接続先サーバーの横の三点アイコンをクリックし、**Start**を選択して接続します。

    ![azirevpn start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn2-1.png){class="glboxshadow"}

    接続されると、設定ファイルの横に緑色の点が表示されます。

    ![azirevpn connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn2-2.png){class="glboxshadow"}

    接続の詳細は **VPN Dashboard** でも確認できます。

3. サーバー一覧を更新します。

    **Update Servers** をクリックすると、最新の利用可能サーバー一覧を取得でき、サーバーメンテナンスや停止による接続失敗を避けやすくなります。

    ![azirevpn update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn3.png){class="glboxshadow"}

4. 契約を更新します。

    **Go Renew** をクリックすると、契約更新のために公式サイトへリダイレクトされます。

    ![azirevpn go renew](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn4.png){class="glboxshadow"}

5. 構成の削除

    右側の歯車アイコンをクリックし、**Delete Configurations**を選択します。削除する構成ファイルを個別に、またはすべて選択し、**Delete**をクリックします。

    ![azirevpn delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn5.png){class="glboxshadow"}

6. 認証情報の変更

    右側の歯車アイコンをクリックし、**Modify Authentication Information**を選択します。ここでログイン情報を変更できます。

    ![azirevpn edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn6.png){class="glboxshadow"}

7. ログアウト

    右側の歯車アイコンをクリックし、**Logout**を選択します。これでAzireVPNアカウントからログアウトします。

    ![azirevpn logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn7.png){class="glboxshadow"}

## Hide.me を設定する {#set-up-hideme}

[公式サイト](https://hide.me/en/){target="_blank"}

Web管理パネルで**VPN** -> **VPN Client Profile**に移動し、右上の**WireGuard**タブを選択します。次に**Hide.me**をクリックします。

1. Hide.me にログインする際の **Username** と **Password** を入力し、**Save and Continue** をクリックします。各サーバー用の設定ファイルが生成されます。

    ![hideme login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme1.png){class="glboxshadow"}

2. 接続を開始します。

    接続先サーバーの横の三点アイコンをクリックし、**Start**を選択して接続します。

    ![hideme start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme2-1.png){class="glboxshadow"}

    接続されると、設定ファイルの横に緑色の点が表示されます。

    ![hideme connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme2-2.png){class="glboxshadow"}

    接続の詳細は **VPN Dashboard** でも確認できます。

3. サーバー一覧を更新します。

    **Update Servers** をクリックすると、最新の利用可能サーバー一覧を取得でき、サーバーメンテナンスや停止による接続失敗を避けやすくなります。

    ![hideme update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme3.png){class="glboxshadow"}

4. 構成の削除

    右側の歯車アイコンをクリックし、**Delete Configurations**を選択します。削除する構成ファイルを個別に、またはすべて選択し、**Delete**をクリックします。

    ![hide.me delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme4.png){class="glboxshadow"}

5. 認証情報の変更

    右側の歯車アイコンをクリックし、**Modify Authentication Information**を選択します。ここでログイン情報を変更できます。

    ![hideme edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme5.png){class="glboxshadow"}

6. ログアウト

    右側の歯車アイコンをクリックし、**Logout**を選択します。これでHide.meアカウントからログアウトします。

    ![hide.me logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme6.png){class="glboxshadow"}

## IPVanish を設定する {#set-up-ipvanish}

[公式サイト](https://affiliate.ipvanish.com/aff_c?offer_id=1&aff_id=3073){target="_blank"}

Web管理パネルで**VPN** -> **VPN Client Profile**に移動し、右上の**WireGuard**タブを選択します。次に**IPVanish**をクリックします。

1. IPVanish にログインする際の **Username** と **Password** を入力し、**Save and Continue** をクリックします。各サーバー用の設定ファイルが生成されます。

    ![ipvanish login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish1.png){class="glboxshadow"}

2. サーバーを選択します。

    接続したいサーバーを選び、**Apply** をクリックします。

    ![ipvanish select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish2.png){class="glboxshadow"}

3. 接続を開始します。

    接続先サーバーの横の三点アイコンをクリックし、**Start**を選択して接続します。

    ![ipvanish start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish3-1.png){class="glboxshadow"}

    接続されると、設定ファイルの横に緑色の点が表示されます。

    ![ipvanish connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish3-2.png){class="glboxshadow"}

    接続の詳細は **VPN Dashboard** でも確認できます。

4. サーバー一覧を更新します。

    **Update Servers** をクリックすると、最新の利用可能サーバー一覧を取得でき、サーバーメンテナンスや停止による接続失敗を避けやすくなります。

    ![ipvanish update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish4.png){class="glboxshadow"}

5. 構成の削除

    右側の歯車アイコンをクリックし、**Delete Configurations**を選択します。削除する構成ファイルを個別に、またはすべて選択し、**Delete**をクリックします。

    ![ipvanish delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish5.png){class="glboxshadow"}

6. 認証情報の変更

    右側の歯車アイコンをクリックし、**Modify Authentication Information**を選択します。ここでログイン情報を変更できます。

    ![ipvanish edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish6.png){class="glboxshadow"}

7. ログアウト

    右側の歯車アイコンをクリックし、**Logout**を選択します。これでIPVanishアカウントからログアウトします。

    ![ipvanish logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish7.png){class="glboxshadow"}

## Mullvad を設定する {#set-up-mullvad}

[Mullvad](https://mullvad.net/){target="_blank"} は、オンラインでの行動、個人情報、位置情報のプライバシー保護を支援する VPN サービスです。

Web管理パネルで**VPN** -> **VPN Client Profile**に移動し、右上の**WireGuard**タブを選択します。次に**Mullvad**をクリックします。

1. Mullvad の **Account**（16 桁の数字）を入力し、**Save and Continue** をクリックします。各サーバー用の設定ファイルが生成されます。

    ![mullvad login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad1.png){class="glboxshadow"}

2. サーバーを選択します。

    接続したいサーバーを選び、**Apply** をクリックします。

    ![mullvad select server](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad2.png){class="glboxshadow"}

3. 接続を開始します。

    接続先サーバーの横の三点アイコンをクリックし、**Start**を選択して接続します。

    ![mullvad start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad3-1.png){class="glboxshadow"}

    接続されると、設定ファイルの横に緑色の点が表示されます。

    ![mullvad connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad3-2.png){class="glboxshadow"}

    接続の詳細は **VPN Dashboard** でも確認できます。

4. サーバー一覧を更新します。

    **Update Servers** をクリックすると、最新の利用可能サーバー一覧を取得でき、サーバーメンテナンスや停止による接続失敗を避けやすくなります。

    ![mullvad update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad4.png){class="glboxshadow"}

5. 契約を更新します。

    **Go Renew** をクリックすると、契約更新のために公式サイトへリダイレクトされます。

    ![mullvad go renew](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad5.png){class="glboxshadow"}

6. 構成の削除

    右側の歯車アイコンをクリックし、**Delete Configurations**を選択します。削除する構成ファイルを個別に、またはすべて選択し、**Delete**をクリックします。

    ![mullvad delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad6.png){class="glboxshadow"}

7. 認証情報の変更

    右側の歯車アイコンをクリックし、**Modify Authentication Information**を選択します。ここでログイン情報を変更できます。

    ![mullvad edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad7.png){class="glboxshadow"}

8. ログアウト

    右側の歯車アイコンをクリックし、**Logout**を選択します。これでMullvadアカウントからログアウトします。

    ![mullvad logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad8.png){class="glboxshadow"}

## NordVPN を設定する {#set-up-nordvpn}

[NordVPN](https://go.nordvpn.net/aff_c?offer_id=15&amp;aff_id=12016&amp;url_id=902){target="_blank"} は、速度とセキュリティを兼ね備えたオンライン VPN サービスです。

1. [こちら](https://my.nordaccount.com/){target="_blank"} をクリックして、NordVPN の Web アカウントにログインします。

    ![nordvpn](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn_login.png){class="glboxshadow"}

    Nord Dashboard にログインしたら、左側メニューで **NordVPN** をクリックし、**Access Token** セクションを見つけて **Get Access token** をクリックします。

    ![nordvpn token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token1.png){class="glboxshadow"}

    次のページで **Generate new token** をクリックします。

    ![nordvpn token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token2.png){class="glboxshadow"}

    ポップアップウィンドウでトークンの有効期限を選択し、**Generate token** をクリックします。

    ![nordvpn token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token3.png){class="glboxshadow"}

    するとアクセストークンが表示されます。後で使うためにコピーしてください。

    **注**: アクセストークンは 1 回しか表示されません。この時点で必ずコピーして使用してください。このウィンドウを閉じると、トークンは再表示されません。保存しなかった場合は、新しいトークンを再生成する必要があります。

    ![nordvpn token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token4.png){class="glboxshadow"}

2. Web管理パネルで**VPN** -> **VPN Client Profile**に移動し、右上の**WireGuard**タブを選択します。次に**NordVPN**をクリックします。

    **Token** を入力して **Save and Continue** をクリックします。各サーバー用の設定ファイルが生成されます。

    ![nordvpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn1.png){class="glboxshadow"}

3. サーバーを選択します。

    接続したいサーバーを選び、**Apply** をクリックします。

    ![nordvpn select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn2.png){class="glboxshadow"}

4. 接続を開始します。

    接続先サーバーの横の三点アイコンをクリックし、**Start**を選択して接続します。

    ![nordvpn start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn3-1.png){class="glboxshadow"}

    接続されると、設定ファイルの横に緑色の点が表示されます。

    ![nordvpn connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn3-2.png){class="glboxshadow"}

    接続の詳細は **VPN Dashboard** でも確認できます。

5. サーバー一覧を更新します。

    **Update Servers** をクリックすると、最新の利用可能サーバー一覧を取得でき、サーバーメンテナンスや停止による接続失敗を避けやすくなります。

    ![nordvpn update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn4.png){class="glboxshadow"}

6. 構成の削除

    右側の歯車アイコンをクリックし、**Delete Configurations**を選択します。削除する構成ファイルを個別に、またはすべて選択し、**Delete**をクリックします。

    ![nordvpn delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn5.png){class="glboxshadow"}

7. 認証情報の変更

    右側の歯車アイコンをクリックし、**Modify Authentication Information**を選択します。ここでNordVPNトークンを更新できます。

    ![nordvpn edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn6.png){class="glboxshadow"}

8. ログアウト

    右側の歯車アイコンをクリックし、**Logout**を選択します。これでNordVPNアカウントからログアウトします。

    ![nordvpn logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn7.png){class="glboxshadow"}

## PIA (Private Internet Access) を設定する {#set-up-pia-private-internet-access}

[公式サイト](https://privateinternetaccess.com/offer/GLiNET_71dx4t8bl){target="_blank"}

Web管理パネルで**VPN** -> **VPN Client Profile**に移動し、右上の**WireGuard**タブを選択します。次に**PIA**をクリックします。

1. PIA にログインする際の **Username** と **Password** を入力し、**Save and Continue** をクリックします。各サーバー用の設定ファイルが生成されます。

    ![pia login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia1.png){class="glboxshadow"}

2. サーバーを選択します。

    接続したいサーバーを選び、**Apply** をクリックします。

    ![pia select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia2.png){class="glboxshadow"}

3. 接続を開始します。

    接続先サーバーの横の三点アイコンをクリックし、**Start**を選択して接続します。

    ![pia start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia3-1.png){class="glboxshadow"}

    接続されると、設定ファイルの横に緑色の点が表示されます。

    ![pia connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia3-2.png){class="glboxshadow"}

    接続の詳細は **VPN Dashboard** でも確認できます。

4. サーバー一覧を更新します。

    **Update Servers** をクリックすると、最新の利用可能サーバー一覧を取得でき、サーバーメンテナンスや停止による接続失敗を避けやすくなります。

    ![pia update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia4.png){class="glboxshadow"}

5. 構成の削除

    右側の歯車アイコンをクリックし、**Delete Configurations**を選択します。削除する構成ファイルを個別に、またはすべて選択し、**Delete**をクリックします。

    ![pia delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia5.png){class="glboxshadow"}

6. 認証情報の変更

    右側の歯車アイコンをクリックし、**Modify Authentication Information**を選択します。ここでログイン情報を変更できます。

    ![pia edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia6.png){class="glboxshadow"}

7. ログアウト

    右側の歯車アイコンをクリックし、**Logout**を選択します。これでPIAアカウントからログアウトします。

    ![pia logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia7.png){class="glboxshadow"}

## PureVPN を設定する {#set-up-purevpn}

[公式サイト](https://billing.purevpn.com/aff.php?aff=35535){target="_blank"}

[PureVPN 15 日間無料トライアル](https://purevpn.com/refer-a-friend-v2?referrer=bEZTci9KcmtQSTFPbXlPak03NWtENWZaL1BHNENlR0JOMzV6RURhWFhSOD0=){target="_blank"}

1. [こちら](https://www.purevpn.com/){target="_blank"} をクリックして、PureVPN のダッシュボードにログインします。

    ![purevpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn_login.png){class="glboxshadow"}

    ログイン後、左側メニューの **Subscriptions** をクリックし、画面下部に表示される **credentials** を確認します。ユーザー名とパスワードを後で使用するためにコピーしてください。

    ![purevpn credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn_credentials.png){class="glboxshadow"}

2. Web管理パネルで**VPN** -> **VPN Client Profile**に移動し、右上の**WireGuard**タブを選択します。次に**PureVPN**をクリックします。

    コピーした **Username** と **Password** を入力し、**Save and Continue** をクリックします。

    ![purevpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn1.png){class="glboxshadow"}

    利用可能な設定ファイルがすべて生成されます。

    ![purevpn config files](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn2.png){class="glboxshadow"}

3. 接続を開始します。

    接続先サーバーの横の三点アイコンをクリックし、**Start**を選択して接続します。

    ![purevpn start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn3-1.png){class="glboxshadow"}

    接続されると、設定ファイルの横に緑色の点が表示されます。

    ![purevpn connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn3-2.png){class="glboxshadow"}

    接続の詳細は **VPN Dashboard** でも確認できます。

4. サーバー一覧を更新します。

    **Update Servers** をクリックすると、最新の利用可能サーバー一覧を取得でき、サーバーメンテナンスや停止による接続失敗を避けやすくなります。

    ![purevpn update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn4.png){class="glboxshadow"}

5. 構成の削除

    右側の歯車アイコンをクリックし、**Delete Configurations**を選択します。削除する構成ファイルを個別に、またはすべて選択し、**Delete**をクリックします。

    ![purevpn delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn5.png){class="glboxshadow"}

6. 認証情報の変更

    右側の歯車アイコンをクリックし、**Modify Authentication Information**を選択します。ここでログイン情報を変更できます。

    ![purevpn edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn6.png){class="glboxshadow"}

7. ログアウト

    右側の歯車アイコンをクリックし、**Logout**を選択します。これでPureVPNアカウントからログアウトします。

    ![purevpn logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn7.png){class="glboxshadow"}

## Surfshark を設定する {#set-up-surfshark}

[公式サイト](https://get.surfshark.net/aff_c?offer_id=926&aff_id=1400){target="_blank"}

Web管理パネルで**VPN** -> **VPN Client Profile**に移動し、右上の**WireGuard**タブを選択します。次に**Surfshark**をクリックします。

1. Surfshark にログインする際の **Username** と **Password** を入力し、**Save and Continue** をクリックします。各サーバー用の設定ファイルが生成されます。

    ![surfshark login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark1.png){class="glboxshadow"}

2. サーバーを選択します。

    接続したいサーバーを選び、**Apply** をクリックします。

    ![surfshark select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark2.png){class="glboxshadow"}

3. 接続を開始します。

    接続先サーバーの横の三点アイコンをクリックし、**Start**を選択して接続します。

    ![surfshark start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark3-1.png){class="glboxshadow"}

    接続されると、設定ファイルの横に緑色の点が表示されます。

    ![surfshark connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark3-2.png){class="glboxshadow"}

    接続の詳細は **VPN Dashboard** でも確認できます。

4. サーバー一覧を更新します。

    **Update Servers** をクリックすると、最新の利用可能サーバー一覧を取得でき、サーバーメンテナンスや停止による接続失敗を避けやすくなります。

    ![surfshark update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark4.png){class="glboxshadow"}

5. 公開鍵を更新します。

    VPNサーバーに接続できない場合は、**Refresh**をクリックして公開鍵を更新してください。

    ![surfshark refresh](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark5.png){class="glboxshadow"}

6. 構成の削除

    右側の歯車アイコンをクリックし、**Delete Configurations**を選択します。削除する構成ファイルを個別に、またはすべて選択し、**Delete**をクリックします。

    ![surfshark delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark6.png){class="glboxshadow"}

7. 認証情報の変更

    右側の歯車アイコンをクリックし、**Modify Authentication Information**を選択します。ここでログイン情報を変更できます。

    ![surfshark edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark7.png){class="glboxshadow"}

8. ログアウト

    右側の歯車アイコンをクリックし、**Logout**を選択します。これでSurfsharkアカウントからログアウトします。

    ![surfshark logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark8.png){class="glboxshadow"}

## Windscribe を設定する {#set-up-windscribe}

[公式サイト](https://windscribe.com/yo/1u2h9ndl){target="_blank"}

Web管理パネルで**VPN** -> **VPN Client Profile**に移動し、右上の**WireGuard**タブを選択します。次に**Windscribe**をクリックします。

1. Windscribe にログインする際の **Username** と **Password** を入力し、**Save and Continue** をクリックします。各サーバー用の設定ファイルが生成されます。

    ![windscribe login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe1.png){class="glboxshadow"}

2. サーバーを選択します。

    接続したいサーバーを選び、**Apply** をクリックします。

    ![windscribe select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe2-1.png){class="glboxshadow"}

    すると、選択したサーバーに対応する設定ファイル一覧が表示されます。

    ![windscribe config files](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe2-2.png){class="glboxshadow"}

3. 接続を開始します。

    接続先サーバーの横の三点アイコンをクリックし、**Start**を選択して接続します。

    ![windscribe start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe3-1.png){class="glboxshadow"}

    接続されると、設定ファイルの横に緑色の点が表示されます。

    ![windscribe connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe3-2.png){class="glboxshadow"}

    接続の詳細は **VPN Dashboard** でも確認できます。

4. サーバー一覧を更新します。

    **Update Servers** をクリックすると、最新の利用可能サーバー一覧を取得でき、サーバーメンテナンスや停止による接続失敗を避けやすくなります。

    ![windscribe update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe4.png){class="glboxshadow"}

5. 公開鍵を更新します。

    VPNサーバーに接続できない場合は、**Refresh**をクリックして公開鍵を更新してください。

    ![windscribe refresh](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe5.png){class="glboxshadow"}

6. 構成の削除

    右側の歯車アイコンをクリックし、**Delete Configurations**を選択します。削除する構成ファイルを個別に、またはすべて選択し、**Delete**をクリックします。

    ![windscribe delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe6.png){class="glboxshadow"}

7. 認証情報の変更

    右側の歯車アイコンをクリックし、**Modify Authentication Information**を選択します。ここでログイン情報を変更できます。

    ![windscribe edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe7.png){class="glboxshadow"}

8. ログアウト

    右側の歯車アイコンをクリックし、**Logout**を選択します。これでWindscribeアカウントからログアウトします。

    ![windscribe logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe8.png){class="glboxshadow"}

## X-VPN を設定する {#set-up-x-vpn}

[公式サイト](https://xvpn.io/){target="_blank"}

**注意**: X-VPN はファームウェア v4.11 以降の GL.iNet ルーターに統合されています。

1. まず、公式サイトで X-VPN トークンを取得します。

    [こちら](https://xvpn.io/login){target="_blank"}をクリックして、X-VPN の Web アカウントにログインします。

    ![xvpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn1.png){class="glboxshadow"}

    ログイン後、左メニューの **Settings** をクリックします。**Login Token** を探し、**Generate** をクリックします。

    ![xvpn settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn2.png){class="glboxshadow"}

    ページで 15 分間有効なトークンが生成されます。後で使用するため、トークンをコピーします。

    ![xvpn generate token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn3.png){class="glboxshadow"}

2. Web管理パネルで**VPN** -> **VPN Client Profile**に移動し、右上の**WireGuard**タブを選択します。次に**X-VPN**をクリックします。

    ![xvpn enter token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn4.png){class="glboxshadow"}

    トークンを入力し、**Save and Continue** をクリックします。

    ![xvpn enter token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn5.png){class="glboxshadow"}

3. 接続したいサーバーを選択し、**Apply** をクリックします。

    ![xvpn select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn6.png){class="glboxshadow"}

    選択したサーバーに対応する設定ファイルの一覧が表示されます。

    ![xvpn config files](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn7.png){class="glboxshadow"}

4. 接続を開始します。

    接続先サーバーの横の三点アイコンをクリックし、**Start**を選択して接続します。

    ![xvpn start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn8.png){class="glboxshadow"}

    接続されると、設定ファイルの横に緑色の点が表示されます。

    ![xvpn connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn9.png){class="glboxshadow"}

    **VPN Dashboard** では、VPN 接続の詳細確認、VPN トンネルやポリシーの作成と管理もできます。

5. サーバー一覧を更新します。

    **Update Servers** をクリックすると、利用可能な最新のサーバーリストを取得し、サーバーメンテナンスや停止による接続失敗を避けられます。

    ![xvpn update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn10.png){class="glboxshadow"}

6. 契約を更新します。

    **Go Renew** をクリックすると、サブスクリプション更新のため公式サイトに移動します。

    ![xvpn renew](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn11.png){class="glboxshadow"}

7. 設定を削除します。

    右側の歯車アイコンをクリックし、**Delete Configurations** を選択すると、特定またはすべての設定ファイルを一括で削除できます。

    ![xvpn delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn12.png){class="glboxshadow"}

8. 認証情報を変更します。

    右側の歯車アイコンをクリックし、**Modify Authentication Information** を選択すると、必要に応じてログイントークンを編集できます。

    ![xvpn edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn13.png){class="glboxshadow"}

    ![xvpn edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn14.png){class="glboxshadow" width="600"}

9. ログアウトします。

    右側の歯車アイコンをクリックし、必要に応じて **Logout** を選択してサインアウトします。ルーターに保存されているアカウント認証情報、関連する公開鍵、秘密鍵、設定ファイルが削除されます。慎重に操作してください。

    ![xvpn logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn15.png){class="glboxshadow"}

## WireGuard クライアントを手動で設定する（その他のプロバイダー向け） {#set-up-wireguard-client-manually-for-other-providers}

他の WireGuard サービスプロバイダーを契約している場合は、プロバイダーの Web サイトから設定ファイルをダウンロードし、以下の手順で WireGuard Client を設定してください。設定ファイルのダウンロード方法が分からない場合は、[このガイド](../tutorials/how_to_get_configuration_files_from_wireguard_service_providers.md) を参照するか、プロバイダーのサポートへお問い合わせください。

Web管理パネルで**VPN** -> **VPN Client Profile**に移動し、右上の**WireGuard**タブを選択します。v4.7 / v4.8：**VPN** -> **WireGuard Client**

1. **Add Manually** をクリックします。

    ![add manually](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/add_manually.png){class="glboxshadow"}

2. 左側のサイドバーにグループが作成されます。

    ![add a new group](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/create_a_group.png){class="glboxshadow"}

3. グループに分かりやすい名前（例: azirevpn）を設定します。その後、設定ファイル（対応形式: zip、tar、gz、conf、txt）をアップロードするか、設定内容を手動で追加します。

    ![set the new group name](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/set_a_name.png){class="glboxshadow"}

    1. **Upload a configuration file**

        アップロードエリアをクリックして WireGuard 設定ファイルをアップロードし、**Apply** をクリックします。

        ![upload profile](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/upload_configuration_file.png){class="glboxshadow"}

        ![after upload profile](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/upload_configuration_file_apply.png){class="glboxshadow"}

    2. **Manually add configuration**

        アップロードエリア下部にある **Manually Add Configuration** をクリックします。

        ![add wireguard by text](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/manually_add_configuration.png){class="glboxshadow"}

        分かりやすい名前を付けて、設定内容をテキストボックスへ貼り付けます。その後 **Apply** をクリックします。

        ![add wireguard by text](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/text_mode.png){class="glboxshadow"}
        <small>(Text Mode)</small>

        各項目を確認したい場合は Item mode に切り替えて設定内容を確認できます。その後 **Apply** をクリックします。

        ![add wireguard by item mode](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/item_mode.png){class="glboxshadow"}
        <small>(Item Mode)</small>

4. 右側の三点アイコンをクリックして接続を開始します。

    ![start the profile](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/start_edit_delete.png){class="glboxshadow"}

    接続されると、設定ファイルの横に緑色の点が表示されます。

    接続の詳細は **VPN Dashboard** でも確認できます。

## モバイルアプリで WireGuard クライアントを設定する {#set-up-wireguard-client-via-mobile-app}

[モバイルアプリ](https://www.gl-inet.com/app/#download-app-glinet) から WireGuard クライアントを設定することもできます。

モバイルアプリには、AzireVPN、Mullvad VPN、OVPN、StrongVPN、PIA VPN など、一部の WireGuard サービスプロバイダーが統合されています。契約している WireGuard サービスのログイン認証情報を入力するだけで簡単に設定できます。

アプリをインストールし、画面の案内に従って必要な設定を行ってください。

## GL.iNet ルーターで WireGuard サーバーを設定する {#set-up-wireguard-server-on-glinet-router}

サードパーティーの VPN サービスを契約したくない場合は、GL.iNet ルーターを 2 台用意し、1 台を WireGuard サーバー、もう 1 台を WireGuard クライアントとして設定することもできます。

これは特に、自宅ネットワークの ISP がパブリック IP を提供しており、外出先から VPN 経由で自宅ネットワークへ安全に接続して、内部リソースへアクセスしたい場合に適しています。商用 VPN サービスを継続契約する費用や手間を省けます。

WireGuard サーバーの設定については、[こちら](wireguard_server.md) を参照してください。

---

WireGuard® は Jason A.Donenfeld の登録商標です。

---

ご不明な点がある場合は、[コミュニティフォーラム](https://forum.gl-inet.com){target="_blank"} または [お問い合わせ](https://www.gl-inet.com/contacts/){target="_blank"} をご利用ください。
