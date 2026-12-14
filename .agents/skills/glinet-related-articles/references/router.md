# Router 配置 {#router-configuration}

- 产品标识：`router`
- 英文站点：https://docs.gl-inet.com/router/en/4/
- 源码及当前 PR 所属仓库：https://github.com/gl-inet/docs4.x
- 导航范围：FAQ、Tutorials、Interface Guide 全部英文实质文章，允许同板块或跨板块配对。
- 排除：其他语言、Router 其他板块及旧版站点。
- PR 状态目录：`work/glinet-related-articles/router/prs/<pr-number>/`，由宿主持久化。
- 默认模式：`pr-update`，由当前 PR 新建或更新事件触发，只提交回该 PR 原 head 分支；不创建定时任务。

版本、型号、WAN/LAN、VPN 服务端/客户端角色和网络前提必须匹配。配置指南与针对性故障排查、界面指南与该功能教程可作为候选；Cellular 与 Ethernet 仅同为上网方式、OpenVPN 与 WireGuard 仅同为 VPN 时不成立。

以下仅为强关联判定的参考示例，不是首次或每轮指定检查项：

- https://docs.gl-inet.com/router/en/4/interface_guide/internet_cellular_v4.10/
- https://docs.gl-inet.com/router/en/4/faq/cellular_network_troubleshooting_guide/

配置读者可获得连接失败后的诊断路径；排障读者可核对正确配置与参数前提。若常规扫描发现该文章对，应与其他候选一样读取当前正文并核对适用性。源文件位置从仓库配置或页面 Edit 链接发现，不能仅凭 URL 猜测。
