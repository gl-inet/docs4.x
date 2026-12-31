# Hur reparerar jag nätverket eller återställer fabriksinställningarna? {#how-to-repair-network-or-factory-reset}

Alla GL.iNet-routrar har en fysisk återställningsmekanism, antingen en återställningsknapp eller ett hål för en nål. Att trycka på knappen eller föra in en nål i hålet har samma effekt: nätverksanslutningen återställs eller routern återställs till fabriksinställningarna.

På modeller med ett hål använder du en nål, ett uträtat gem eller ett liknande verktyg.

Kontrollera att routern har startat helt innan du återställer den. Tryck **INTE** på återställningsknappen omedelbart efter att strömmen har slagits på, eftersom det kan aktivera U-Boots felsäkra läge.

## Reparera nätverket {#network-repair}

Åtgärden startar om internetgränssnittet (WAN) och återställer dess standardinställningar. Om WAN-anslutningen till exempel använder Ethernet återställs anslutningsprotokollet till DHCP. Eventuella statiska IP-adresser, PPPoE-inloggningsuppgifter, anpassade DNS-inställningar och MTU-värden rensas. Wi-Fi-inställningarna, LAN-IP-adressen och VPN-inställningarna bevaras.

Håll Reset-knappen intryckt i **4 sekunder** och släpp den sedan.

**Obs!**

1. **Om WAN**: Den aktuella internetanslutningen bryts. Alla VPN-tunnlar som använder WAN-anslutningen kopplas från, både när routern fungerar som VPN-klient och när den fungerar som VPN-server. Fjärrklienter kan behöva återansluta när WAN-anslutningen fungerar igen. Om WAN-gränssnittet får en ny IP-adress behöver du uppdatera fjärrklienter vars VPN har konfigurerats med en fast IP-adress. För klienter som använder DDNS kan det ta några minuter att återansluta.

2. **Om LAN och VLAN**: De anpassade VLAN-subnät som skapats i webbadministrationspanelen tas bort, inklusive deras bryggor, DHCP-inställningar, statiska DHCP-bindningar och tillhörande brandväggsregler. Alla fysiska LAN-portar återgår till Main LAN (VLAN 1, otaggat) och deras anpassade VLAN-tilldelningar rensas. IP-adressen för Main LAN bevaras, men DHCP aktiveras igen med standardinställningarna för adresspoolen och lånetiden.

3. Wi-Fi-inställningarna bevaras. Om Wi-Fi var inaktiverat aktiveras det igen.

4. Du kan också använda åtgärden för att snabbt återgå till routerläget från AP-, Extender-, WDS- eller Bridge-läget.

## Återställ till fabriksinställningarna {#factory-reset}

En fabriksåterställning raderar alla användarinställningar, inloggningsuppgifter (inklusive administratörslösenordet) och loggar. Enheten återgår till sitt ursprungliga skick.

**På modeller utan pekskärm** kan du återställa firmware med Reset-knappen eller via webbadministrationspanelen.

Titta på videon eller följ stegen nedan.

<iframe width="560" height="315" src="https://www.youtube.com/embed/jguDqBWP-Fw" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

- **Metod 1: använd återställningsknappen eller återställningshålet**

    Håll återställningsknappen intryckt (eller för in en nål i hålet) i **10 sekunder** och släpp den sedan för att återställa routern till fabriksinställningarna. Alla användardata raderas.

    **Obs!** Om fabriksåterställningen inte fungerar kan du behöva följa [U-Boot-guiden](debrick.md) för att återställa routern.

- **Metod 2: återställ firmware via webbadministrationspanelen**

    Logga in på routerns webbadministrationspanel och gå till **SYSTEM** -> **Reset Firmware**. Klicka på knappen för att återställa firmware.

    **Obs!** Alla aktuella inställningar och data går förlorade. Processen tar cirka 2 minuter. Stäng **INTE** av routern under processen.

    ![glinet reset firmware](https://static.gl-inet.com/docs/router/en/4/faq/repair_network_or_reset_firmware/reset_firmware_4.8.png){class="glboxshadow"}

**På modeller med pekskärm** kan firmware återställas på tre sätt: via pekskärmen, återställningsknappen eller webbadministrationspanelen.

Följande video visar metoderna med Mudi 7 (GL-E5800). Samma steg gäller för alla modeller med pekskärm.

<iframe width="560" height="315" src="https://www.youtube.com/embed/3Kx_StIFLqo" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
<small></small>

---

Har du fortfarande frågor? Besök vårt [communityforum](https://forum.gl-inet.com){target="_blank"} eller [kontakta oss](https://www.gl-inet.com/contacts/){target="_blank"}.
