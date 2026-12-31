# Comment réparer le réseau ou réinitialiser aux paramètres d'usine ? {#how-to-repair-network-or-factory-reset}

Tous les routeurs GL.iNet sont équipés d'un mécanisme physique de réinitialisation (soit un bouton Reset, soit un trou de réinitialisation). Appuyer sur le bouton ou utiliser le trou de réinitialisation produit le même effet : restaurer la connectivité réseau ou réinitialiser le routeur à ses paramètres d'usine.

Pour les modèles avec un trou de réinitialisation, utilisez une épingle, un trombone déplié ou un outil similaire pour effectuer l'opération.  

Assurez-vous que le routeur a complètement démarré avant d'effectuer une réinitialisation. **N'appuyez PAS** sur le bouton Reset immédiatement après la mise sous tension, car cela peut déclencher le mode failsafe U-Boot.

## Réparation du réseau {#network-repair}

Cette opération redémarre l’interface Internet (WAN) et rétablit ses paramètres par défaut. Par exemple, si votre connexion WAN utilise Ethernet, le protocole repasse à DHCP et l’adresse IP statique, les identifiants PPPoE, le DNS personnalisé et les valeurs MTU sont effacés s’ils étaient configurés. Les paramètres Wi-Fi, l’adresse IP du LAN et les paramètres VPN sont conservés.

Maintenez le bouton Reset enfoncé pendant **4 secondes**, puis relâchez-le.

**Remarque** :

1. **À propos du WAN** : La connexion Internet en cours est interrompue. Tout tunnel VPN utilisant la connexion WAN est déconnecté, que le routeur soit client ou serveur VPN. Les clients distants peuvent devoir se reconnecter une fois la connexion WAN rétablie. Si l’interface WAN obtient une nouvelle adresse IP, mettez à jour les clients VPN distants configurés avec une adresse IP fixe. Les clients utilisant DDNS peuvent mettre quelques minutes à se reconnecter.

2. **À propos du LAN et des VLAN** : Les sous-réseaux VLAN personnalisés créés dans le panneau d’administration web sont supprimés, y compris leurs ponts, paramètres DHCP, associations DHCP statiques et règles de pare-feu associées. Tous les ports LAN physiques reviennent à Main LAN (VLAN 1, non étiqueté) et leurs affectations VLAN personnalisées sont effacées. L’adresse IP de Main LAN est conservée, mais DHCP est réactivé avec les paramètres par défaut de la plage d’adresses et de la durée du bail.

3. Les paramètres Wi-Fi sont conservés, mais le Wi-Fi est réactivé s’il était désactivé.

4. Cette opération permet aussi de revenir rapidement du mode AP, Extender, WDS ou Bridge au mode Router.

## Réinitialisation d’usine {#factory-reset}

Une réinitialisation d’usine efface la configuration utilisateur, les identifiants (y compris le mot de passe administrateur) et les journaux. L’appareil est rétabli dans son état d’origine.

**Sur les modèles sans écran tactile**, vous pouvez réinitialiser le firmware à l’aide du bouton Reset ou du panneau d’administration Web.

Regardez la vidéo ou suivez les étapes ci-dessous.

<iframe width="560" height="315" src="https://www.youtube.com/embed/jguDqBWP-Fw" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

- **Méthode 1 : utiliser le bouton ou l’orifice de réinitialisation**

    Maintenez le bouton Reset enfoncé (ou insérez une épingle dans le trou de réinitialisation) pendant **10 secondes**, puis relâchez-le pour réinitialiser le routeur aux paramètres d'usine. Toutes les données utilisateur seront effacées.

    **Remarque :** Si la réinitialisation d'usine ne fonctionne pas, vous devrez peut-être suivre le [tutoriel U-Boot](debrick.md) pour débricker votre routeur.

- **Méthode 2 : réinitialiser le firmware depuis le panneau d’administration Web**

    Connectez-vous au panneau d'administration Web de votre routeur, puis accédez à **SYSTEM** -> **Reset Firmware**. Cliquez sur le bouton pour réinitialiser le firmware.

    **Remarque :** Tous vos paramètres et données actuels seront perdus. Le processus prendra environ 2 minutes. N'éteignez PAS le routeur pendant ce processus.

    ![glinet reset firmware](https://static.gl-inet.com/docs/router/en/4/faq/repair_network_or_reset_firmware/reset_firmware_4.8.png){class="glboxshadow"}

**Pour les modèles avec écran tactile**, la réinitialisation du firmware peut être effectuée de trois façons : via l’écran tactile, le bouton Reset ou le panneau d’administration web.

La vidéo suivante montre ces méthodes sur le Mudi 7 (GL-E5800). Les mêmes étapes s’appliquent à tous les modèles avec écran tactile.

<iframe width="560" height="315" src="https://www.youtube.com/embed/3Kx_StIFLqo" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen>
</iframe>
<small></small>

---

Vous avez encore des questions ? Consultez notre [forum communautaire](https://forum.gl-inet.com){target="_blank"} ou [contactez-nous](https://www.gl-inet.com/contacts/){target="_blank"}.
