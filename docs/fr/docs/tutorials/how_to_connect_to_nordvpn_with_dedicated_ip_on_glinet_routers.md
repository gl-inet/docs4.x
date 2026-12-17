# Comment se connecter à NordVPN avec une IP dédiée sur les routeurs GL.iNet ? {#how-to-connect-to-nordvpn-with-a-dedicated-ip-on-glinet-routers}

Cet article présente les étapes pour configurer une connexion NordVPN avec une IP dédiée sur les routeurs GL.iNet.

Les étapes suivantes prennent le Slate AX (GL-AXT1800) comme exemple. Les menus peuvent varier légèrement selon la version du firmware.

1. Connectez-vous à votre compte Nord et vérifiez les détails de l'IP dédiée.

    Comme indiqué ci-dessous, l'IP attribuée est **193.32.211.142** et le serveur est **United Kingdom 1625**.

    ![nordvpn dedicated ip info](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/dedicated_ip_info.png){class="glboxshadow"}

2. Accédez à [https://nordvpn.com/ovpn/](https://nordvpn.com/ovpn/){target="_blank"} et recherchez le fichier de configuration pour **United Kingdom 1625**. Téléchargez le fichier de configuration UDP ou TCP.

    ![download nordvpn dedicated ip info](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/download_dedicated_ip_config.png){class="glboxshadow"}

3. Revenez sur la page de votre compte Nord, allez dans **Manual Setup** et cliquez sur **Set up NordVPN Manually** pour obtenir vos **identifiants de service**.

    ![nordvpn manual setup](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/nordvpn_manual_setup.png){class="glboxshadow"}

    Les identifiants de service se présentent comme suit.

    ![nordvpn manual setup service credential](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/nordvpn_manual_setup_service_credential.png){class="glboxshadow"}

4. Connectez-vous au panneau d’administration web de votre routeur. Accédez à **VPN** -> **VPN Client Profile** et sélectionnez l’onglet **OpenVPN** en haut à droite. Avec la version v4.8 du firmware ou une version antérieure, accédez à **VPN** -> **OpenVPN Client**. Cliquez ensuite sur **Add Manually**.

    ![Ajout manuel](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/add_manually.png){class="glboxshadow"}

5. Un groupe est automatiquement créé dans la barre latérale gauche. Vous pouvez lui donner un nom descriptif. Cliquez ensuite sur l’icône de validation.

    Importez le fichier de configuration téléchargé à l’étape 2, saisissez les identifiants de service obtenus à l’étape 3, puis cliquez sur **Apply**.

    ![Importation du fichier de configuration](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/upload_config_to_router.png){class="glboxshadow"}

6. Cliquez sur l’icône à trois points à droite, puis cliquez sur **Start** pour démarrer la connexion.

    ![Démarrer la connexion](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/start_connection.png){class="glboxshadow"}

    Vous pouvez également accéder à **VPN Dashboard**, sélectionner le fichier de configuration et définir votre stratégie VPN avant d’établir la connexion.

7. Une fois le routeur connecté à NordVPN, ouvrez un navigateur et consultez [whatismyipaddress.com](https://whatismyipaddress.com/){target="_blank"} ou tout autre site permettant de vérifier votre adresse IP. Si l’adresse IP affichée correspond à l’adresse IP dédiée que NordVPN vous a attribuée, la connexion VPN est établie.

    ![Vérifier l’adresse IP](https://static.gl-inet.com/docs/router/en/4/tutorials/connect_to_nordvpn_dedicated_ip/verify_ip_address.png){class="glboxshadow"}

---

Vous avez encore des questions ? Consultez notre [Forum communautaire](https://forum.gl-inet.com){target="_blank"} ou [contactez-nous](https://www.gl-inet.com/contacts/){target="_blank"}.
