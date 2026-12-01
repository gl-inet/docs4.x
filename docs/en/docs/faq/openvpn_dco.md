# OpenVPN DCO {#openvpn-dco}

OpenVPN DCO (Data Channel Offload) is an acceleration feature of OpenVPN. When both ends of a tunnel support it, the encryption and decryption of data packets are handled inside the kernel instead of in the user-space OpenVPN process, which greatly improves VPN throughput and reduces CPU usage.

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
| Packet copies        | Kernel <-> user space, one copy per packet | Minimal, handled inside the kernel          |
| Multi-core usage     | Single-threaded, limited to one CPU core   | Parallel, spread across multiple CPU cores  |
| Data channel cipher  | AES-GCM, CHACHA20-POLY1305 (AEAD)          | AES-GCM, CHACHA20-POLY1305 (AEAD, unchanged)|
| Typical throughput   | Hundreds of Mbps                           | Up to several Gbps, depending on hardware   |

OpenVPN DCO requires **OpenVPN 2.6.0 or later** and a matching DCO kernel module. If the configuration contains an option that cannot coexist with DCO — for example compression — OpenVPN automatically disables DCO and falls back to the classic user-space data channel. The tunnel keeps working, only the acceleration is lost.

## 2. OpenVPN DCO on GL.iNet routers {#2-openvpn-dco-on-glinet-routers}

### 2.1 Benifits {#21-benifits}

On a GL.iNet router, OpenVPN DCO is a firmware-level feature, not an extra package you install. Once the router runs a firmware that includes it and the peer device supports OpenVPN DCO as well (which usually requires **OpenVPN 2.6.0 or later**), the VPN works in kernel-accelerated mode. See [3.3 Compatibility check](#33-compatibility-check) for the full requirements.

The benefits are:

* **Much higher OpenVPN throughput.** Depending on the model, OpenVPN speed can reach several hundred Mbps and up to 1.5 Gbps, which makes OpenVPN practical on gigabit broadband.

* **Lower CPU load and lower latency.** Encryption no longer occupies the whole CPU, so the router stays responsive and other features (Wi-Fi, ad blocking, traffic statistics) are not affected.

* **Better stability for long sessions.** Kernel-space processing avoids the bottlenecks of the user-space process under heavy traffic, which is helpful for site-to-site links and always-on tunnels.

* **Transparent to the user.** No extra configuration is required: existing OpenVPN client and server profiles, certificates and credentials keep working as before.

DCO applies both when the GL.iNet router works as an **OpenVPN client** (connecting to a VPN service or a remote server) and when it works as an **OpenVPN server** (accepting connections from remote clients). 

OpenVPN speed also depends on the peer device. If the other end does not support DCO, the tunnel falls back to the user-space data channel and is limited by that end.

### 2.2 How to enable it {#22-how-to-enable-it}

**No need to enable anything.** On supported models, OpenVPN DCO is built into the firmware and is used automatically.

In practice, enabling DCO means making sure that the router and the tunnel meet **all of the requirements below**:

1. Use a supported model. See [2.3 Supported models](#23-supported-models) for the model list.
2. Upgrade the firmware to v4.8 or later.
3. Set up the OpenVPN client or server as usual in **VPN** -> **OpenVPN Client** or **VPN** -> **OpenVPN Server**. No DCO-related option is needed.
4. Keep the default **AES-256-GCM** cipher, and do not add options that cannot coexist with DCO, such as `compress` or `disable-dco`, to the profile. This is what the default configuration already does: the exported client profile contains `cipher AES-256-GCM` and `auth SHA256`, and no `compress` option.

Once these conditions are met, OpenVPN uses DCO automatically when the tunnel is established:

* When the tunnel starts, OpenVPN checks the conditions described in [3.3 Compatibility check](#33-compatibility-check). This applies in both roles, because the OpenVPN client and the OpenVPN server share one process.
* If all the conditions are met, the data channel is handled by the DCO kernel module.
* If any condition is not met, the tunnel falls back to the user-space data channel and still connects normally.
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

    **Note**: Models marked with ※ support OpenVPN-DCO in Beta firmware v4.8.2 or later.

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
4. Start the tunnel. If both ends meet the conditions in [3.3 Compatibility check](#33-compatibility-check), the data channel is offloaded to the kernel on both sides, and the whole tunnel runs at DCO speed.

Things to keep in mind:

* **DCO is negotiated per tunnel and needs support on both ends.** If only one end supports DCO, the tunnel is still established normally, but it runs in the classic user-space mode. The speed is then limited by the side that does not support DCO.
* **Public VPN services often do not use DCO.** Many commercial providers have not enabled it on their servers. If you use a third-party VPN service, ask the provider; a self-hosted server (for example a GL.iNet router) is the reliable way to get DCO on both ends.
* **Do not modify the exported file.** Adding options such as `compress` or `disable-dco` to the profile will disable DCO for that tunnel.

### 3.3 Compatibility check {#33-compatibility-check}

OpenVPN DCO is actually used only when **all three conditions** below are met. OpenVPN Server and OpenVPN Client share the same process, so the same rules apply whether the device works as a client or as a server.

??? "Condition 1: OpenVPN version is 2.6.0 or above"

    Run the following command on the device:

    ```
    openvpn --version
    ```

    The version number must be **2.6.0 or higher**.

??? "Condition 2: the cipher is AES-GCM or CHACHA20-POLY1305"

    DCO only supports AEAD ciphers. Check the `data-ciphers` / `cipher` setting in the server push or in the client profile:

    ```
    data-ciphers AES-256-GCM:AES-128-GCM:CHACHA20-POLY1305
    ```

    On a GL.iNet router, the default **Encryption Algorithm** is **AES-256-GCM**, and the exported client profile carries it as `cipher AES-256-GCM`, so the default configuration already satisfies this condition. The `auth SHA256` line is only used with non-AEAD ciphers and has no effect on DCO.

    If the tunnel is configured with an old cipher such as AES-256-CBC, DCO is not used.

??? "Condition 3: the configuration has no option that is incompatible with DCO"

    Look at the server push options (server side) or the client profile (`.ovpn` file) and make sure that none of the following exists:

    * `disable-dco`

    * `compress`

    * any other option that cannot coexist with DCO

    If such an option is present, OpenVPN disables DCO automatically.

**Note**:

1. The server and the client are two roles of the same OpenVPN process. The rules above are therefore identical for both roles — checking one side is not enough, both ends of the tunnel must pass all three conditions.  
2. Most GL.iNet models that can be upgraded to firmware v4.8 or later already ship OpenVPN 2.6.0 or above, so in practice this check is mainly used for the device at the other end of the tunnel.

**Quick checklist**

| Check                        | Pass condition                                                    |
| ---------------------------- | ----------------------------------------------------------------- |
| `openvpn --version`          | 2.6.0 or above                                                    |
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