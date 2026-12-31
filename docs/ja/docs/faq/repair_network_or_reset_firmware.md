# ネットワークを修復する方法、または工場出荷時の設定にリセットする方法 {#how-to-repair-network-or-factory-reset}

すべてのGL.iNetルーターには、物理的なリセット機構（リセットボタンまたはピン穴）が備わっています。ボタンを押す場合もピン穴を押す場合も効果は同じで、ネットワーク接続の修復、またはルーターの工場出荷時設定へのリセットを行えます。

ピン穴があるモデルでは、ピン、伸ばしたクリップ、または同様の道具を使用して操作してください。

リセットを実行する前に、ルーターが完全に起動していることを確認してください。電源投入直後にリセットボタンを**押さないでください**。U-Bootフェイルセーフモードが起動する可能性があります。

## ネットワークの修復 {#network-repair}

この操作では、インターネット（WAN）インターフェースを再起動し、設定を初期値に戻します。たとえば、WAN 接続がイーサネットの場合は、接続プロトコルが DHCP に戻り、設定されていた固定 IP アドレス、PPPoE の認証情報、カスタム DNS、MTU 値が消去されます。Wi-Fi の設定、LAN IP アドレス、VPN の設定は保持されます。

Reset ボタンを **4 秒間**押し続けてから離します。

**注**:

1. **WAN について**: 現在のインターネット接続が切断されます。ルーターが VPN クライアントと VPN サーバーのどちらとして動作している場合でも、WAN 接続を使用する VPN トンネルは切断されます。WAN の復旧後、リモートクライアントは再接続が必要になる場合があります。WAN インターフェースが新しい IP アドレスを取得した場合、固定 IP アドレスで接続するよう設定されたリモート VPN クライアントの設定を更新してください。DDNS を使用するクライアントは再接続に数分かかる場合があります。

2. **LAN と VLAN について**: Web 管理パネルで作成したカスタム VLAN サブネットは、ブリッジ、DHCP 設定、固定 DHCP 割り当て、関連するファイアウォールルールとともに削除されます。すべての物理 LAN ポートは Main LAN（VLAN 1、タグなし）に戻り、カスタム VLAN の割り当ては解除されます。Main LAN の IP アドレスは保持されますが、DHCP はデフォルトのアドレスプール設定とリース時間で再度有効になります。

3. Wi-Fi の設定は保持されます。Wi-Fi が無効だった場合は再度有効になります。

4. この操作で、AP、Extender、WDS、Bridge の各モードから Router モードにすばやく戻すこともできます。

## 工場出荷時設定へのリセット {#factory-reset}

工場出荷時設定へのリセットを行うと、ユーザー設定、認証情報（管理者パスワードを含む）、ログがすべて消去され、デバイスが工場出荷時の状態に戻ります。

**タッチスクリーンのないモデル**では、Reset ボタンまたは Web 管理パネルからファームウェアをリセットできます。

動画を見るか、以下の手順に従ってください。

<iframe width="560" height="315" src="https://www.youtube.com/embed/jguDqBWP-Fw" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

- **方法 1：リセットボタンまたはピンホールを使用する**

    リセットボタン（またはピン穴にピンを差し込む）を**10秒間**押し続けてから放すと、ルーターが工場出荷時の設定にリセットされます。すべてのユーザーデータがクリアされます。

    **注意：**工場出荷時設定へのリセットで解決しない場合は、[U-Bootチュートリアル](debrick.md)に従ってルーターをデブリックする必要がある場合があります。

- **方法 2：Web 管理パネルからファームウェアをリセットする**

    ルーターの Web 管理パネルにログインし、**SYSTEM** -> **Reset Firmware** に移動します。ボタンをクリックしてファームウェアをリセットします。

    **注意：**現在のすべての設定とデータが失われます。処理には約2分かかります。処理中はルーターの電源を絶対に切らないでください。

    ![glinet reset firmware](https://static.gl-inet.com/docs/router/en/4/faq/repair_network_or_reset_firmware/reset_firmware_4.8.png){class="glboxshadow"}

**タッチスクリーン搭載モデル**では、タッチスクリーン、リセットボタン、Web 管理パネルの 3 つの方法でファームウェアをリセットできます。

次の動画では、Mudi 7（GL-E5800）を使ってこれらの方法を紹介しています。同じ手順は、すべてのタッチスクリーン搭載モデルに適用されます。

<iframe width="560" height="315" src="https://www.youtube.com/embed/3Kx_StIFLqo" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen>
</iframe>
<small></small>

---

ご不明な点がある場合は、[コミュニティフォーラム](https://forum.gl-inet.com){target="_blank"} または [お問い合わせ](https://www.gl-inet.com/contacts/){target="_blank"} をご利用ください。
