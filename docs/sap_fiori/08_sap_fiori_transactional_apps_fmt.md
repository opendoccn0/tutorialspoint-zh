# SAP Fiori - 事务性应用程序

* * *

事务性应用程序最重要的功能是 -

*   SAP Fiori 的第一个版本包括 25 个事务应用程序。

*   SAP Fiori 中的事务性应用程序用于执行事务性任务，例如经理-员工事务，例如请假请求、出差请求等。

*   事务性应用程序在 SAP HANA 数据库上运行最佳，但可以与任何具有可接受性能的数据库一起部署。这些应用程序允许用户在移动设备以及台式机或笔记本电脑上运行简单的 SAP 事务。示例 - 请假请求、旅行请求、采购订单。

## 配置

在开始配置 SAP Fiori 事务性应用程序之前，必须安装 SAP Fiori 应用程序的完整基础架构。安装完成后，下一步是配置前端和后端服务器。

### 步骤 1 - SAP Web Dispatcher 的配置

**先决条件**-

*   您已实施 SAP Web Dispatcher 并为多个系统启用它。
*   您已启用单点登录 (`SSO`)

**程序**-

*   配置 SAP Web Dispatcher 以使用 `HTTPS` 请求
*   配置 Web 调度程序端口
*   为 `SAP NetWeaver Gateway` 配置 SAP Web Dispatcher
*   为前端服务器配置 SAP Web Dispatcher
*   定义到所需目标系统的路由规则。

### 步骤 2 - 前端服务器的配置。

### 步骤 3 - 后端服务器的配置。

![配置](img/579d6912103926e2198d1e0771890621.png)

事务性应用程序可以在任何数据库上运行，并且不需要像情况说明书和分析应用程序那样专门运行 HANA 数据库。

### 配置提示

*   SAP 所需的所有注释均已应用。

*   后台系统功能已启动并运行。

*   要将 `SAP NW Gateway` 连接到 `SAP Business suite`，请将后端系统配置为“信任”系统。

*   通过在网关上创建类型 3 `RFC` 目标到后端，将网关服务器配置为受信任系统。

![RFC西北](img/5e64e0df4d7c9b2a9367c443fc48a211.png)

`NetWeaver` 网关配置下已提供更多详细信息。为后端系统创建两个系统别名 - 一个用于后端系统，另一个用于后端流。

### 激活 OData 服务

**T 代码：`SPRO`** → `SAP 参考 IMG`

![显示图像](img/afef1b67bf756fbb34042224c16dbafd.png)

### 激活和维护OData服务

![激活维护OData服务](img/94e76a922a3a7a484be10f79e4d41c49.png)

激活 `Launchpad` 设计器的服务。选择 `Launchpad` 设计器的服务，然后单击`ICF 节点 → 激活`。确保激活这些服务时系统别名应该是本地的。

![激活和维护窗口](img/1337d541a85a2186ce7edf10fac19994.png)

### 激活ICF服务

使用T代码：`SICF`→执行→默认主机→跟随

必须激活这些 `ICF` 服务 -

*   `/sap/public/bc/ui5_ui5`
*   `/sap/public/bc/ui2`
*   `/sap/bc/ui2/start_up`
*   `/sap/bc/ui5_ui5/ui2/launchpage`
*   `/sap/bc/ui5_ui5/ui2/tilechips`

![激活ICF服务](img/406ab7f01b431b6ce4f738058556422f.png)

激活 `OData` 和 `ICF` 服务后，下一步是配置 SAP Fiori `Launchpad`。它包括 -

*   为应用程序设置导航
*   创建目录和图块
*   将目录分配给角色
*   为用户提供启动页面的访问权限

### 配置后端服务器

使用 T 代码：`PFCG`

![SAP PFCG](img/481d6d1e73bf293890b1cc4fcdeeaae9.png)

搜索上述角色。

![角色](img/6480cdaac050000be94cd641f5910d49.png)

您可以检查菜单、权限和用户以查看更多详细信息。返回主服务并单击“复制角色”，然后单击“保存”。

![复制角色](img/d4caf3de514e03febe079e8b14fa8181.png)

![查询窗口](img/1a5e4fe269d5a18b2df407f87276992b.png)