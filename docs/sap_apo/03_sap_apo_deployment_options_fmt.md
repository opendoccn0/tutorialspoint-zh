# SAP APO - 部署选项

---

SAP SCM Server 安装提供 SAP APO 功能模块的所有功能。

在 SAP APO 的附加部署模型中，以下组件可作为 SAP APO 工具的一部分使用：

*   SAP APO - 需求计划，即 `SCM-APO-FCS`
*   SAP APO 供应网络规划，即 `SCM-APO-SNP`
*   SAP APO 生产计划和详细排程，即 `SCM-APO-PPS`
*   SAP APO 全球可用承诺量，即 `SCM-APO-ATP`

**注意** - 在附加部署模型中，以下应用程序组件在 SAP SCM 服务器安装时不可用：

*   服务备件规划，即 `SCM-APO-SPP`
*   维护和服务计划，`SCM-APO-MSP`
*   SAP APO 与供应网络协作 (SNC) 的集成
*   全球可承诺量 (ATP) 与 SAP CRM 集成
*   与面向服务的架构 (SOA) 相关的 SAP APO 服务

## 安装后步骤

执行附加安装后，您需要激活 `/SAPAPO/APO_ON_ERP`。这用于 SAP APO 系统设置。您需要在 SAP ERP 系统上安装 SAP APO 的同一客户端中激活此功能。

在 SAP ERP 系统中，您可以检查 SAP APO 的部署选项，如下图所示。

导航到 SAP ERP 中的 `系统 → 状态` 选项卡。

![地位](img/a933c4f55750afeb46698e42691b4073.png)

在 SAP 系统数据组中的组件信息下。您可以按如下方式识别部署选项：

*   当您看到 `SCMPLUS` 组件时，表示您处于 SCM 服务器系统中，即 SAP APO 的 SCM 服务器部署中。
*   当组件 - `SCMPLUS` 未列出时，表示您处于 ERP 系统中，即 SAP APO 的附加部署模型。您可以使用左侧滑动条在组件列表中向下滚动。
*   选择组件后，您还可以导航到顶部的“详细信息”选项卡来检查该组件的详细信息。

![SAP系统数据](img/0bb1430997e8b0201ebdd9580c21f3f2.png)

![已安装的软件](img/252de3be1b4f74c2b6626bc07c317904.png)