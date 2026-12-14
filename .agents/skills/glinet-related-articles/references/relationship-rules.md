# 强关联判定 {#strong-relationship-criteria}

## 接受条件 {#acceptance-criteria}

同时满足以下条件才接受一对文章：

1. 两篇正文属于所选产品范围，讨论相同具体功能、操作对象或同一任务链，不只是同为 Router、VPN、显示、网络或安全主题。
2. 存在直接互补关系：配置与该配置的故障排查、界面功能与使用该功能的完整教程、明确依赖的前后步骤，或解决同一具体问题的互补方法。
3. 可以分别说明两边读者为何应跳转到对方；收益来自正文中的具体信息。
4. 两篇文章的固件范围、型号、角色、操作系统、显示/输入模式等相关前提没有会误导读者的冲突；具体核对项按产品配置。未说明适用条件不等于普遍兼容。

已有明确的上下文正文链接是有力线索，但仍检查其适用性。关系不传递：A 与 B、B 与 C 相关，不意味着 A 与 C 相关。不得把一个主题簇自动变成完全互链网络。不要设定每篇文章必须有几个 Related Articles。

## Router 的典型情况 {#typical-router-cases}

| 组合 | 判断与必要证据 |
| --- | --- |
| Cellular 配置 ↔ Cellular 故障排查 | 正向候选。核对两篇涉及的 SIM、APN、连接状态和故障排查流程，以及适用固件/设备。配置读者需要诊断失败；排障读者需要核对正确配置。 |
| Tethering 配置 ↔ iPhone tethering failed | 正向候选。两篇需确实涉及 iPhone USB tethering，排查依赖的固件或 iOS 条件需兼容。 |
| WireGuard Server 配置 ↔ WireGuard server is not working | 正向候选。确认都针对同一服务器角色和相应固件，不能混入客户端或第三方服务器专属问题。 |
| Ethernet ↔ Cellular | 同为上网方式不足以成立。只有明确讨论同一 Multi-WAN 切换/组合任务且双向有用时才接受。 |
| OpenVPN ↔ WireGuard | 都属于 VPN 不足以成立；协议名相关性不能替代互补任务证据。 |
| 同一功能的旧版与新版界面 | 版本相近不足以成立，不自动让不适用的旧版变成推荐阅读。 |

## 产品参考示例 {#router-reference-examples}

Router 的 Cellular 示例见 [Router 配置](router.md)。示例仅帮助理解强关联，不设为首次或每轮必查、优先检查或固定候选。实际候选从目标范围内所有文章的内容发现；任何候选进入修改前都须读取当前正文并核对适用条件。源文件位置必须从当前仓库或页面 Edit 链接发现，不从 URL 猜测已存在的文件。

## 关系记录 {#relationship-records}

每对记录以下信息，可使用 JSON 或 Markdown 表格；证据简要摘录或释义，附源码行/章节定位，避免复制整篇文章。

```json
{
  "product": "router",
  "repository": "gl-inet/docs4.x",
  "a": "interface_guide/internet_cellular_v4.10.md",
  "b": "faq/cellular_network_troubleshooting_guide.md",
  "type": "configuration-troubleshooting",
  "evidence_a": {"section": "实际章节名", "summary": "实际配置内容"},
  "evidence_b": {"section": "实际章节名", "summary": "实际排障内容"},
  "benefit_a_to_b": "配置失败后获得针对性诊断步骤",
  "benefit_b_to_a": "排障时核对正确配置及参数前提",
  "compatibility": "填写实际核对到的固件、型号和角色条件",
  "decision": "accept | defer | reject",
  "reason": "本次证据与决定",
  "status": "planned | patched | validated | published"
}
```

上述记录展示结构，不是已完成的扫描结果，运行时填写真实定位和检查结论。仅 `accept` 进入修改计划，`defer` 保留待核实原因，`reject` 记录简短理由便于后续增量复查。

关系唯一键包含仓库和规范化文章对。
