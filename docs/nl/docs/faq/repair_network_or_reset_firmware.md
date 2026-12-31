# How to repair network or factory reset? {#how-to-repair-network-or-factory-reset}

Alle GL.iNet-routers hebben een fysieke resetfunctie, via een resetknop of een gaatje. Beide herstellen de netwerkverbinding of zetten de router terug naar de fabrieksinstellingen.

Gebruik bij modellen met een gaatje een speld, rechtgebogen paperclip of vergelijkbaar hulpmiddel.

Controleer vóór een reset of de router volledig is opgestart. Druk **NIET** direct na het inschakelen op de resetknop, omdat dit de U-Boot-failsafemodus kan activeren.

## Netwerkherstel {#network-repair}

Met deze handeling start je de internetinterface (WAN) opnieuw en herstel je de standaardinstellingen. Bij een Ethernet-WAN-verbinding wordt bijvoorbeeld DHCP weer het verbindingsprotocol. Een ingesteld statisch IP-adres, PPPoE-inloggegevens, aangepaste DNS-instellingen en MTU-waarden worden gewist. De wifi-instellingen, het LAN-IP-adres en de VPN-instellingen blijven behouden.

Houd de Reset-knop **4 seconden** ingedrukt en laat hem dan los.

**Opmerking**:

1. **Over WAN**: De huidige internetverbinding wordt verbroken. Alle VPN-tunnels die de WAN-verbinding gebruiken, worden verbroken, ongeacht of de router als VPN-client of VPN-server werkt. Externe clients moeten mogelijk opnieuw verbinding maken zodra de WAN-verbinding is hersteld. Krijgt de WAN-interface een nieuw IP-adres, werk dan de instellingen bij op externe VPN-clients die een vast IP-adres gebruiken. Clients die DDNS gebruiken, kunnen enkele minuten nodig hebben om opnieuw verbinding te maken.

2. **Over LAN en VLAN**: De aangepaste VLAN-subnetten die in het webbeheerpaneel zijn aangemaakt, worden verwijderd, inclusief hun bridges, DHCP-instellingen, statische DHCP-toewijzingen en bijbehorende firewallregels. Alle fysieke LAN-poorten keren terug naar Main LAN (VLAN 1, ongetagd) en hun aangepaste VLAN-toewijzingen worden gewist. Het IP-adres van Main LAN blijft behouden, maar DHCP wordt opnieuw ingeschakeld met de standaardinstellingen voor de adrespool en de leasetijd.

3. De wifi-instellingen blijven behouden. Was wifi uitgeschakeld, dan wordt het weer ingeschakeld.

4. Je kunt zo ook snel terugkeren naar de routermodus vanuit de AP-, extender-, WDS- of bridgemodus.

## Fabrieksinstellingen herstellen {#factory-reset}

Bij het herstellen van de fabrieksinstellingen worden alle gebruikersinstellingen, aanmeldgegevens (inclusief het beheerderswachtwoord) en logboeken gewist. Het apparaat keert terug naar de oorspronkelijke staat.

**Op modellen zonder touchscreen** kun je de firmware resetten met de Reset-knop of via het webbeheerpaneel.

Bekijk de video of volg de stappen hieronder.

<iframe width="560" height="315" src="https://www.youtube.com/embed/jguDqBWP-Fw" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

- **Methode 1: gebruik de resetknop of de resetopening**

    Houd de resetknop, of een speld in het gaatje, **10 seconden** ingedrukt en laat los om de fabrieksinstellingen te herstellen. Alle gebruikersgegevens worden gewist.

    **Opmerking:** als de fabrieksreset niet werkt, volg je mogelijk de [U-Boot-handleiding](debrick.md) om de router te herstellen.

- **Methode 2: reset de firmware via het webbeheerpaneel**

    Meld je aan bij het webbeheerpaneel en ga naar **SYSTEM** -> **Reset Firmware**. Klik op de knop om de firmware te herstellen.

    **Opmerking:** alle huidige instellingen en gegevens gaan verloren. Het proces duurt ongeveer 2 minuten. Schakel de router hierbij NIET uit.

    ![glinet reset firmware](https://static.gl-inet.com/docs/router/en/4/faq/repair_network_or_reset_firmware/reset_firmware_4.8.png){class="glboxshadow"}

**Bij modellen met een touchscreen** kun je de firmware via het touchscreen, de resetknop of het webbeheerpaneel herstellen.

The following video demonstrates these methods using the Mudi 7 (GL-E5800). The same steps apply to all touchscreen models.

<iframe width="560" height="315" src="https://www.youtube.com/embed/3Kx_StIFLqo" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
<small></small>

---

Heb je nog vragen? Bezoek ons [Community Forum](https://forum.gl-inet.com){target="_blank"} of [neem contact met ons op](https://www.gl-inet.com/contacts/){target="_blank"}.
