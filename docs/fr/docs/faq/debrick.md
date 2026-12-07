# Utiliser U-Boot pour débricker votre routeur {#using-uboot-to-unbrick-your-router}

Si votre routeur est devenu inutilisable à cause de certains projets DIY ou du flash d’un mauvais firmware, vous risquez de ne plus pouvoir y accéder. Dans ce cas, vous pouvez réinstaller le firmware à l’aide du mode failsafe U-Boot.

**Remarque :** l’opération U-Boot supprimera les paramètres de votre routeur ainsi que les plug-ins installés.

---

## Préparation {#preparation}

Matériel nécessaire

- Un ordinateur fixe ou portable avec un port Ethernet. Si votre ordinateur ne possède pas de port Ethernet, prévoyez un adaptateur USB-Ethernet.
- Un câble Ethernet
- Une pointe fine ou un trombone (facultatif) si le bouton Reset est encastré dans un petit orifice.

**Remarque** : le GL-E5800 (Mudi 7) ne prend actuellement pas en charge le flash du firmware via U-Boot.

## Étapes pour débricker {#unbrick-steps}

Reportez-vous à ce tutoriel vidéo ou suivez les procédures ci-dessous pour accéder à l’interface Web U-Boot et réinstaller le firmware.

<iframe width="560" height="315" src="https://www.youtube.com/embed/pz0DidfIXRk" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

<small>Les étapes de réinstallation du firmware avec U-Boot sont globalement les mêmes, et cette vidéo prend Mudi/Mudi V2 comme exemple. Pour les autres modèles, vous pouvez suivre les procédures ci-dessous.</small>

1. Téléchargez le firmware U-Boot depuis le [centre de téléchargement des firmwares pour routeurs](https://dl.gl-inet.com/){target="_blank"} sur votre ordinateur.

    Certains modèles proposent deux variantes de firmware. Veuillez télécharger le firmware compatible avec U-Boot.

2. Coupez l’alimentation du routeur. Connectez votre ordinateur au **port Ethernet LAN** du routeur et laissez tous les autres ports déconnectés.

    !!! note

        Sur certains modèles, un port LAN spécifique peut être basculé en WAN. N’utilisez pas ce port LAN pour le flash du firmware. Par exemple, sur le GL-MT6000 (Flint 2), n’utilisez pas LAN 1. Utilisez plutôt LAN 2, LAN 3 ou LAN 4.

3. Maintenez fermement le bouton Reset enfoncé **pendant la mise sous tension du routeur**. **Relâchez le bouton Reset au signal indiqué pour votre modèle ci-dessous.** Si votre routeur est équipé d’un écran tactile, attendez que l’écran vous invite à relâcher le bouton.

    !!! note "Signaux pour relâcher le bouton Reset selon le modèle"

        La couleur des LED ou la séquence de clignotement peut varier d’une série de production à l’autre pour un même modèle. La procédure de récupération U-Boot reste identique. Fiez-vous au changement de séquence de clignotement.

        - Pour le **GL-MT6000 (Fortify)** : la LED bleue clignote 6 fois, puis devient blanche fixe.

        - Pour le **GL-MG1300 (Mango 2)** : la LED bleue clignote 7 fois, puis devient blanche fixe.

        - Pour les **GL-BE14000 (Flint 4), GL-BE10000 (Slate 7 Pro) et GL-BE3600 (Slate 7)** : après avoir maintenu le bouton Reset enfoncé pendant environ 5 secondes, un compte à rebours de 5 secondes apparaît sur l’écran tactile. Continuez à appuyer sur le bouton Reset jusqu’à ce que l’invite suivante apparaisse à l’écran, par exemple définir manuellement l’adresse IP de votre ordinateur sur 192.168.1.2 et utiliser un navigateur pour accéder à http://192.168.1.1. Passez ensuite à l’étape 4.

        - Pour le **GL-MT3600BE (Beryl 7)** : la LED bleue clignote 7 fois, puis devient blanche fixe.

        - Pour le **GL-MT5000 (Brume 3)** : la LED d’alimentation clignote en bleu 7 fois, puis devient blanche fixe.

        - Pour le **GL-BE6500 (Flint 3e)** : la LED bleue clignote 6 fois, puis devient blanche fixe.

        - Pour le **GL-BE9300 (Flint 3)** : la LED bleue clignote 6 fois, puis devient blanche fixe.

        - Pour le **GL-X2000 (Spitz Plus)** : la LED Internet clignote 5 fois, puis la LED Wi-Fi reste allumée.

        - Pour le **GL-B3000 (Marble)** : la LED bleue clignote 7 fois, puis devient blanche fixe.

        - Pour le **GL-MT6000 (Flint 2)** : la LED bleue clignote 6 fois, puis devient blanche fixe.

        - Pour le **GL-MT3000 (Beryl AX)** : la LED bleue clignote 6 fois, puis devient blanche fixe.

        - Pour le **GL-MT2500/GL-MT2500A (Brume 2)** : la LED d’alimentation clignote en bleu 5 fois, puis devient blanche fixe.

        - Pour le **GL-X3000 (Spitz AX)** : la LED Internet clignote 5 fois, puis la LED Wi-Fi reste allumée.

        - Pour le **GL-XE3000 (Puli AX)** : la LED Internet clignote 5 fois, puis la LED Wi-Fi reste allumée.

        - Pour le **GL-XE300 (Puli)** : la LED LAN clignote 5 fois, puis la LED Wi-Fi reste allumée.

        - Pour le **GL-E750 (Mudi)** : son écran affiche d’abord "Booting", puis "Reset Counting 1 to 4", puis enfin "Please Open Web 192.168.1.1".

        - Pour le **GL-X750 (Spitz)** : la LED Internet clignote 5 fois, puis la LED Wi-Fi reste allumée.

        - Pour le **GL-AX1800 (Flint)** : la LED bleue clignote 5 fois, puis devient blanche fixe.

        - Pour le **GL-AXT1800 (Slate AX)** : la LED bleue clignote 5 fois, puis devient blanche fixe.

        - Pour le **GL-SFT1200 (Opal)** : la LED bleue clignote 5 fois, puis devient blanche fixe.

        - Pour le **GL-MT1300 (Beryl)** : la LED bleue clignote deux fois lentement, puis 5 fois plus rapidement avant de devenir blanche fixe.

        - Pour le **GL-A1300 (Slate Plus)** : la LED clignote lentement 5 fois, reste allumée un court instant, puis clignote rapidement en continu.

        - Pour les **GL-MT300N-V2 (Mango)** et **GL-AR300M (Shadow)** : la LED clignote 5 fois.

        - Pour le **GL-X300B (Collie)** : la LED WAN clignote 5 fois, puis la LED Wi-Fi reste allumée.

        - Pour le **GL-AP1300 (Cirrus)** : la LED d’alimentation clignote lentement 5 fois, reste allumée un court instant, puis clignote rapidement en continu.

        - Pour les **GL-B1300 (Convexa-B)** et **GL-S1300 (Convexa-S, EOL)** : la LED clignote 4 fois.

            La LED Power la plus à gauche reste allumée tout le temps tandis que la LED Wi-Fi la plus à droite clignote 4 fois, puis la LED Mesh du milieu reste allumée en continu.

            (Pour certains anciens GL-B1300, la LED Power la plus à gauche reste allumée en permanence, et la LED du milieu ainsi que celle de droite clignotent 5 fois simultanément, puis restent allumées.)

        - Pour le **GL-B2200 (Velica)** : les deux LED sont d’abord bleues, puis deviennent blanches et clignotent 5 fois, avant de devenir bleues fixes.

        - Pour le **GL-SF1200** : la LED 5G clignote 5 fois, puis reste allumée en continu.

        - Pour le **GL-S200** : la LED cyan clignote 5 fois, devient brièvement violette, puis reste cyan fixe.

        - Pour les **GL-AR750 (Creta)** et **GL-AR750S-EXT (Slate)** : la LED clignote 5 fois.

        - Pour les **GL-USB150 (Microuter)**, **microuter-N300** et **GL-AR150 (White)** : la LED clignote 5 fois.

        - Pour les **GL-MV1000/GL-MV1000W (Brume)** : il n’y a pas de séquence répétée de clignotement des LED. Les LED Power et WAN restent allumées en permanence.

        - Pour le **GL-MiFi** : la LED clignote 6 fois.

        - Pour les **GL-MT300N** et **GL-MT300A** : la LED clignote 3 fois.

4. Définissez manuellement l’adresse IP de votre ordinateur sur **192.168.1.2**. Veuillez consulter le guide pas à pas pour les différents systèmes d’exploitation ci-dessous :

    ??? "Windows 7 / Windows 10"

        1. Accédez à **Control Panel** -> **Network and Internet** -> **Network and Sharing Center** -> **Change adapter settings**.

        2. Faites un clic droit sur **Local Area Connection** -> **Properties**.

        3. Cliquez sur **Internet Protocol Version 4 (TCP/IPv4)** -> **Properties**.

        4. Définissez manuellement l’**IP address** sur `192.168.1.2`.

        5. Définissez le **Subnet mask** sur `255.255.255.0`.

            ![ipv4 properties](https://static.gl-inet.com/docs/router/en/4/faq/debrick/set_ip.jpg){class="glboxshadow"}

        6. Cliquez sur le bouton **OK**.

    ??? "Windows 11"

        1. Ouvrez **Settings**.

        2. Cliquez sur **Network & Internet**.

        3. Cliquez sur l’onglet **Ethernet**.

            ![windows 11 ethernet](https://static.gl-inet.com/docs/router/en/4/faq/debrick/windwos11_ethernet.png){class="glboxshadow"}

        4. Dans la section "IP assignment", cliquez sur le bouton **Edit**.

            ![windows 11 ethernet edit](https://static.gl-inet.com/docs/router/en/4/faq/debrick/windows11_ethernet_ip_assignment_edit.png){class="glboxshadow"}

        5. Sélectionnez l’option **Manual**.

            ![windows 11 ethernet edit](https://static.gl-inet.com/docs/router/en/4/faq/debrick/windows11_ethernet_edit_ip_settings.png){class="glboxshadow"}

        6. Activez l’interrupteur **IPv4**.

        7. Définissez l’**IP address** statique sur **192.168.1.2**.

            ![windows 11 ethernet edit](https://static.gl-inet.com/docs/router/en/4/faq/debrick/windows11_ethernet_edit_ip_settings_2.png){class="glboxshadow"}

        8. Indiquez le **Subnet mask** comme **255.255.255.0**.

        9. Cliquez sur le bouton **Save**.

    ??? "macOS"

        **Remarque :** Les étapes suivantes illustrent l’interface de macOS Big Sur 11. Pour les autres versions de macOS, sélectionnez votre version sur le site de l’[assistance Apple](https://support.apple.com/guide/mac-help/mh11939/mac){target="_blank"} pour afficher les instructions correspondantes.

        1. Cliquez sur l’icône **Apple** en haut à gauche de l’écran, puis sélectionnez **System Preferences**.

            ![macos system preferences](https://static.gl-inet.com/docs/router/en/4/faq/debrick/macos_system_preferences.png){class="glboxshadow"}

        2. Cliquez sur **Network**.

            ![macos system preferences network](https://static.gl-inet.com/docs/router/en/4/faq/debrick/macos_system_preferences_network.png){class="glboxshadow"}

        3. Cliquez sur **Ethernet** à gauche, puis cliquez sur la liste déroulante à côté de **Configure IPv4** et sélectionnez **Manually**. Si vous utilisez un adaptateur USB-Ethernet, **Ethernet** peut ne pas apparaître et le nom de l’adaptateur peut s’afficher à la place.

            ![macos ip manually](https://static.gl-inet.com/docs/router/en/4/faq/debrick/macos_ip_manually_1.png){class="glboxshadow"}

        4. Saisissez **IPv4 Address** = `192.168.1.2`, **Subnet Mask** = `255.255.255.0`, **Router** = `192.168.1.1`, puis cliquez sur le bouton Apply en bas à droite.

            ![macos ip manually](https://static.gl-inet.com/docs/router/en/4/faq/debrick/macos_ip_manually_2.png){class="glboxshadow"}

    ??? "Linux"

        Les étapes ci-dessous prennent Ubuntu 24.04 LTS Desktop comme exemple.

        1. Ouvrez **Settings** -> **Network**, puis cliquez sur l’icône d’engrenage à côté de la connexion **Wired**.

            ![linux ip manually 1](https://static.gl-inet.com/docs/router/en/4/faq/debrick/linux_ip_manually_1.png){class="glboxshadow"}

        2. Sélectionnez l’onglet **IPv4**, puis réglez **IPv4 Method** sur **Manual**. Sous **Addresses**, saisissez `192.168.1.2` dans **Address** et `255.255.255.0` dans **Netmask**.

            ![linux ip manually 2](https://static.gl-inet.com/docs/router/en/4/faq/debrick/linux_ip_manually_2.png){class="glboxshadow"}

        3. Cliquez sur **Apply**, puis désactivez et réactivez la connexion filaire pour appliquer les modifications.

5. Utilisez votre navigateur web pour accéder à **http://192.168.1.1**. Il s’agit de l’interface Web U-Boot.

    ![Uboot web ui](https://static.gl-inet.com/docs/router/en/4/faq/debrick/uboot_ui.png){class="glboxshadow"}

    !!! Note

        - Si vous ne parvenez pas à accéder à l’interface Web U-Boot, vérifiez si un logiciel VPN ou proxy est en cours d’exécution. Désactivez tout logiciel VPN ou proxy, y compris Tailscale et ZeroTier.

        - L’interface Web U-Boot ci-dessus peut ne pas être exactement identique à ce que vous voyez, car la version d’U-Boot diffère selon les dates de production. Dans certains cas extrêmes, nous recommandons de mettre à niveau la version d’U-Boot. Veuillez consulter le tutoriel [ici](upgrade_uboot_version.md).

6. Cliquez sur **Choose file** et sélectionnez le fichier du firmware. Cliquez ensuite sur **Update firmware**.

7. Attendez environ 3 minutes. **N’éteignez pas l’appareil pendant la mise à jour du firmware.** Le routeur redémarre automatiquement une fois le firmware installé.

    ![updating](https://static.gl-inet.com/docs/router/en/4/faq/debrick/updating.png){class="glboxshadow"}

    Après le redémarrage du routeur, consultez le guide [État des voyants LED](led.md) pour vérifier les indications propres à votre modèle.

8. Rétablissez les paramètres IP modifiés à l’étape 4. Branchez votre ordinateur sur le port LAN du routeur à l’aide d’un câble Ethernet ou connectez-le en Wi-Fi. Vous pourrez de nouveau accéder au panneau d’administration web du routeur à l’adresse **192.168.8.1**.

    **Remarque :** vous devrez peut-être ouvrir une fenêtre de navigation privée (Incognito ou InPrivate) ou vider le cache et supprimer les cookies du navigateur pour accéder au routeur.

---

Vous avez encore des questions ? Consultez notre [forum communautaire](https://forum.gl-inet.com){target="_blank"} ou [contactez-nous](https://www.gl-inet.com/contacts/){target="_blank"}.
