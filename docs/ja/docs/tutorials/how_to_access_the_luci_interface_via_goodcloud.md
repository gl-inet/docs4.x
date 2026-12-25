# GoodCloud経由でLuCIインターフェースにアクセスする方法 {#how-to-access-the-luci-interface-via-goodcloud}

GL.iNet [GoodCloud](https://www.goodcloud.xyz/){target="_blank"} は地理的な制限を超えて、ルーターを便利にリモート管理できるようにします。GoodCloud を使えば、ルーターの LuCI インターフェースにいつでもどこからでもアクセスでき、さまざまな設定を行ってネットワークを簡単に管理できます。

## 準備 {#preparation}

- ハードウェア機器: インターネット設定が完了し、正常に動作している GL.iNet ルーター
- ネットワーク環境: ルーターが接続されているネットワークが安定しており、正常にインターネットへアクセスできること
- デバイスのバインド: [GL.iNet ルーターを GoodCloud アカウントにバインド](../interface_guide/cloud.md#bind-devices-to-cloud)しておく必要があります。GoodCloud アカウントをお持ちでない場合は、[登録](https://www.goodcloud.xyz/){target="_blank"}してください。

**注意**: 続行する前に、ルーターにLuCIがインストールされていることを確認してください。未インストールの場合は、**SYSTEM** -> **Advanced Settings**からインストールしてください。

## アクセス手順 {#access-steps}

### ファームウェアv4.7以降 {#for-firmware-v47-and-later}

v4.7 以降では、ルーターの Web 管理パネルを経由せずに、GoodCloud プラットフォームから直接 LuCI ページへアクセスできます。

1. [こちら](https://www.goodcloud.xyz/){target="_blank"} から GoodCloud アカウントにログインします。

2. 左側のサイドバーで**Devices** -> **Bound Devices**を選択します。アクセスしたいデバイス名をクリックすると、右上に**Remote GUI**ボタンが表示されます。

    ![remote gui](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/remote_gui_mg1300.png){class="glboxshadow"}

    **Remote GUI**をクリックし、**HTTP**または**HTTPS**を選択して、対応するポートを入力します。

    - **HTTP**: ポートを`8080`に設定し、**Apply**をクリックします。

        ![HTTPポートの変更](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/change_port_1.png){class="glboxshadow" width=500}

    - **HTTPS**（ファームウェアv4.8以降）: ポートを`8443`に設定し、**Apply**をクリックします。

        ![HTTPSポートの変更](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/change_port_2.png){class="glboxshadow" width=500}

3. LuCI のログインページへリダイレクトされます。管理者パスワードを入力してログインします。

    ![log in luci](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/log_in_luci.png){class="glboxshadow gl-80-desktop"}

4. LuCI へのログインが完了しました。

    ![luci interface](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/log_in_luci_mg1300.png){class="glboxshadow" width=600}

### ファームウェアv4.6以前 {#for-firmware-v46-and-earlier}

1. [こちら](https://www.goodcloud.xyz/){target="_blank"} から GoodCloud アカウントにログインします。

2. 左側のサイドバーで**Devices** -> **Bound Devices**を選択します。アクセスしたいデバイス名をクリックすると、右上に**Remote Web Access**ボタンが表示されます。

    ![remote gui](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/remote_gui_of_bound_device.png){class="glboxshadow"}

    **Remote Web Access**をクリックします。ポップアップウィンドウにポート`80`が表示されるので、**Apply**をクリックします。

    ![visit web apply](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/visit_web_apply.png){class="glboxshadow"}

3. GL.iNet Admin Panel のログインページへリダイレクトされます。管理者パスワードを入力してログインします。

    ![admin panel login](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/admin_panel_login.png){class="glboxshadow"}

4. ログイン後、左側のサイドバーで**SYSTEM** -> **Advanced Settings**を選択します。ハイパーリンクをクリックしてLuCIインターフェースへ移動します。

    ![advanced settings](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/advanced_settings.png){class="glboxshadow"}

    LuCI のログインページへリダイレクトされます。同じ管理者パスワードを入力してログインします。

    ![log in luci](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/log_in_luci.png){class="glboxshadow gl-80-desktop"}

5. LuCI へのログインが完了しました。

    ![luci interface](https://static.gl-inet.com/docs/router/en/4/tutorials/access_luci_via_goodcloud/luci_interface_example.png){class="glboxshadow"}

---

ご不明な点がある場合は、[コミュニティフォーラム](https://forum.gl-inet.com){target="_blank"} または [お問い合わせ](https://www.gl-inet.com/contacts/){target="_blank"} をご利用ください。
