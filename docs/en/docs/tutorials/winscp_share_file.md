# Use WinSCP to access your share files {#use-winscp-to-access-your-share-files}

You can use **WinSCP** to access your share files with the file sharing function of **GL-Routers**.

Please set up your **WebDAV** links in our network storage tab. For detailed setup instructions, refer to [Set up WebDAV](../interface_guide/network_storage.md#set-up-webdav)

## Setup links in WinSCP {#setup-links-in-winscp}

After setting up WebDAV, you can go back to the **Share Folders** page of network storage.

![webdav1](https://static.gl-inet.com/docs/router/en/4/tutorials/network_storage/webdav_client/webdav1.png){class="glboxshadow gl-80-desktop"}

Right click the **"..."** icon and copy the HTTPS link.

![webdav2](https://static.gl-inet.com/docs/router/en/4/tutorials/network_storage/webdav_client/webdav2.png){class="glboxshadow"}

Launch WinSCP and select WebDAV, also select the TLS/SSL encryption. Then paste the link to the **Host name**, the port number will automatically change to 6008.

![webdav3](https://static.gl-inet.com/docs/router/en/4/tutorials/network_storage/webdav_client/webdav3.png){class="glboxshadow"}

Input your user name and password, then click save and login, the shared folder will be opened.

![webdav4](https://static.gl-inet.com/docs/router/en/4/tutorials/network_storage/webdav_client/webdav4.png){class="glboxshadow"}

---

Related Articles:

- [Network Storage](../interface_guide/network_storage.md)

Still have questions? Visit our [Community Forum](https://forum.gl-inet.com){target="_blank"} or [Contact us](https://www.gl-inet.com/contacts/){target="_blank"}.
