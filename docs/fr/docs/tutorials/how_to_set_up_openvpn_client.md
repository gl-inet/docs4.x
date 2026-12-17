# Comment configurer un client OpenVPN sur les routeurs GL.iNet {#how-to-set-up-openvpn-client-on-glinet-routers}

Ce tutoriel vous montre comment configurer un client OpenVPN sur les routeurs GL.iNet.

Regardez cette vidéo ou consultez les étapes ci-dessous.

<iframe width="560" height="315" src="https://www.youtube.com/embed/04sW3l6_rDM" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

---

Avant de commencer, assurez-vous d'avoir un abonnement actif auprès d'un fournisseur de services VPN qui prend en charge la configuration manuelle OpenVPN. Si vous ne savez pas comment obtenir le fichier de configuration, consultez [ce guide](../interface_guide/openvpn_client.md#get-configuration-files-from-openvpn-service-providers) ou contactez le service d’assistance de votre fournisseur.

Voici les étapes pour configurer un client OpenVPN via le panneau d'administration web du routeur.

1. Connectez-vous à votre routeur.

    Ouvrez un navigateur web et accédez au panneau d'administration web du routeur (IP par défaut : 192.168.8.1). Connectez-vous avec votre mot de passe administrateur.

    ![log in](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/router-login.jpeg){class="glboxshadow"}

2. Accédez à **VPN** -> **VPN Client Profile** et sélectionnez l’onglet **OpenVPN** en haut à droite. Avec la version v4.8 du firmware ou une version antérieure, accédez à **VPN** -> **OpenVPN Client**.

    Si vous avez un abonnement NordVPN, cliquez sur **NordVPN** pour vous connecter. Sinon, cliquez sur **Add Manually** pour importer les fichiers de configuration OpenVPN.

    ![Vue initiale du client OpenVPN](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/openvpn_client_initial.png){class="glboxshadow"}

    Suivez les instructions ci-dessous correspondant à votre fournisseur de services VPN.

    ??? "NordVPN"

        1. Cliquez sur **NordVPN**.

            ![NordVPN 1](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn1.png){class="glboxshadow"}

        2. Saisissez vos identifiants de service, puis cliquez sur **Save and Continue**.

            Remarque : utilisez les identifiants de service disponibles dans votre tableau de bord sur le site de NordVPN. N’utilisez ni l’adresse e-mail ni le mot de passe de votre compte.

            ![NordVPN 2](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn2.png){class="glboxshadow"}

        3. Sélectionnez les emplacements des serveurs VPN auxquels vous souhaitez vous connecter, puis cliquez sur **Apply**. La liste des fichiers de configuration s’affiche.

            ![NordVPN 3](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn3.png){class="glboxshadow"}

        4. Sélectionnez le serveur VPN auquel vous souhaitez vous connecter, cliquez sur l’icône à trois points à droite, puis sélectionnez **Start**.

            ![NordVPN 4](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/nordvpn4.png){class="glboxshadow"}

    ??? "Autres fournisseurs de services OpenVPN"

        1. Cliquez sur **Add Manually**.

            ![Ajout manuel 1](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual1.png){class="glboxshadow"}

        2. Un groupe est automatiquement créé dans la barre latérale gauche. Donnez-lui un nom descriptif, puis cliquez sur la coche.

            ![Ajout manuel 2](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual2.png){class="glboxshadow"}

        3. Assurez-vous d’avoir téléchargé le fichier de configuration de votre fournisseur de services VPN ainsi que les identifiants, le cas échéant. Si vous ne savez pas comment obtenir le fichier de configuration, consultez [ce guide](../interface_guide/openvpn_client.md#get-configuration-files-from-openvpn-service-providers) ou contactez le service d’assistance de votre fournisseur.

        4. Importez le fichier de configuration téléchargé. Saisissez les identifiants si nécessaire, puis cliquez sur **Apply**.

            ![Ajout manuel 3](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual3.png){class="glboxshadow"}

        5. Cliquez sur l’icône à trois points à droite, puis sur **Start** pour établir la connexion.

            ![Ajout manuel 4](https://static.gl-inet.com/docs/router/en/4/tutorials/set_up_openvpn_client/manual4.png){class="glboxshadow"}

3. Vérifiez la connexion VPN.

    Ouvrez un navigateur web et recherchez votre adresse IP et votre localisation. Si elles correspondent à l'IP du serveur VPN (au lieu de l'IP de votre fournisseur d'accès Internet) et à sa localisation, la connexion VPN est réussie.

---

Vous avez encore des questions ? Visitez notre [Community Forum](https://forum.gl-inet.com){target="_blank"} ou [Contactez-nous](https://www.gl-inet.com/contacts/){target="_blank"}.

