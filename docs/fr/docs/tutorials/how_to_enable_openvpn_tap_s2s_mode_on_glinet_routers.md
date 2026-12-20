# Comment activer le mode OpenVPN TAP-S2S sur les routeurs GL.iNet ? {#how-to-enable-openvpn-tap-s2s-mode-on-glinet-routers}

Le mode OpenVPN TAP-S2S (site à site) relie les LAN de deux routeurs GL.iNet au moyen d'un tunnel OpenVPN.

TAP-S2S est utile lorsque vous devez :

- Relier deux LAN distincts pour que les appareils de chaque LAN puissent communiquer avec ceux de l'autre.
- Acheminer le trafic Internet du LAN client via le routeur serveur.

Dans ce tutoriel, le **GL-MT6000** sert de routeur serveur OpenVPN et le **GL-X3000** de routeur client OpenVPN.

## TAP-S2S et mode TUN {#tap-s2s-vs-tun-mode}

Dans OpenVPN, TAP utilise un pont Ethernet de couche 2, tandis que TUN utilise le routage IP de couche 3.

Leurs topologies réseau sont les suivantes :

![Topologie réseau TAP-S2S](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/tap_s2s_topology.png){class="glboxshadow"}  
<small>(Topologie réseau TAP-S2S)</small>

![Topologie réseau TUN](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/tun_topology.png){class="glboxshadow"}  
<small>(Topologie réseau TUN)</small>

Le tableau ci-dessous présente les principales différences.

| Comportement | Mode TAP-S2S | Mode TUN |
|---|---|---|
| Accès au panneau d'administration du GL-MT6000 depuis le LAN du GL-X3000 | N'utilise pas d'adresse IP virtuelle | Utilise une adresse IP virtuelle |
| Accès au panneau d'administration du GL-X3000 depuis le LAN du GL-X3000 | Utilise une adresse IP virtuelle | N'utilise pas d'adresse IP virtuelle |
| Accès depuis le LAN du GL-X3000 à un appareil du LAN du GL-MT6000 avec l'IP de l'appareil cible | Accès direct | Routage ou configuration supplémentaire nécessaire |
| Accès à Internet depuis le réseau du GL-X3000 | Le trafic passe par le GL-MT6000 | Le trafic utilise directement la connexion Internet du GL-X3000 |
| Stratégie VPN appliquée au réseau client | La stratégie du GL-MT6000 s'applique | La stratégie du GL-X3000 peut s'appliquer |

Choisissez TAP-S2S si vous avez besoin d'une communication directe entre les deux LAN. Choisissez le mode TUN si vous avez besoin d'un accès VPN routé et de stratégies réseau indépendantes côté client.

## Prérequis {#prerequisites}

Avant de commencer :

- Les deux routeurs doivent utiliser le firmware v4.5 ou une version ultérieure. Pour bénéficier de la meilleure compatibilité et des derniers correctifs, mettez les deux routeurs à jour vers le firmware le plus récent.
- Le routeur serveur doit disposer d'une adresse IP publique.
- Le routeur serveur doit exécuter le serveur OpenVPN.
- Le routeur client doit exécuter le client OpenVPN.
- Assurez-vous que les deux routeurs sont connectés à Internet.

## Configurer le serveur OpenVPN {#set-up-openvpn-server}

1. Connectez-vous au panneau d'administration web du GL-MT6000 et accédez à **VPN** -> **OpenVPN Server**.

2. Sélectionnez **TAP-S2S** comme mode de l'appareil, puis cliquez sur **Apply**.

    ![Sélection du mode TAP-S2S](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/select_mode.png){class="glboxshadow"}

3. Cliquez sur **Export Client Configuration** en bas de la page OpenVPN Server.

    ![Exportation de la configuration client](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/export_config1.jpg){class="glboxshadow"}

    Dans la fenêtre contextuelle, cliquez sur **Export** pour télécharger un fichier de configuration client à utiliser ultérieurement.

    ![Téléchargement de la configuration client](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/export_config2.jpg){class="glboxshadow"}

    !!! Tip "Conseil"

        1. L'adresse affichée ci-dessus est l'adresse du serveur utilisée dans la configuration VPN. Il peut s'agir de l'adresse IP publique du serveur, d'un domaine DDNS ou de l'IP WAN actuelle.

        2. Si l'IP publique de votre serveur change fréquemment, vous pouvez activer DDNS pour utiliser un domaine DDNS comme adresse du serveur.

        3. Depuis le firmware v4.8, vous pouvez choisir l'adresse du serveur parmi l'IP publique, le domaine DDNS et l'IP WAN actuelle. En cas de modification, l'adresse du serveur dans le fichier de configuration est mise à jour simultanément.

4. Cliquez sur **Start** dans l'angle supérieur droit pour démarrer le serveur.

    ![Démarrage du serveur](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/server_start.png){class="glboxshadow"}

## Configurer le client OpenVPN {#set-up-openvpn-client}

1. Connectez-vous au panneau d'administration web du GL-X3000, accédez à **VPN** -> **VPN Client Profile** et sélectionnez l'onglet **OpenVPN** dans l'angle supérieur droit. Avec le firmware v4.8 et les versions antérieures, accédez à **VPN** -> **OpenVPN Client**.

2. Cliquez sur **Add Manually**.

    ![Ajout manuel du client](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_add_manually.png){class="glboxshadow"}

3. Un groupe est créé automatiquement dans la barre latérale gauche. Donnez-lui un nom descriptif et cliquez sur l'icône en forme de coche.

    Téléversez le fichier de configuration dans la zone de téléversement à droite.

    ![Téléversement de la configuration](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/upload_config.png){class="glboxshadow"}

    Attendez que le fichier de configuration soit validé, puis cliquez sur **Apply**.

    ![Application de la configuration téléversée](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/upload_config_apply.png){class="glboxshadow"}

4. Le fichier de configuration est chargé sur ce routeur client. Cliquez sur l'icône à trois points à droite, puis sur **Start** pour établir une connexion.

    ![Établissement de la connexion](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_start.png){class="glboxshadow"}

## Vérifier la connexion {#verify-the-connection}

Une fois la connexion TAP-S2S établie, le LAN principal du routeur client est relié par un pont au LAN du routeur serveur. Les appareils configurés pour obtenir automatiquement une adresse IP devraient recevoir une adresse du serveur DHCP du routeur serveur.

Vous pouvez vérifier la connexion à l'aide des méthodes suivantes.

??? note "Vérifier l'état du VPN"

    Sur le routeur client, accédez à **VPN** -> **VPN Dashboard** et vérifiez que la connexion OpenVPN est active.

??? note "Vérifier l'adresse IP du routeur client"

    L'adresse IP du routeur client change lorsque TAP-S2S est connecté. Pour trouver sa nouvelle adresse IP, connectez-vous au panneau d'administration web du routeur serveur et accédez à **Clients**.

    Repérez le routeur client et vérifiez l'adresse IP qui lui a été attribuée, comme illustré ci-dessous.

    ![Nouvelle adresse IP du client](https://static.gl-inet.com/docs/router/en/4/tutorials/tap_s2s_vs_tun/client_new_ip.png){class="glboxshadow"}

    Dans les situations suivantes, le routeur client retrouve son état réseau précédent et son adresse IP d'origine est rétablie.

    - Le routeur serveur perd sa connexion réseau.
    - Le serveur OpenVPN est désactivé dans le panneau d'administration web du routeur serveur.
    - Le client OpenVPN est désactivé dans le panneau d'administration web du routeur client.

??? note "Vérifier les paramètres réseau d'un appareil connecté"

    Sur un ordinateur connecté au LAN principal du routeur client, vérifiez l'adresse IP, le masque de sous-réseau et la passerelle par défaut.

    L'ordinateur devrait avoir une adresse IP dans le sous-réseau LAN du routeur serveur et utiliser l'adresse IP LAN du routeur serveur comme passerelle par défaut.

    Si l'ordinateur conserve une adresse du sous-réseau d'origine du routeur client, reconnectez-le au réseau ou renouvelez son bail DHCP.

??? note "Tester l'accès entre les deux sites"

    Depuis un appareil connecté au LAN du routeur client, accédez à un appareil du LAN du routeur serveur en utilisant l'adresse IP de l'appareil cible. Par exemple, ouvrez l'interface web d'un NAS ou un autre service local disponible.

    Répétez le test dans l'autre sens pour vérifier l'accès bidirectionnel.

    Vous pouvez également utiliser `ping` si l'appareil cible autorise les requêtes d'écho ICMP. Un échec de ping ne signifie pas nécessairement qu'il existe un problème de VPN, car le pare-feu de l'appareil cible peut bloquer ces requêtes.

## Limitations {#limitations}

TAP-S2S prend uniquement en charge le mode **Global Proxy**. Les stratégies VPN configurées sur le routeur client ne s'appliquent pas lorsque TAP-S2S est activé. Le trafic Internet du réseau client suit la stratégie VPN configurée sur le routeur serveur.

Lorsque le tunnel OpenVPN est établi en mode TAP-S2S, les fonctionnalités suivantes ne sont pas disponibles sur le routeur client :

- VPN server
- AdGuard Home
- Parental Control
- ZeroTier
- Tailscale
- Tor
- Firewall
- Multi-WAN
- LAN
- DNS
- Network Mode
- IPv6
- MAC Address
- Drop-in Gateway
- IGMP Snooping

---

Vous avez encore des questions ? Consultez notre [Forum communautaire](https://forum.gl-inet.com){target="_blank"} ou [contactez-nous](https://www.gl-inet.com/contacts/){target="_blank"}.
