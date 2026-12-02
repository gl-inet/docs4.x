# OpenVPN DCO {#openvpn-dco}

OpenVPN DCO (Data Channel Offload) is an acceleration feature of OpenVPN. If a device uses this feature, the encryption and decryption of data packets are handled inside the kernel instead of in the user-space OpenVPN process, which greatly improves VPN throughput and reduces CPU usage on that device.

This article explains what OpenVPN DCO is, how it works on GL.iNet routers, and how to check whether a device from another vendor supports it.

## 1. What is OpenVPN DCO {#1-what-is-openvpn-dco}

An OpenVPN connection consists of two parts:

* **Control channel** – TLS handshake, authentication, key negotiation and session management.

* **Data channel** – encryption, decryption and forwarding of every packet that goes through the tunnel.

Traditionally both parts run in the user-space `openvpn` process. Every packet has to be copied from the kernel to the OpenVPN process, encrypted or decrypted there, then copied back to the kernel and forwarded. This double copy plus a single-threaded processing path is the main reason why OpenVPN throughput is usually limited to a few hundred Mbps, even on fast hardware.

OpenVPN DCO (Data Channel Offload, also written as `ovpn-dco`) moves the **data channel** into the kernel, using a dedicated kernel module. The user-space `openvpn` process keeps only the **control channel** and acts as a control plane application:

* Packets are encrypted, decrypted and forwarded directly in kernel space, without the round trip to the user-space process.

* The work can be spread across multiple CPU cores, so throughput is no longer limited by a single process.

* Cipher suites, certificates, authentication and Perfect Forward Secrecy are unchanged — DCO changes where the packets are processed, not how they are encrypted.

The table below summarizes the difference:

|                      | OpenVPN without DCO                        | OpenVPN with DCO                            |
| -------------------- | ------------------------------------------ | ------------------------------------------- |
| Data channel         | User space (`openvpn` process)             | Kernel space (DCO kernel module)            |
| Control channel      | User space                                 | User space (unchanged)                      |
| Packet copies        | Kernel to user space and back              | Minimal, handled inside the kernel          |
| Multi-core usage     | Single-threaded, limited to one CPU core   | Parallel, spread across multiple CPU cores  |
| Data channel cipher  | AEAD and compatible non-AEAD ciphers       | AEAD only, such as AES-GCM or CHACHA20-POLY1305 |
| Typical throughput   | Hundreds of Mbps                           | Up to several Gbps, depending on hardware   |

OpenVPN DCO requires **OpenVPN 2.6.0 or later** and a matching DCO kernel module. If the configuration contains an option that cannot coexist with DCO — for example compression — OpenVPN automatically disables DCO and falls back to the classic user-space data channel. The tunnel keeps working, only the acceleration is lost.

## 2. OpenVPN DCO on GL.iNet routers {#2-openvpn-dco-on-glinet-routers}

### 2.1 Benefits {#21-benefits}

On a GL.iNet router, OpenVPN DCO is a firmware-level feature, not an extra package you install. Once the router runs a firmware that includes it and the tunnel negotiated with the peer is compatible with DCO, the router handles the data channel in the kernel. See [3.3 Compatibility check](#33-compatibility-check) for the full requirements.

The benefits are:

* **Much higher OpenVPN throughput.** Depending on the model, OpenVPN speed can reach several hundred Mbps and up to 1.5 Gbps, which makes OpenVPN practical on gigabit broadband.

* **Lower CPU load and lower latency.** Encryption no longer occupies the whole CPU, so the router stays responsive and other features (Wi-Fi, ad blocking, traffic statistics) are not affected.

* **Better stability for long sessions.** Kernel-space processing avoids the bottlenecks of the user-space process under heavy traffic, which is helpful for site-to-site links and always-on tunnels.

* **Transparent to the user.** No extra configuration is required: existing OpenVPN client and server profiles, certificates and credentials keep working as before.

DCO applies both when the GL.iNet router works as an **OpenVPN client** (connecting to a VPN service or a remote server) and when it works as an **OpenVPN server** (accepting connections from remote clients). 

OpenVPN speed also depends on the peer device. If the other end does not support DCO, it processes packets in user space, and the tunnel speed is limited by that end.

### 2.2 How to enable it {#22-how-to-enable-it}

**No need to enable anything.** On supported GL.iNet router, OpenVPN DCO is built into the firmware and is used automatically.

In practice, enabling DCO means making sure that the router and the tunnel meet **all of the requirements below**:

1. Use a supported model. See [2.3 Supported models](#23-supported-models) for the model list.
2. Upgrade the firmware to v4.8 or later.
3. Set up the OpenVPN client or server as usual in **VPN** -> **OpenVPN Client** or **VPN** -> **OpenVPN Server**. No DCO-related option is needed.
4. Keep the default **AES-256-GCM** cipher, and do not add options that cannot coexist with DCO, such as `compress` or `disable-dco`, to the profile. This is what the default configuration already does: the exported client profile contains `cipher AES-256-GCM` and `auth SHA256`, and no `compress` option.

Once these conditions are met, OpenVPN uses DCO automatically when the tunnel is established:

* When the tunnel starts, OpenVPN checks the conditions described in [3.3 Compatibility check](#33-compatibility-check). This applies in both roles, because the OpenVPN client and the OpenVPN server share one process.
* If all the conditions are met, the data channel is handled by the DCO kernel module.
* If DCO kernel support is unavailable or the configuration contains a DCO-incompatible option, OpenVPN falls back to the user-space data channel.
* On models without DCO support, or on firmware older than v4.8, OpenVPN always runs in the classic user-space mode. DCO comes with the firmware, so upgrading the firmware is the only way to get it.

### 2.3 Supported models {#23-supported-models}

OpenVPN DCO is available on models that can be upgraded to **firmware v4.8 or later**. These models already ship with **OpenVPN 2.6.0 or above**, which is the minimum version required for DCO.

??? "Supported Models"
    - GL-MT6000 (Fortify)
    - GL-MG1300 (Mango 2)
    - GL-BE14000 (Flint 4)
    - GL-BE10000 (Slate 7 Pro)
    - GL-E5800 (Mudi 7)
    - GL-MT3600BE (Beryl 7)
    - GL-MT5000 (Brume 3)
    - GL-BE6500 (Flint 3e)
    - GL-BE9300 (Flint 3)
    - GL-BE3600 (Slate 7)
    - GL-MT6000 (Flint 2)
    - GL-AX1800 (Flint)
    - GL-X3000 (Spitz AX)
    - GL-XE3000 (Puli AX)
    - GL-MT3000 (Beryl AX)
    - GL-AXT1800 (Slate AX)
    - GL-SFT1200 (Opal)
    - ※ GL-X2000 (Spitz Plus)
    - ※ GL-MT2500/GL-MT2500A (Brume 2)
    - ※ GL-E750/E750V2 (Mudi)

    **Note**: Models marked with ※ support OpenVPN DCO in Beta firmware v4.8.2 or later.

??? "Unsupported Models"

    - GL-B3000 (Marble)
    - GL-A1300 (Slate Plus)
    - GL-MT1300 (Beryl)
    - GL-AR750S (Slate)
    - GL-XE300 (Puli)
    - GL-X750 (Spitz)
    - GL-MT300N-V2 (Mango)
    - GL-AR300M Series (Shadow)
    - GL-B1300 (Convexa-B)
    - GL-X300B (Collie)
    - GL-AP1300 (Cirrus)

## 3. OpenVPN DCO on other devices {#3-openvpn-dco-on-other-devices}

### 3.1 Application scenario {#31-application-scenario}

A common scenario is to use the GL.iNet router as an **OpenVPN server** (at home, in the office, or on a travel router with a public IP), and then import the exported client configuration file into another device that also supports OpenVPN DCO, for example:

* another GL.iNet router, used as the client of the site-to-site or remote-access tunnel;

* a Linux PC, mini PC or x86 server running OpenVPN 2.6.0 or later with the DCO kernel module;

* any other router, NAS or appliance whose firmware ships OpenVPN 2.6.0+ with DCO enabled.

### 3.2 Setup steps {#32-setup-steps}

The steps are the same whichever device you use as the client:

1. On the GL.iNet router, go to **VPN** -> **OpenVPN Server**, generate the configuration, then export the client configuration file.
2. Start the OpenVPN Server.
3. Import this `.ovpn` file (together with the credentials, if any) into the other device.
4. Start the tunnel. Each device checks the conditions in [3.3 Compatibility check](#33-compatibility-check) on its own side, and offloads the data channel to the kernel when they are met.

Things to keep in mind:

* **Each endpoint offloads independently.** A device uses DCO when its own setup and the negotiated tunnel settings are compatible. If the peer does not support DCO, the tunnel is still established normally and the peer simply processes packets in user space; your side keeps its offload, but the overall speed is limited by the side that does not offload.
* **Public VPN services often do not use DCO.** Many commercial providers have not enabled it on their servers. Your router can still offload its own side, but the tunnel speed is then capped by the provider's user-space server. If you want both sides to offload, a self-hosted server (for example a GL.iNet router) is the reliable choice.
* **Do not modify the exported file.** Adding options such as `compress` or `disable-dco` to the profile will disable DCO for that tunnel.

### 3.3 Compatibility check {#33-compatibility-check}

Check the following requirements on each device that will use DCO, whether it works as an OpenVPN client or server.

??? "Condition 1: OpenVPN 2.6.0 or later with matching DCO kernel support"

    Run the following command on the device:

    ```
    openvpn --version
    ```

    The version number must be **2.6.0 or higher**, the OpenVPN build must include DCO support, and a matching DCO kernel module must be available for the running kernel. The version number alone is not sufficient.

    In OpenVPN 2.6, the `[DCO]` marker in the version output indicates that the OpenVPN build includes DCO support; it does not by itself confirm that the kernel module is available or that the tunnel uses DCO.

    On Linux, start the tunnel and check the OpenVPN startup log. A message such as `DCO device tun0 opened` confirms that OpenVPN has opened a DCO interface (the interface name may differ). If the log reports `Kernel support for ovpn-dco missing, disabling data channel offload`, the required kernel support is unavailable and DCO is disabled. Also check for warnings about incompatible options that disable DCO.

??? "Condition 2: the cipher is AES-GCM or CHACHA20-POLY1305"

    DCO only supports AEAD ciphers. Check the `data-ciphers` / `cipher` setting in the server push or in the client profile:

    ```
    data-ciphers AES-256-GCM:AES-128-GCM:CHACHA20-POLY1305
    ```

    On a GL.iNet router, the default **Encryption Algorithm** is **AES-256-GCM**, and the exported client profile carries it as `cipher AES-256-GCM`, so the default configuration already satisfies this condition. The `auth SHA256` line is only used with non-AEAD ciphers and has no effect on DCO.

    If the tunnel is configured with an old cipher such as AES-256-CBC, DCO is not used.

??? "Condition 3: the configuration has no option that is incompatible with DCO"

    Set **Device Mode** to **Tun** on the server and use a matching TUN client profile. Then check the local configuration at each endpoint and any options pushed by the server for settings that disable DCO:

    * `disable-dco`

    * `compress`

    * any other option that cannot coexist with DCO

    If such an option is present, OpenVPN disables DCO automatically.

**Quick checklist**

| Check                        | Pass condition                                                    |
| ---------------------------- | ----------------------------------------------------------------- |
| `openvpn --version`          | 2.6.0 or above                                                    |
| DCO support                  | OpenVPN build includes DCO support and a matching kernel module is available; startup logs confirm DCO use |
| Data cipher                  | AES-GCM or CHACHA20-POLY1305                                      |
| Server push / client profile | No `disable-dco`, no `compress`, no other DCO-incompatible option |

---

Related Articles:

* [OpenVPN Client](https://docs.gl-inet.com/router/en/4/interface_guide/openvpn_client/)
* [OpenVPN Server](https://docs.gl-inet.com/router/en/4/interface_guide/openvpn_server/)
* [OpenVPN data channel offload (official README)](https://github.com/OpenVPN/openvpn/blob/master/README.dco.md){target="_blank"}
* [OpenVPN Data Channel Offload: Unleashing Superior VPN Performance](https://openvpn.net/as-docs/openvpn-dco/#openvpn-data-channel-offload--unleashing-superior-vpn-performance){target="_blank"}

---

Still have questions? Visit our [Community Forum](https://forum.gl-inet.com){target="_blank"} or [Contact us](https://www.gl-inet.com/contacts/){target="_blank"}.
