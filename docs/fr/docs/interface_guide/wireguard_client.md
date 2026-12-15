# Configurer le client WireGuard sur les routeurs GL.iNet {#set-up-wireguard-client-on-glinet-routers}

Cette page s’applique au firmware v4.7 et aux versions ultérieures. Si votre appareil utilise une autre version, utilisez le sélecteur ci-dessous pour afficher le guide correspondant.

<div class="gl-link-select" data-label="Version du firmware" data-placeholder="Firmware v4.7 et versions ultérieures" markdown="1">

- [Micrologiciel v4.6 et versions antérieures](wireguard_client_v4.6.md)

</div>

---

WireGuard® est un VPN extrêmement simple, rapide et moderne qui utilise une cryptographie de pointe. Il vise à être plus rapide, plus simple, plus léger et plus pratique qu'IPsec, tout en évitant sa complexité. Il offre également de meilleures performances qu'OpenVPN.

Pour configurer un client WireGuard sur un routeur GL.iNet, regardez cette vidéo ou suivez les étapes ci-dessous.

<iframe width="560" height="315" src="https://www.youtube.com/embed/VIRcjB9k62A" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

---

Dans le panneau d’administration web, accédez à **VPN** -> **VPN Client Profile** et sélectionnez l’onglet **WireGuard** en haut à droite. v4.7 / v4.8 : **VPN** -> **WireGuard Client**

Les routeurs GL.iNet offrent une prise en charge WireGuard intégrée pour les fournisseurs VPN suivants. Si votre abonnement est actif, sélectionnez votre fournisseur VPN ci-dessous pour afficher les instructions.

* [Configurer AzireVPN](#set-up-azirevpn)
* [Configurer Hide.me](#set-up-hideme)
* [Configurer IPVanish](#set-up-ipvanish)
* [Configurer Mullvad](#set-up-mullvad)
* [Configurer NordVPN](#set-up-nordvpn)
* [Configurer PIA (Private Internet Access)](#set-up-pia-private-internet-access)
* [Configurer PureVPN](#set-up-purevpn)
* [Configurer Surfshark](#set-up-surfshark)
* [Configurer Windscribe](#set-up-windscribe)
* [Configurer X-VPN](#set-up-x-vpn)

Si vous êtes abonné à un autre fournisseur de services WireGuard, téléchargez un fichier de configuration depuis son site web, puis importez-le dans votre routeur pour établir la connexion VPN.

* [Configurer manuellement le client WireGuard (autres fournisseurs)](#set-up-wireguard-client-manually-for-other-providers)

## Configurer AzireVPN {#set-up-azirevpn}

[AzireVPN](https://www.azirevpn.com/aff/9x7wisg4){target="_blank"} est un service VPN axé sur la confidentialité, offrant des tunnels sécurisés, modernes et robustes tels que WireGuard.

Regardez cette vidéo pour configurer AzireVPN sur les routeurs GL.iNet via le panneau d'administration web ou l'application mobile.

<iframe width="560" height="315" src="https://www.youtube.com/embed/Ra93wlDIekA" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

Ou suivez les étapes ci-dessous pour configurer AzireVPN via le panneau d'administration web.

Dans le panneau d’administration web, accédez à **VPN** -> **VPN Client Profile** et sélectionnez l’onglet **WireGuard** en haut à droite. Cliquez ensuite sur **AzireVPN**.

1. Saisissez **Username** et **Password**, puis cliquez sur **Save and Continue**. Le système générera des fichiers de configuration pour chaque serveur.

    ![azirevpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn1.png){class="glboxshadow"}

2. Démarrer une connexion.

    Cliquez sur les trois points à côté du serveur souhaité et sélectionnez **Start** pour établir la connexion.

    ![azirevpn start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn2-1.png){class="glboxshadow"}

    Une fois connecté, un point vert apparaîtra à côté du fichier de configuration.

    ![azirevpn connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn2-2.png){class="glboxshadow"}

    Vous pouvez également vérifier les détails de la connexion VPN dans **VPN Dashboard**.

3. Mettre à jour les serveurs.

    Vous pouvez cliquer sur **Update Servers** pour obtenir la liste la plus récente des serveurs disponibles et éviter les échecs de connexion dus à une maintenance ou à l'arrêt de certains serveurs.

    ![azirevpn update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn3.png){class="glboxshadow"}

4. Renouveler l'abonnement.

    Si vous cliquez sur **Go Renew**, vous serez redirigé vers le site officiel afin de renouveler votre abonnement.

    ![azirevpn go renew](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn4.png){class="glboxshadow"}

5. Supprimer les configurations

    Cliquez sur l’engrenage à droite et sélectionnez **Delete Configurations**. Sélectionnez certains fichiers de configuration ou tous les fichiers, puis cliquez sur **Delete**.

    ![azirevpn delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn5.png){class="glboxshadow"}

6. Modifier les identifiants

    Cliquez sur l’engrenage à droite et sélectionnez **Modify Authentication Information**. Vous pouvez modifier vos identifiants ici.

    ![azirevpn edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn6.png){class="glboxshadow"}

7. Se déconnecter

    Cliquez sur l’engrenage à droite et sélectionnez **Logout**. Vous serez déconnecté de votre compte AzireVPN.

    ![azirevpn logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_azirevpn/azirevpn7.png){class="glboxshadow"}

## Configurer Hide.me {#set-up-hideme}

[Site officiel](https://hide.me/en/){target="_blank"}

Dans le panneau d’administration web, accédez à **VPN** -> **VPN Client Profile** et sélectionnez l’onglet **WireGuard** en haut à droite. Cliquez ensuite sur **Hide.me**.

1. Saisissez **Username** et **Password**, puis cliquez sur **Save and Continue**. Le système générera des fichiers de configuration pour chaque serveur.

    ![hideme login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme1.png){class="glboxshadow"}

2. Démarrer une connexion.

    Cliquez sur les trois points à côté du serveur souhaité et sélectionnez **Start** pour établir la connexion.

    ![hideme start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme2-1.png){class="glboxshadow"}

    Une fois connecté, un point vert apparaîtra à côté du fichier de configuration.

    ![hideme connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme2-2.png){class="glboxshadow"}

    Vous pouvez également vérifier les détails de la connexion VPN dans **VPN Dashboard**.

3. Mettre à jour les serveurs.

    Vous pouvez cliquer sur **Update Servers** pour obtenir la liste la plus récente des serveurs disponibles et éviter les échecs de connexion dus à une maintenance ou à l'arrêt de certains serveurs.

    ![hideme update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme3.png){class="glboxshadow"}

4. Supprimer les configurations

    Cliquez sur l’engrenage à droite et sélectionnez **Delete Configurations**. Sélectionnez certains fichiers de configuration ou tous les fichiers, puis cliquez sur **Delete**.

    ![hide.me delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme4.png){class="glboxshadow"}

5. Modifier les identifiants

    Cliquez sur l’engrenage à droite et sélectionnez **Modify Authentication Information**. Vous pouvez modifier vos identifiants ici.

    ![hideme edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme5.png){class="glboxshadow"}

6. Se déconnecter

    Cliquez sur l’engrenage à droite et sélectionnez **Logout**. Vous serez déconnecté de votre compte Hide.me.

    ![hide.me logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_hidemevpn/hideme6.png){class="glboxshadow"}

## Configurer IPVanish {#set-up-ipvanish}

[Site officiel](https://affiliate.ipvanish.com/aff_c?offer_id=1&aff_id=3073){target="_blank"}

Dans le panneau d’administration web, accédez à **VPN** -> **VPN Client Profile** et sélectionnez l’onglet **WireGuard** en haut à droite. Cliquez ensuite sur **IPVanish**.

1. Saisissez **Username** et **Password**, puis cliquez sur **Save and Continue**. Le système générera des fichiers de configuration pour chaque serveur.

    ![ipvanish login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish1.png){class="glboxshadow"}

2. Sélectionner les serveurs.

    Sélectionnez le ou les serveurs auxquels vous souhaitez vous connecter, puis cliquez sur **Apply**.

    ![ipvanish select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish2.png){class="glboxshadow"}

3. Démarrer une connexion.

    Cliquez sur les trois points à côté du serveur souhaité et sélectionnez **Start** pour établir la connexion.

    ![ipvanish start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish3-1.png){class="glboxshadow"}

    Une fois connecté, un point vert apparaîtra à côté du fichier de configuration.

    ![ipvanish connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish3-2.png){class="glboxshadow"}

    Vous pouvez également vérifier les détails de la connexion VPN dans **VPN Dashboard**.

4. Mettre à jour les serveurs.

    Vous pouvez cliquer sur **Update Servers** pour obtenir la liste la plus récente des serveurs disponibles et éviter les échecs de connexion dus à une maintenance ou à l'arrêt de certains serveurs.

    ![ipvanish update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish4.png){class="glboxshadow"}

5. Supprimer les configurations

    Cliquez sur l’engrenage à droite et sélectionnez **Delete Configurations**. Sélectionnez certains fichiers de configuration ou tous les fichiers, puis cliquez sur **Delete**.

    ![ipvanish delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish5.png){class="glboxshadow"}

6. Modifier les identifiants

    Cliquez sur l’engrenage à droite et sélectionnez **Modify Authentication Information**. Vous pouvez modifier vos identifiants ici.

    ![ipvanish edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish6.png){class="glboxshadow"}

7. Se déconnecter

    Cliquez sur l’engrenage à droite et sélectionnez **Logout**. Vous serez déconnecté de votre compte IPVanish.

    ![ipvanish logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_ipvanish/ipvanish7.png){class="glboxshadow"}

## Configurer Mullvad {#set-up-mullvad}

[Mullvad](https://mullvad.net/){target="_blank"} est un service VPN qui vous aide à préserver la confidentialité de votre activité en ligne, de votre identité et de votre localisation.

Dans le panneau d’administration web, accédez à **VPN** -> **VPN Client Profile** et sélectionnez l’onglet **WireGuard** en haut à droite. Cliquez ensuite sur **Mullvad**.

1. Saisissez votre **Account** Mullvad (numéro à 16 chiffres), puis cliquez sur **Save and Continue**. Le système générera des fichiers de configuration pour chaque serveur.

    ![mullvad login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad1.png){class="glboxshadow"}

2. Sélectionner les serveurs.

    Sélectionnez le ou les serveurs auxquels vous souhaitez vous connecter, puis cliquez sur **Apply**.

    ![mullvad select server](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad2.png){class="glboxshadow"}

3. Démarrer une connexion.

    Cliquez sur les trois points à côté du serveur souhaité et sélectionnez **Start** pour établir la connexion.

    ![mullvad start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad3-1.png){class="glboxshadow"}

    Une fois connecté, un point vert apparaîtra à côté du fichier de configuration.

    ![mullvad connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad3-2.png){class="glboxshadow"}

    Vous pouvez également vérifier les détails de la connexion VPN dans **VPN Dashboard**.

4. Mettre à jour les serveurs.

    Vous pouvez cliquer sur **Update Servers** pour obtenir la liste la plus récente des serveurs disponibles et éviter les échecs de connexion dus à une maintenance ou à l'arrêt de certains serveurs.

    ![mullvad update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad4.png){class="glboxshadow"}

5. Renouveler l'abonnement.

    Si vous cliquez sur **Go Renew**, vous serez redirigé vers le site officiel afin de renouveler votre abonnement.

    ![mullvad go renew](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad5.png){class="glboxshadow"}

6. Supprimer les configurations

    Cliquez sur l’engrenage à droite et sélectionnez **Delete Configurations**. Sélectionnez certains fichiers de configuration ou tous les fichiers, puis cliquez sur **Delete**.

    ![mullvad delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad6.png){class="glboxshadow"}

7. Modifier les identifiants

    Cliquez sur l’engrenage à droite et sélectionnez **Modify Authentication Information**. Vous pouvez modifier vos identifiants ici.

    ![mullvad edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad7.png){class="glboxshadow"}

8. Se déconnecter

    Cliquez sur l’engrenage à droite et sélectionnez **Logout**. Vous serez déconnecté de votre compte Mullvad.

    ![mullvad logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_mullvad/mullvad8.png){class="glboxshadow"}

## Configurer NordVPN {#set-up-nordvpn}

[NordVPN](https://go.nordvpn.net/aff_c?offer_id=15&amp;aff_id=12016&amp;url_id=902){target="_blank"} est un service VPN en ligne qui combine rapidité et sécurité.

1. Cliquez [ici](https://my.nordaccount.com/){target="_blank"} pour vous connecter à votre compte web NordVPN.

    ![nordvpn](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn_login.png){class="glboxshadow"}

    Après vous être connecté au Nord Dashboard, cliquez sur **NordVPN** dans le menu de gauche, repérez la section **Access Token**, puis cliquez sur **Get Access token**.

    ![nordvpn token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token1.png){class="glboxshadow"}

    Sur la page suivante, cliquez sur **Generate new token**.

    ![nordvpn token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token2.png){class="glboxshadow"}

    Dans la fenêtre pop-up, sélectionnez la date d'expiration du token, puis cliquez sur **Generate token**.

    ![nordvpn token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token3.png){class="glboxshadow"}

    Le token d'accès s'affichera alors. Copiez-le pour l'utiliser plus tard.

    **Remarque** : le token d'accès ne s'affiche qu'une seule fois. Assurez-vous de le copier et de l'utiliser maintenant. Après avoir fermé cette fenêtre, il ne sera plus visible. Si vous ne l'enregistrez pas, vous devrez générer un nouveau token.

    ![nordvpn token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nord_token4.png){class="glboxshadow"}

2. Dans le panneau d’administration web, accédez à **VPN** -> **VPN Client Profile** et sélectionnez l’onglet **WireGuard** en haut à droite. Cliquez ensuite sur **NordVPN**.

    Saisissez **Token**, puis cliquez sur **Save and Continue**. Le système générera des fichiers de configuration pour chaque serveur.

    ![nordvpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn1.png){class="glboxshadow"}

3. Sélectionner les serveurs.

    Sélectionnez le ou les serveurs auxquels vous souhaitez vous connecter, puis cliquez sur **Apply**.

    ![nordvpn select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn2.png){class="glboxshadow"}

4. Démarrer une connexion.

    Cliquez sur les trois points à côté du serveur souhaité et sélectionnez **Start** pour établir la connexion.

    ![nordvpn start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn3-1.png){class="glboxshadow"}

    Une fois connecté, un point vert apparaîtra à côté du fichier de configuration.

    ![nordvpn connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn3-2.png){class="glboxshadow"}

    Vous pouvez également vérifier les détails de la connexion VPN dans **VPN Dashboard**.

5. Mettre à jour les serveurs.

    Vous pouvez cliquer sur **Update Servers** pour obtenir la liste la plus récente des serveurs disponibles et éviter les échecs de connexion dus à une maintenance ou à l'arrêt de certains serveurs.

    ![nordvpn update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn4.png){class="glboxshadow"}

6. Supprimer les configurations

    Cliquez sur l’engrenage à droite et sélectionnez **Delete Configurations**. Sélectionnez certains fichiers de configuration ou tous les fichiers, puis cliquez sur **Delete**.

    ![nordvpn delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn5.png){class="glboxshadow"}

7. Modifier les identifiants

    Cliquez sur l’engrenage à droite et sélectionnez **Modify Authentication Information**. Vous pouvez actualiser votre jeton NordVPN ici.

    ![nordvpn edit credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn6.png){class="glboxshadow"}

8. Se déconnecter

    Cliquez sur l’engrenage à droite et sélectionnez **Logout**. Vous serez déconnecté de votre compte NordVPN.

    ![nordvpn logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_nordvpn/nordvpn7.png){class="glboxshadow"}

## Configurer PIA (Private Internet Access) {#set-up-pia-private-internet-access}

[Site officiel](https://privateinternetaccess.com/offer/GLiNET_71dx4t8bl){target="_blank"}

Dans le panneau d’administration web, accédez à **VPN** -> **VPN Client Profile** et sélectionnez l’onglet **WireGuard** en haut à droite. Cliquez ensuite sur **PIA**.

1. Saisissez **Username** et **Password**, puis cliquez sur **Save and Continue**. Le système générera des fichiers de configuration pour chaque serveur.

    ![pia login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia1.png){class="glboxshadow"}

2. Sélectionner les serveurs.

    Sélectionnez le ou les serveurs auxquels vous souhaitez vous connecter, puis cliquez sur **Apply**.

    ![pia select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia2.png){class="glboxshadow"}

3. Démarrer une connexion.

    Cliquez sur les trois points à côté du serveur souhaité et sélectionnez **Start** pour établir la connexion.

    ![pia start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia3-1.png){class="glboxshadow"}

    Une fois connecté, un point vert apparaîtra à côté du fichier de configuration.

    ![pia connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia3-2.png){class="glboxshadow"}

    Vous pouvez également vérifier les détails de la connexion VPN dans **VPN Dashboard**.

4. Mettre à jour les serveurs.

    Vous pouvez cliquer sur **Update Servers** pour obtenir la liste la plus récente des serveurs disponibles et éviter les échecs de connexion dus à une maintenance ou à l'arrêt de certains serveurs.

    ![pia update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia4.png){class="glboxshadow"}

5. Supprimer les configurations

    Cliquez sur l’engrenage à droite et sélectionnez **Delete Configurations**. Sélectionnez certains fichiers de configuration ou tous les fichiers, puis cliquez sur **Delete**.

    ![pia delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia5.png){class="glboxshadow"}

6. Modifier les identifiants

    Cliquez sur l’engrenage à droite et sélectionnez **Modify Authentication Information**. Vous pouvez modifier vos identifiants ici.

    ![pia edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia6.png){class="glboxshadow"}

7. Se déconnecter

    Cliquez sur l’engrenage à droite et sélectionnez **Logout**. Vous serez déconnecté de votre compte PIA.

    ![pia logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_pia/pia7.png){class="glboxshadow"}

## Configurer PureVPN {#set-up-purevpn}

[Site officiel](https://billing.purevpn.com/aff.php?aff=35535){target="_blank"}

[Essai gratuit PureVPN de 15 jours](https://purevpn.com/refer-a-friend-v2?referrer=bEZTci9KcmtQSTFPbXlPak03NWtENWZaL1BHNENlR0JOMzV6RURhWFhSOD0=){target="_blank"}

1. Cliquez [ici](https://www.purevpn.com/){target="_blank"} pour vous connecter à votre tableau de bord PureVPN.

    ![purevpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn_login.png){class="glboxshadow"}

    Après vous être connecté, cliquez sur **Subscriptions** dans le menu de gauche, faites défiler vers le bas pour trouver vos **credentials**. Copiez le nom d'utilisateur et le mot de passe pour une utilisation ultérieure.

    ![purevpn credentials](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn_credentials.png){class="glboxshadow"}

2. Dans le panneau d’administration web, accédez à **VPN** -> **VPN Client Profile** et sélectionnez l’onglet **WireGuard** en haut à droite. Cliquez ensuite sur **PureVPN**.

    Saisissez le **Username** et le **Password** copiés, puis cliquez sur **Save and Continue**.

    ![purevpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn1.png){class="glboxshadow"}

    Le système générera tous les fichiers de configuration disponibles.

    ![purevpn config files](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn2.png){class="glboxshadow"}

3. Démarrer une connexion.

    Cliquez sur les trois points à côté du serveur souhaité et sélectionnez **Start** pour établir la connexion.

    ![purevpn start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn3-1.png){class="glboxshadow"}

    Une fois connecté, un point vert apparaîtra à côté du fichier de configuration.

    ![purevpn connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn3-2.png){class="glboxshadow"}

    Vous pouvez également vérifier les détails de la connexion VPN dans **VPN Dashboard**.

4. Mettre à jour les serveurs.

    Vous pouvez cliquer sur **Update Servers** pour obtenir la liste la plus récente des serveurs disponibles et éviter les échecs de connexion dus à une maintenance ou à l'arrêt de certains serveurs.

    ![purevpn update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn4.png){class="glboxshadow"}

5. Supprimer les configurations

    Cliquez sur l’engrenage à droite et sélectionnez **Delete Configurations**. Sélectionnez certains fichiers de configuration ou tous les fichiers, puis cliquez sur **Delete**.

    ![purevpn delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn5.png){class="glboxshadow"}

6. Modifier les identifiants

    Cliquez sur l’engrenage à droite et sélectionnez **Modify Authentication Information**. Vous pouvez modifier vos identifiants ici.

    ![purevpn edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn6.png){class="glboxshadow"}

7. Se déconnecter

    Cliquez sur l’engrenage à droite et sélectionnez **Logout**. Vous serez déconnecté de votre compte PureVPN.

    ![purevpn logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_purevpn/purevpn7.png){class="glboxshadow"}

## Configurer Surfshark {#set-up-surfshark}

[Site officiel](https://get.surfshark.net/aff_c?offer_id=926&aff_id=1400){target="_blank"}

Dans le panneau d’administration web, accédez à **VPN** -> **VPN Client Profile** et sélectionnez l’onglet **WireGuard** en haut à droite. Cliquez ensuite sur **Surfshark**.

1. Saisissez **Username** et **Password**, puis cliquez sur **Save and Continue**. Le système générera des fichiers de configuration pour chaque serveur.

    ![surfshark login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark1.png){class="glboxshadow"}

2. Sélectionner les serveurs.

    Sélectionnez le ou les serveurs auxquels vous souhaitez vous connecter, puis cliquez sur **Apply**.

    ![surfshark select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark2.png){class="glboxshadow"}

3. Démarrer une connexion.

    Cliquez sur les trois points à côté du serveur souhaité et sélectionnez **Start** pour établir la connexion.

    ![surfshark start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark3-1.png){class="glboxshadow"}

    Une fois connecté, un point vert apparaîtra à côté du fichier de configuration.

    ![surfshark connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark3-2.png){class="glboxshadow"}

    Vous pouvez également vérifier les détails de la connexion VPN dans **VPN Dashboard**.

4. Mettre à jour les serveurs.

    Vous pouvez cliquer sur **Update Servers** pour obtenir la liste la plus récente des serveurs disponibles et éviter les échecs de connexion dus à une maintenance ou à l'arrêt de certains serveurs.

    ![surfshark update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark4.png){class="glboxshadow"}

5. Actualiser.

    Si vous ne pouvez pas vous connecter au serveur VPN, cliquez sur **Refresh** pour actualiser la clé publique.

    ![surfshark refresh](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark5.png){class="glboxshadow"}

6. Supprimer les configurations

    Cliquez sur l’engrenage à droite et sélectionnez **Delete Configurations**. Sélectionnez certains fichiers de configuration ou tous les fichiers, puis cliquez sur **Delete**.

    ![surfshark delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark6.png){class="glboxshadow"}

7. Modifier les identifiants

    Cliquez sur l’engrenage à droite et sélectionnez **Modify Authentication Information**. Vous pouvez modifier vos identifiants ici.

    ![surfshark edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark7.png){class="glboxshadow"}

8. Se déconnecter

    Cliquez sur l’engrenage à droite et sélectionnez **Logout**. Vous serez déconnecté de votre compte Surfshark.

    ![surfshark logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_surfshark/surfshark8.png){class="glboxshadow"}

## Configurer Windscribe {#set-up-windscribe}

[Site officiel](https://windscribe.com/yo/1u2h9ndl){target="_blank"}

Dans le panneau d’administration web, accédez à **VPN** -> **VPN Client Profile** et sélectionnez l’onglet **WireGuard** en haut à droite. Cliquez ensuite sur **Windscribe**.

1. Saisissez **Username** et **Password**, puis cliquez sur **Save and Continue**. Le système générera des fichiers de configuration pour chaque serveur.

    ![windscribe login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe1.png){class="glboxshadow"}

2. Sélectionner les serveurs.

    Sélectionnez le ou les serveurs auxquels vous souhaitez vous connecter, puis cliquez sur **Apply**.

    ![windscribe select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe2-1.png){class="glboxshadow"}

    Vous obtiendrez ensuite une liste de fichiers de configuration correspondant au serveur sélectionné.

    ![windscribe config files](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe2-2.png){class="glboxshadow"}

3. Démarrer une connexion.

    Cliquez sur les trois points à côté du serveur souhaité et sélectionnez **Start** pour établir la connexion.

    ![windscribe start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe3-1.png){class="glboxshadow"}

    Une fois connecté, un point vert apparaîtra à côté du fichier de configuration.

    ![windscribe connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe3-2.png){class="glboxshadow"}

    Vous pouvez également vérifier les détails de la connexion VPN dans **VPN Dashboard**.

4. Mettre à jour les serveurs.

    Vous pouvez cliquer sur **Update Servers** pour obtenir la liste la plus récente des serveurs disponibles et éviter les échecs de connexion dus à une maintenance ou à l'arrêt de certains serveurs.

    ![windscribe update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe4.png){class="glboxshadow"}

5. Actualiser.

    Si vous ne pouvez pas vous connecter au serveur VPN, cliquez sur **Refresh** pour actualiser la clé publique.

    ![windscribe refresh](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe5.png){class="glboxshadow"}

6. Supprimer les configurations

    Cliquez sur l’engrenage à droite et sélectionnez **Delete Configurations**. Sélectionnez certains fichiers de configuration ou tous les fichiers, puis cliquez sur **Delete**.

    ![windscribe delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe6.png){class="glboxshadow"}

7. Modifier les identifiants

    Cliquez sur l’engrenage à droite et sélectionnez **Modify Authentication Information**. Vous pouvez modifier vos identifiants ici.

    ![windscribe edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe7.png){class="glboxshadow"}

8. Se déconnecter

    Cliquez sur l’engrenage à droite et sélectionnez **Logout**. Vous serez déconnecté de votre compte Windscribe.

    ![windscribe logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_windscribe/windscribe8.png){class="glboxshadow"}

## Configurer X-VPN {#set-up-x-vpn}

[Site officiel](https://xvpn.io/){target="_blank"}

**Note** : X-VPN est intégré aux routeurs GL.iNet à partir du firmware v4.11.

1. Obtenez d'abord le token X-VPN sur le site officiel.

    Cliquez [ici](https://xvpn.io/login){target="_blank"} pour vous connecter à votre compte web X-VPN.

    ![xvpn login](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn1.png){class="glboxshadow"}

    Après connexion, cliquez sur **Settings** dans le menu de gauche. Recherchez **Login Token**, puis cliquez sur **Generate**.

    ![xvpn settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn2.png){class="glboxshadow"}

    La page génère un token valable 15 minutes. Copiez le token pour l'utiliser plus tard.

    ![xvpn generate token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn3.png){class="glboxshadow"}

2. Dans le panneau d’administration web, accédez à **VPN** -> **VPN Client Profile** et sélectionnez l’onglet **WireGuard** en haut à droite. Cliquez ensuite sur **X-VPN**.

    ![xvpn enter token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn4.png){class="glboxshadow"}

    Saisissez le token et cliquez sur **Save and Continue**.

    ![xvpn enter token](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn5.png){class="glboxshadow"}

3. Sélectionnez les serveurs auxquels vous souhaitez vous connecter, puis cliquez sur **Apply**.

    ![xvpn select servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn6.png){class="glboxshadow"}

    Vous obtenez ensuite la liste des fichiers de configuration correspondant aux serveurs sélectionnés.

    ![xvpn config files](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn7.png){class="glboxshadow"}

4. Démarrez une connexion.

    Cliquez sur les trois points à côté du serveur souhaité et sélectionnez **Start** pour établir la connexion.

    ![xvpn start](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn8.png){class="glboxshadow"}

    Une fois la connexion établie, un point vert apparaît à côté du fichier de configuration.

    ![xvpn connected](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn9.png){class="glboxshadow"}

    Vous pouvez également consulter les détails de la connexion VPN, créer et gérer les tunnels VPN et les stratégies dans le **VPN Dashboard**.

5. Mettez à jour les serveurs.

    Cliquez sur **Update Servers** pour obtenir la dernière liste de serveurs disponibles et éviter les échecs de connexion dus à une maintenance ou à l'arrêt de serveurs.

    ![xvpn update servers](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn10.png){class="glboxshadow"}

6. Renouvelez l'abonnement.

    Si vous cliquez sur **Go Renew**, vous êtes redirigé vers le site officiel pour renouveler votre abonnement.

    ![xvpn renew](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn11.png){class="glboxshadow"}

7. Supprimez des configurations.

    Cliquez sur l'icône d'engrenage à droite et sélectionnez **Delete Configurations** pour supprimer des fichiers de configuration spécifiques ou tous les fichiers en un clic.

    ![xvpn delete](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn12.png){class="glboxshadow"}

8. Modifiez les informations d'authentification.

    Cliquez sur l'icône d'engrenage à droite et sélectionnez **Modify Authentication Information** pour modifier votre token de connexion si nécessaire.

    ![xvpn edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn13.png){class="glboxshadow"}

    ![xvpn edit credential](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn14.png){class="glboxshadow" width="600"}

9. Déconnectez-vous.

    Cliquez sur l'icône d'engrenage à droite et sélectionnez **Logout** pour vous déconnecter si nécessaire. Les identifiants du compte, la clé publique associée, la clé privée et les fichiers de configuration stockés sur le routeur seront supprimés. Procédez avec prudence.

    ![xvpn logout](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_xvpn/xvpn15.png){class="glboxshadow"}

## Configurer manuellement le client WireGuard (autres fournisseurs) {#set-up-wireguard-client-manually-for-other-providers}

Si vous êtes abonné à un autre fournisseur de services WireGuard, téléchargez un fichier de configuration depuis son site web, puis suivez les étapes ci-dessous pour configurer le client WireGuard. Si vous ne savez pas comment télécharger les fichiers de configuration, consultez [ce guide](../tutorials/how_to_get_configuration_files_from_wireguard_service_providers.md) ou contactez son assistance.

Dans le panneau d’administration web, accédez à **VPN** -> **VPN Client Profile** et sélectionnez l’onglet **WireGuard** en haut à droite. v4.7 / v4.8 : **VPN** -> **WireGuard Client**

1. Cliquez sur **Add Manually**.

    ![add manually](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/add_manually.png){class="glboxshadow"}

2. Le système créera un groupe dans la barre latérale gauche.

    ![add a new group](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/create_a_group.png){class="glboxshadow"}

3. Donnez au groupe un nom explicite (par ex. `azirevpn`). Téléversez ensuite un fichier de configuration (formats pris en charge : zip, tar, gz, conf, txt) ou ajoutez manuellement les détails de configuration sous forme de texte.

    ![set the new group name](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/set_a_name.png){class="glboxshadow"}

    1. **Téléverser un fichier de configuration**.

        Cliquez dans la zone de téléversement pour importer votre fichier de configuration WireGuard, puis cliquez sur **Apply**.

        ![upload profile](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/upload_configuration_file.png){class="glboxshadow"}

        ![after upload profile](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/upload_configuration_file_apply.png){class="glboxshadow"}

    2. **Ajouter manuellement une configuration**.

        Cliquez sur **Manually Add Configuration** en bas de la zone de téléversement.

        ![add wireguard by text](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/manually_add_configuration.png){class="glboxshadow"}

        Donnez un nom explicite, puis collez la configuration dans la zone de texte. Cliquez ensuite sur **Apply**.

        ![add wireguard by text](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/text_mode.png){class="glboxshadow"}
        <small>(Mode texte)</small>

        Si vous souhaitez vérifier chaque élément, vous pouvez passer en mode Item et vérifier les détails de la configuration. Cliquez ensuite sur **Apply**.

        ![add wireguard by item mode](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/item_mode.png){class="glboxshadow"}
        <small>(Mode Item)</small>

4. Cliquez sur l'icône à trois points située à droite pour démarrer la connexion.

    ![start the profile](https://static.gl-inet.com/docs/router/en/4/interface_guide/wireguard_client/set_up_wireguard_client/start_edit_delete.png){class="glboxshadow"}

    Une fois connecté, un point vert apparaîtra à côté du fichier de configuration.

    Vous pouvez également vérifier les détails de la connexion VPN dans **VPN Dashboard**.

## Configurer le client WireGuard via l'application mobile {#set-up-wireguard-client-via-mobile-app}

Vous pouvez également configurer un client WireGuard via l'[application mobile](https://www.gl-inet.com/app/#download-app-glinet).

L'application mobile intègre certains fournisseurs de services WireGuard, tels que AzireVPN, Mullvad VPN, OVPN, StrongVPN et PIA VPN. Vous pouvez facilement configurer un client WireGuard en saisissant les identifiants du service WireGuard auquel vous êtes abonné.

Installez l'application et suivez les instructions affichées à l'écran selon vos besoins.

## Configurer un serveur WireGuard sur un routeur GL.iNet {#set-up-wireguard-server-on-glinet-router}

Vous ne souhaitez pas vous abonner à un service VPN tiers ? Vous pouvez acheter deux routeurs GL.iNet : configurer l'un comme serveur WireGuard et l'autre comme client WireGuard.

Cette configuration est particulièrement adaptée si votre FAI domestique fournit une IP publique et que vous souhaitez vous connecter à votre réseau domestique via VPN lorsque vous êtes absent, afin d'assurer la sécurité et l'accès aux ressources du réseau interne. Cela évite le coût et les contraintes d'un abonnement continu à des services VPN commerciaux.

Pour la configuration du serveur WireGuard, veuillez consulter [ce guide](wireguard_server.md).

---

WireGuard® est une marque déposée de Jason A. Donenfeld.

---

Vous avez encore des questions ? Consultez notre [forum communautaire](https://forum.gl-inet.com){target="_blank"} ou [contactez-nous](https://www.gl-inet.com/contacts/){target="_blank"}.
