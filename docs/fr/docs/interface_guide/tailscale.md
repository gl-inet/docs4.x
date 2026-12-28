# Tailscale {#tailscale}

Tailscale est un service VPN qui permet d'accéder à vos appareils et applications partout dans le monde, de manière sécurisée et simple. Pour plus d'informations sur Tailscale, veuillez consulter le [site officiel de Tailscale](https://tailscale.com/){target="_blank"}.

La fonctionnalité Tailscale des routeurs GL.iNet, disponible depuis le firmware V4.2, permet au routeur de rejoindre un réseau virtuel Tailscale. Une fois connecté, vous pouvez accéder au routeur à distance, y compris à ses ressources WAN et LAN.

**Remarque** :

1. Comme Tailscale est basé sur WireGuard, il n'est pas recommandé d'utiliser Tailscale en même temps que l'une des fonctionnalités ou services suivants, car cela peut provoquer des conflits de routage : OpenVPN Client, WireGuard Client, GoodCloud Site to Site, ZeroTier, AstroWarp, GoodPAS.

2. Cette fonctionnalité est actuellement en version bêta et peut comporter certains bugs.

3. Certains modèles, bien qu'ils exécutent le firmware v4.2 ou une version ultérieure, ne prennent pas en charge Tailscale en raison d'une mémoire insuffisante.

## Modèles pris en charge {#supported-models}

??? "Modèles pris en charge"
    - GL-MT6000 (Fortify)
    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-MG1300 (Mango 2)
    - GL-E5800 (Mudi 7)
    - GL-MT5000 (Brume 3)
    - GL-MT3600BE (Beryl 7)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-X2000 (Spitz Plus)
    - GL-B3000 (Marble)
    - GL-MT6000 (Flint 2)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-AX1800 (Flint)
    - GL-MT2500/GL-MT2500A (Brume 2)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-A1300 (Slate Plus)

??? "Modèles non pris en charge"
    - GL-SFT1200 (Opal)
    - GL-MT1300 (Beryl)
    - GL-E750/E750V2 (Mudi)
    - GL-X750/GL-X750V2 (Spitz)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-AP1300 (Cirrus)
    - GL-S1300 (Convexa-S)
    - GL-X300B (Collie)

## Configurer un réseau Tailscale {#set-up-tailscale-network}

L'exemple ci-dessous utilise le GL-MT3000.

1. Associez vos appareils.

    Veuillez d'abord créer un compte Tailscale, puis associer un ou deux appareils (par exemple un smartphone ou un ordinateur portable) à votre compte Tailscale à des fins de test.

    Après l'association, vous pourrez voir vos appareils et leur état dans la console d'administration Tailscale.

    ![tailscale admin console](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_admin_console_1.png){class="glboxshadow"}

2. Activez Tailscale sur le routeur GL.iNet.

    Connectez-vous au panneau d'administration web de votre routeur, puis accédez à **APPLICATIONS** -> **Tailscale**.

    ![glinet tailscale disabled](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_disabled.png){class="glboxshadow"}

    Activez Tailscale, puis cliquez sur **Apply**.

    ![glinet enable tailscale](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/enable_tailscale.png){class="glboxshadow"}

3. Après un court instant, l'interface affichera un **Device Bind Link**. Cliquez dessus.

    ![glinet bind link](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_bind_link_1.png){class="glboxshadow"}

    Un lien Tailscale s'affichera dans la fenêtre contextuelle. Cliquez dessus pour être redirigé vers le site Tailscale et vous connecter.

    ![glinet bind link](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_bind_link_2.png){class="glboxshadow" width=500}

    Une fois connecté, il vous sera demandé de confirmer l'appareil à connecter. Cliquez sur **Connect**.

    ![tailscale confirm connect device](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_connect_device.png){class="glboxshadow" width=600}

    Lorsque la connexion est établie avec succès, vous serez automatiquement redirigé vers la console d'administration Tailscale. Vous pourrez constater que l'adresse IP du GL-MT3000 est `100.91.130.16`. Vous pouvez désormais utiliser cette adresse IP pour accéder au routeur.

    ![tailscale admin console](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/tailscale_admin_console_2.png){class="glboxshadow"}

4. Testez la connectivité.

    Sur les appareils connectés au même réseau Tailscale, vous pouvez tester la connectivité des trois manières suivantes.

    * Utiliser la commande ping

        ![ping](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ping.png){class="glboxshadow"}

    * Se connecter au routeur en SSH

        ![ssh](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ssh.png){class="glboxshadow"}

    * Accéder au panneau d'administration web

        ![web admin panel](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/web_admin_panel.png){class="glboxshadow"}

## Annoncer les sous-réseaux WAN {#advertise-wan-subnets}

**Remarque** : dans le firmware v4.8 et les versions antérieures, cette fonctionnalité est nommée **Allow Remote Access WAN**.

Lorsque cette option est activée, les ressources côté WAN de l’appareil sont accessibles via le réseau virtuel Tailscale. Les routes ne prennent effet qu’après approbation dans la console d’administration Tailscale.

Par exemple, dans la topologie ci-dessous, lorsque cette option est activée, vous pouvez accéder au `GL-BE9300` via son adresse IP (`192.168.8.1`) depuis l’ordinateur portable de holly, `gl-inet-07`. En effet, le `GL-BE9300` est l’appareil en amont du `GL-MT3000`, et ce dernier est connecté au même réseau Tailscale que `gl-inet-07`.

![remote access wan topology](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_access_wan_topology.png){class="glboxshadow gl-70-desktop"}

Suivez ces étapes pour configurer Advertise WAN Subnets.

1. Connectez-vous au panneau d’administration web du routeur, puis accédez à **APPLICATIONS** -> **Tailscale**.

    Activez **Advertise WAN Subnets**, puis cliquez sur **Apply**.

    ![enable remote access wan](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/enable_allow_remote_access_wan.png){class="glboxshadow"}

2. Accédez à la console d’administration Tailscale ; une alerte indiquera que le GL-MT3000 possède des sous-réseaux.

    Cliquez sur l’icône à trois points à droite du GL-MT3000, puis sélectionnez **Edit route settings**.

    ![tailscale subnet alert](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_subnet_alert_wan.png){class="glboxshadow"}

    Dans la fenêtre contextuelle, sélectionnez le sous-réseau WAN du routeur (`192.168.8.0/24` dans cet exemple), puis cliquez sur **Save**.

    ![tailscale enable subnet route 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_enable_subnet_routes_1.png){class="glboxshadow" width=500}

    L’étiquette **Subnets** sous **GL-MT3000** devient alors bleue.

    ![tailscale enable subnet route 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_enable_subnet_routes_2.png){class="glboxshadow"}

3. Vous pouvez maintenant accéder au GL-BE9300 via son adresse IP (`192.168.8.1`) depuis d’autres appareils. Vous pouvez en fait accéder à tous les appareils du sous-réseau `192.168.8.0/24`.

    ![tailscale access be9300](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-wan-subnets/tailscale_access_be9300.png){class="glboxshadow"}

## Annoncer les sous-réseaux LAN {#advertise-lan-subnets}

**Remarque** : dans le firmware v4.8 et les versions antérieures, cette fonctionnalité est nommée **Allow Remote Access LAN**.

Lorsque cette option est activée, les ressources côté LAN de l’appareil sont accessibles via le réseau virtuel Tailscale. Les routes ne prennent effet qu’après approbation dans la console d’administration Tailscale.

Par exemple, dans la topologie ci-dessous, lorsque cette option est activée, vous pouvez accéder au `GL-MT3000` via son adresse IP (`192.168.8.165`) depuis l’ordinateur portable de holly, `gl-inet-07`. En effet, le `GL-BE9300` et `gl-inet-07` sont connectés au même réseau Tailscale.

![remote access lan topology](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_access_lan_topology.png){class="glboxshadow gl-70-desktop"}

Suivez ces étapes pour configurer Advertise LAN Subnets.

1. Connectez-vous au panneau d’administration web du routeur, puis accédez à **APPLICATIONS** -> **Tailscale**.

    Activez **Advertise LAN Subnets**, puis cliquez sur **Apply**.

    ![enable remote access lan](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/enable_allow_remote_access_lan.png){class="glboxshadow"}

2. Accédez à la console d’administration Tailscale ; une alerte indiquera que le GL-BE9300 possède des sous-réseaux.

    Cliquez sur l’icône à trois points à droite du GL-BE9300, puis sélectionnez **Edit route settings**.

    ![tailscale subnet alert](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_1.png){class="glboxshadow"}

    Dans la fenêtre contextuelle, sélectionnez le sous-réseau LAN du routeur (`192.168.8.0/24` dans cet exemple), puis cliquez sur **Save**.

    ![tailscale enable subnet route 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_2.png){class="glboxshadow" width=500}

    L’étiquette **Subnets** sous **GL-BE9300** devient alors bleue.

    ![tailscale enable subnet route 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_subnet_alert_lan_3.png){class="glboxshadow"}

3. Une fois la route de sous-réseau approuvée, vous pouvez accéder aux appareils du sous-réseau `192.168.8.0/24` depuis un autre appareil du même réseau Tailscale, à condition que l’appareil cible autorise le service demandé.

    Par exemple, vous pouvez vous connecter au GL-MT3000 en SSH à l’adresse `192.168.8.165`, comme illustré ci-dessous.

    ![tailscale access mt3000](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/advertise-lan-subnets/tailscale_access_mt3000.png){class="glboxshadow gl-80-desktop"}

## Nœuds de sortie personnalisés {#custom-exit-nodes}

Par défaut, Tailscale fonctionne comme un réseau superposé : il achemine uniquement le trafic entre les appareils exécutant Tailscale et ne traite pas votre trafic Internet public, par exemple lorsque vous consultez des sites web comme Google.

Cependant, il peut arriver que vous souhaitiez utiliser Tailscale pour acheminer votre trafic Internet public. Par exemple, lorsque vous êtes loin de chez vous ou en voyage à l’étranger, si vous devez accéder à des services en ligne (comme votre banque) disponibles uniquement dans votre pays d’origine, vous pouvez définir votre ordinateur portable domestique (`gl-inet-07`) disposant d’une IP publique comme nœud de sortie, puis configurer d’autres appareils sur le même Tailnet — comme le `GL-BE9300` et le `GL-MT3000` montrés dans l’image ci-dessous — pour envoyer leur trafic via celui-ci. Tout votre trafic Internet public sera alors transféré par ce nœud de sortie.

![exitnode](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/exitnode.png){class="glboxshadow"}

Lorsque tout le trafic est acheminé via un nœud de sortie, vous utilisez en pratique les routes par défaut (`0.0.0.0/0`, `::/0`), ce qui fonctionne de façon similaire à une connexion VPN classique.

En résumé, un nœud de sortie achemine le trafic Internet sortant des appareils de votre Tailnet et agit ainsi comme un serveur VPN. Lorsque vous êtes connecté à un nœud de sortie, tout votre trafic Internet non Tailscale semble provenir de son emplacement, ce qui peut vous aider à accéder à des contenus géographiquement restreints et à renforcer votre confidentialité en ligne. L’appareil qui effectue ce transfert de trafic est appelé « nœud de sortie ».

**Remarque** : si le serveur DNS du routeur utilise une adresse IP privée accessible uniquement sur le réseau local, vous pouvez perdre l’accès à Internet lorsque vous utilisez un nœud de sortie. Pour résoudre ce problème, connectez-vous au routeur, accédez à **NETWORK** -> **DNS**, puis définissez manuellement un serveur DNS public tel que `8.8.8.8`.

---

Dans l’exemple suivant, un routeur GL.iNet **GL-MT3000** et un ordinateur portable domestique **gl-inet-07** appartiennent au même Tailnet. Voici les étapes pour configurer gl-inet-07 comme nœud de sortie. Pour une autre méthode de configuration d’un nœud de sortie personnalisé, consultez [Masquage IP](#ip-masquerading).

1. Activez et approuvez les routes de sous-réseau LAN du routeur.

    Dans le panneau d’administration web du GL-MT3000, accédez à **APPLICATIONS** -> **Tailscale**, activez **Advertise LAN Subnets**, puis cliquez sur **Apply**.

    ![enable remote access lan](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/enable_allow_remote_access_lan.png){class="glboxshadow"}

    Accédez à la console d’administration Tailscale, cliquez sur l’icône à trois points à droite du GL-MT3000, puis sélectionnez **Edit route settings**.

    ![tailscale edit route settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_subnet_alert_lan.png){class="glboxshadow"}

    Dans la fenêtre contextuelle, approuvez les routes de sous-réseau LAN du routeur, puis cliquez sur **Save**.

    ![activer la route de sous-réseau Tailscale](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_enable_subnet_routes.png){class="glboxshadow" width=500}

2. Sur l’appareil que vous souhaitez utiliser comme nœud de sortie, par exemple gl-inet-07 dans cet exemple, sélectionnez **Run exit node**. Voici un exemple sous Windows.

    ![Tailscale Windows exécuter un nœud de sortie](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_run_exit_node.png){class="glboxshadow" width=600}

    Cliquez ensuite sur **Yes**.

    ![Tailscale Windows confirmation du nœud de sortie](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_run_exit_node_alert.png){class="glboxshadow" width=500}

3. Dans la console d’administration Tailscale, cliquez sur l’icône à trois points à droite de gl-inet-07, puis sélectionnez **Edit exit node**.

    ![paramètres de route Tailscale](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_exit_node_alert.png){class="glboxshadow"}

    Dans la fenêtre contextuelle, sélectionnez **Allow exit node routing for gl-inet-07**, puis cliquez sur **Save**.

    ![tailscale use as exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/tailscale_use_as_exit_node.png){class="glboxshadow" width=500}

4. Connectez-vous au panneau d’administration web du GL-MT3000, accédez à **APPLICATIONS** -> **Tailscale** et activez **Custom Exit Node**. Cliquez sur le bouton d’actualisation, sélectionnez l’adresse IP de gl-inet-07 dans la liste déroulante, puis cliquez sur **Apply**.

    ![nœud de sortie personnalisé GL.iNet Tailscale](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/custom_exit_node.png){class="glboxshadow"}

    Les appareils connectés au routeur achemineront alors leur trafic via le nœud de sortie pour accéder à Internet, et tout votre trafic Internet semblera provenir de l’emplacement du nœud de sortie.

5. **Dépannage** : après avoir activé **Custom Exit Node**, si les appareils connectés au routeur GL.iNet ne peuvent pas accéder à Internet, vérifiez si les routes de sous-réseau LAN du routeur sont activées dans la console d’administration Tailscale.

    Une invite correspondante peut apparaître dans le panneau d’administration web du routeur, comme illustré ci-dessous.

    ![dépannage du nœud de sortie](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/custom_exit_nodes/troubleshooting.png){class="glboxshadow"}

    Pour résoudre ce problème, activez les routes de sous-réseau du routeur dans la console d’administration Tailscale comme indiqué à l’**étape 1** ci-dessus.

## Run Exit Node {#run-exit-node}

> Cette fonction est introduite avec le firmware v4.9.

Exécuter un nœud de sortie sur le routeur permet aux autres appareils du tailnet de faire passer tout leur trafic Internet sortant par l’adresse IP publique de ce routeur.

Dans la topologie ci-dessous, un ordinateur portable se trouve à Boston et le routeur GL-MT3000 est installé à Hong Kong. Les deux ont été ajoutés au même tailnet Tailscale. Si vous définissez le GL-MT3000 comme nœud de sortie, tout le trafic sortant de l’ordinateur portable sortira vers Internet par ce routeur à Hong Kong, et l’adresse IP publique externe de l’ordinateur portable sera reconnue comme une IP de Hong Kong au lieu d’une IP de Boston.

![topology run exit node](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/topology.png){class="glboxshadow" width=600}

***Conseil** : nous recommandons de désactiver l’expiration de la clé du nœud de sortie afin d’éviter les interruptions lorsque la clé d’authentification expire.*

Suivez ces étapes pour configurer le GL-MT3000 comme Exit Node.

1. Ajoutez le GL-MT3000 et l’ordinateur portable de voyage au même tailnet Tailscale.

    ![tailnet](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/tailnet.png){class="glboxshadow"}

2. Dans le Web Admin Panel du GL-MT3000, activez **Run Exit Node** et cliquez sur **Apply**.

    ![run exit node1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node1.png){class="glboxshadow"}

3. Dans la Tailscale Admin Console, l’étiquette "Exit Node" apparaît sous le GL-MT3000.

    ![run exit node2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node2.png){class="glboxshadow"}

4. Cliquez sur l’icône à trois points à côté du GL-MT3000 et sélectionnez **Edit exit node**.

    ![run exit node3](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node3.png){class="glboxshadow"}

5. Dans la fenêtre contextuelle, sélectionnez **Allow exit node routing for gl-mt3000**, puis cliquez sur **Save**.

    ![run exit node4](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node4.png){class="glboxshadow" width=600}

    Une fois les modifications appliquées, l’étiquette Exit Node sous le GL-MT3000 devient bleue.

    ![run exit node5](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node5.png){class="glboxshadow"}

6. Désactivez l’expiration de la clé.

    Par sécurité, les utilisateurs doivent se réauthentifier périodiquement sur chacun de leurs appareils. Pour éviter les interruptions de connexion lorsque la clé d’authentification du nœud de sortie expire, nous recommandons de désactiver l’expiration de la clé pour votre nœud de sortie. Cliquez [ici](https://tailscale.com/docs/features/access-control/key-expiry){target="_blank"} pour plus de détails sur l’expiration des clés.

    Cliquez sur l’icône à trois points à droite du GL-MT3000 et sélectionnez **Disable key expiry**.

    ![disable key expiry1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/disable_key_expiry1.png){class="glboxshadow"}

    L’étiquette "Expiry disabled" apparaît ensuite.

    ![disable key expiry2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/disable_key_expiry2.png){class="glboxshadow"}

7. Sélectionnez GL-MT3000 comme nœud de sortie pour votre ordinateur portable de voyage.

    Lancez Tailscale sur l’ordinateur portable de voyage. L’icône Tailscale apparaît dans la zone de notification en bas à droite.

    Faites un clic droit sur l’icône, cliquez sur **Exit nodes**, puis sélectionnez **gl-mt3000**.

    ![run exit node5](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/run_exit_node6.png){class="glboxshadow" width=600}

    Désormais, tout le trafic sortant de cet ordinateur portable de voyage passera par GL-MT3000 pour accéder à Internet.

8. Testez la connectivité.

    1. Sur l’ordinateur portable de voyage, ouvrez un navigateur web et consultez [ipcheck.ing](https://ipcheck.ing/){target="_blank"} ou un autre site de vérification d’IP. La page affichera l’adresse IP publique appartenant à votre nœud de sortie Tailscale, confirmant que l’ordinateur portable accède à Internet via ce nœud de sortie, ici le GL-MT3000 situé à Hong Kong.

        ![ip hk](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/ip_hk.png){class="glboxshadow"}

    2. Appuyez sur `Win+R`, saisissez `cmd` pour ouvrir l’invite de commandes, puis exécutez `tracert google.com` afin de tracer les routes du trafic sortant. La sortie de commande liste tous les sauts de routage de votre trafic Internet. Si la configuration est correcte, le premier saut doit afficher `100.79.239.16` (l’adresse IP Tailscale du MT3000), comme illustré ci-dessous, ce qui indique que votre trafic Internet sortant passe par ce routeur.

        ![tracert](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/tracert.png){class="glboxshadow"}

    3. Déconnectez le nœud de sortie pour effectuer un test comparatif.

        Faites un clic droit sur l’icône Tailscale dans la zone de notification en bas à droite, cliquez sur **Exit nodes**, puis sélectionnez **None** pour arrêter d’utiliser le nœud de sortie.

        ![comparative test](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/comparison_test.png){class="glboxshadow" width=600}

        Ouvrez un nouvel onglet de navigateur et consultez [ipcheck.ing](https://ipcheck.ing/){target="_blank"} ou un autre service de vérification d’IP. L’adresse IP publique native de l’ordinateur portable s’affiche alors, ce qui prouve que l’appareil utilise à nouveau sa connexion Internet locale, Boston dans cet exemple.

        ![ip boston](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/run_exit_node/ip_boston.png){class="glboxshadow"}

Pour plus d’informations, consultez [Exit Nodes (route all traffic)](https://tailscale.com/kb/1103/exit-nodes/){target="_blank"}.

## Masquage IP {#ip-masquerading}

**Note** : cette fonction a été introduite avec le firmware v4.9.

Le masquage IP est un mécanisme de masquage des adresses réseau. Lorsque vous activez cette option sur le routeur, les adresses IP sources des paquets provenant des clients LAN sont automatiquement remplacées par l’adresse IP de l’interface Tailscale du routeur. Les autres nœuds du réseau Tailscale identifient ainsi tout le trafic transféré par le routeur de sous-réseau comme provenant du routeur lui-même, et non du client LAN d’origine.

Le masquage IP est recommandé dans les cas suivants :

- Lors de la configuration d’un nœud de sortie personnalisé, si vous préférez ne pas configurer de routes de sous-réseau dans la console d’administration Tailscale et souhaitez que le routeur transfère plus simplement tout le trafic des clients.

- Lorsque vos appareils LAN ne peuvent pas installer Tailscale, mais doivent accéder aux réseaux Tailscale par l’intermédiaire du routeur.

Dans l’exemple ci-dessous, les routeurs GL.iNet GL-BE9300 et GL-MT3000 appartiennent au même Tailnet.

![tailnet](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailnet.png){class="glboxshadow"}

Suivez les étapes ci-dessous pour configurer un **nœud de sortie personnalisé** sur le GL-BE9300.

1. Connectez-vous au panneau d’administration web du GL-BE9300, accédez à **APPLICATIONS** -> **Tailscale**, activez **IP Masquerading**, puis cliquez sur **Apply**.

    ![iP masquerading](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/ip_masquerading.png){class="glboxshadow"}

    Lorsque le masquage IP est activé, il n’est pas nécessaire de configurer les routes de sous-réseau dans la console d’administration Tailscale. Les clients LAN connectés au routeur peuvent accéder directement au réseau Tailscale via l’IP virtuelle Tailscale du routeur.

    Dans cet exemple, le GL-BE9300 (`100.90.133.4`) et le GL-MT3000 (`100.79.239.16`) disposent d’adresses IP virtuelles Tailscale. Si un PC est connecté au GL-BE9300, il peut accéder directement au panneau d’administration web du GL-MT3000 en utilisant l’IP de l’interface Tailscale du GL-BE9300 comme adresse source.

    ![test iP masquerading](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/test_ip_masquerading.png){class="glboxshadow"}

2. Sélectionnez l’appareil à utiliser comme nœud de sortie, par exemple le GL-MT3000 dans cet exemple, puis activez **Run exit node**.

    ![run exit node 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/run_exit_node_1.png){class="glboxshadow"}

    Cliquez ensuite sur **Apply**.

    ![run exit node 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/run_exit_node_2.png){class="glboxshadow"}

3. Dans la console d’administration Tailscale, configurez le GL-MT3000 comme nœud de sortie.

    Cliquez sur l’icône à trois points à droite du GL-MT3000, puis sélectionnez **Edit exit node**.

    ![tailscale exit node 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_1.png){class="glboxshadow"}

    Dans la fenêtre contextuelle, sélectionnez **Allow exit node routing for gl-mt3000**, puis cliquez sur **Save**.

    ![tailscale exit node 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_2.png){class="glboxshadow" width=600}

    Une fois les modifications appliquées, l’étiquette Exit Node sous le GL-MT3000 devient bleue.

    ![tailscale exit node 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/tailscale_exit_node_3.png){class="glboxshadow"}

4. Pour éviter les interruptions de connexion lorsque la clé d’authentification du nœud de sortie expire, vous pouvez activer **Disable Key Expiry**.

    ![disable key expiry 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/disable_key_expiry_1.png){class="glboxshadow"}

    Une fois le réglage appliqué, l’étiquette "Expiry disabled" apparaît sous le GL-MT3000.

    ![disable key expiry 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/disable_key_expiry_2.png){class="glboxshadow"}

5. Revenez au panneau d’administration web du GL-BE9300, accédez à **APPLICATIONS** -> **Tailscale** et activez **Custom Exit Nodes**. Cliquez sur le bouton d’actualisation, sélectionnez l’adresse IP du GL-MT3000 dans le menu déroulant, puis cliquez sur **Apply**.

    ![custom exit nodes 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/tailscale/ip-masquerading/custom_exit_nodes_1.png){class="glboxshadow"}

Après la configuration, les appareils connectés au routeur GL-BE9300 achemineront leur trafic via le nœud de sortie GL-MT3000 pour accéder à Internet, et tout votre trafic Internet semblera provenir de l’emplacement de ce nœud.

---

Vous avez encore des questions ? Consultez notre [forum communautaire](https://forum.gl-inet.com){target="_blank"} ou [contactez-nous](https://www.gl-inet.com/contacts/){target="_blank"}.
