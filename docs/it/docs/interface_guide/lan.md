# LAN {#lan}

**Nota**: Questa pagina si applica al firmware v4.9 e versioni precedenti. Se il dispositivo usa una versione diversa, seleziona la guida corrispondente qui sotto.

<div class="gl-link-select" data-label="Versione del firmware" data-placeholder="Firmware v4.9 e versioni precedenti" markdown="1">

- [Firmware v4.10](subnet.md)
- [Firmware v4.11 e versioni successive](lan_4.11.md)

</div>

---

Sul lato sinistro del pannello di amministrazione web, vai su **NETWORK** -> **LAN**.

La LAN è la rete a cui il dispositivo è connesso quando si collega tramite il Wi-Fi principale o tramite un cavo Ethernet.

Include impostazioni di base, impostazioni del server DHCP e prenotazione degli indirizzi.

## Impostazioni di base {#basic-settings}

Puoi impostare la subnet all'interno degli intervalli di indirizzi privati IPv4: `192.168.0.0/16`, `172.16.0.0/12`, `10.0.0.0/8`.

![lan basic settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan/basic_settings.jpg){class="glboxshadow"}

- **Router IP Address**

    Questo è l'indirizzo da inserire nella barra degli indirizzi del browser per accedere alla pagina di amministrazione del router.

    Per impostazione predefinita è **192.168.8.1**. Puoi modificarlo se entra in conflitto con la tua rete.

- **Netmask**

    Il valore predefinito è **255.255.255.0**. Puoi anche selezionare **255.255.0.0** se hai bisogno di una subnet più ampia con un numero maggiore di indirizzi IP.

- **AP Isolation**

    Questa funzione è disponibile dal firmware v4.5.

    Puoi isolare i dispositivi client in un segmento di rete separato. Questi dispositivi non potranno comunicare con altri dispositivi sulla stessa rete.

    **Nota:** AP Isolation si applica solo ai client Wi-Fi. I dispositivi collegati via cavo sono esclusi.

## Server DHCP {#dhcp-server}

Il **DHCP Server** è abilitato per impostazione predefinita. Il server DHCP assegna automaticamente indirizzi IP e altri parametri di comunicazione a ciascun dispositivo client.

Se il server DHCP è disabilitato, dovrai configurare manualmente le impostazioni di rete dei dispositivi client. Fai clic [qui](../tutorials/manually_configure_static_ip.md) per scoprire come configurare manualmente un IP statico.

Puoi modificare gli indirizzi IP iniziale e finale in base alle tue esigenze, ad esempio se la rete si espande o si riduce, se si verificano conflitti di indirizzi IP oppure se viene modificato l'intervallo della subnet mask.

![dhcp simple settings](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan/dhcp_server.png){class="glboxshadow"}

Se necessario, fai clic su **Advanced** per ulteriori configurazioni.

![dhcp advanced settings 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan/dhcp_advanced_1.png){class="glboxshadow"}

![dhcp advanced settings 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan/dhcp_advanced_2.png){class="glboxshadow"}

- **Lease Time**: il periodo per cui un indirizzo IP assegnato dal DHCP resta valido per un dispositivo.

- **Gateway**: il dispositivo che instrada il traffico tra la rete locale e reti esterne come Internet.

- **DNS Server 1**: il server primario che traduce i nomi di dominio in indirizzi IP.

- **DNS Server 2**: il server secondario usato per la risoluzione dei nomi di dominio se il server DNS primario non è disponibile.

- **LPR Server**: (Line Printer Remote Server) un servizio che gestisce i processi di stampa e consente ai dispositivi di rete di inviare richieste di stampa a stampanti remote. È possibile configurare più porte stampante LPR.

## Prenotazione degli indirizzi {#address-reservation}

Quando specifichi un indirizzo IP riservato per un client all'interno della LAN, il client riceve sempre lo stesso indirizzo IP ogni volta che accede al server DHCP del router. Puoi assegnare indirizzi IP riservati a computer o server che richiedono impostazioni IP permanenti.

**Nota:** i client configurati devono riconnettersi al router per attivare la modifica.

Fai clic su **Add** per riservare un IP.

![Address Reservation 1](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan/address_reservation_1.png){class="glboxshadow"}

Comparirà una finestra pop-up.

![Address Reservation 2](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan/address_reservation_2.png){class="glboxshadow"}

Seleziona il **MAC** dall'elenco a discesa e l'**IP** corrispondente al MAC selezionato verrà compilato automaticamente. Assegna un nome descrittivo, quindi fai clic su **Submit**.

![Address Reservation 3](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan/address_reservation_3.png){class="glboxshadow"}

Dopo aver aggiunto una nuova prenotazione IP, vedrai la pagina mostrata di seguito, il che significa che la configurazione è stata completata con successo.

![Address Reservation 4](https://static.gl-inet.com/docs/router/en/4/interface_guide/lan/address_reservation_4.jpg){class="glboxshadow"}

---

Hai ancora domande? Visita il nostro [Community Forum](https://forum.gl-inet.com){target="_blank"} o [contattaci](https://www.gl-inet.com/contacts/){target="_blank"}.
