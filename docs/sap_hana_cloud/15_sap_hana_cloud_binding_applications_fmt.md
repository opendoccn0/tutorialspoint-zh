# SAP HANA Cloud - 绑定应用程序

在 Foundry 空间中创建 SAP HANA Cloud 实例后，您可以使用 BTP cockpit 绑定应用程序。应用程序通常使用架构或 HDI 容器绑定到 HANA 云平台。您可以通过将服务计划分配给数据库来将架构或 HDI 容器分配给应用程序。

要设置架构或 HDI 容器，您需要导航到 `HANA Cloud platform` → `Cloud Foundry Space` → `Services` → `Service Marketplace`。

![试用之家](img/b0d58d64df4d957cc99685a82e312fd3.png)

**注意 -** 设置架构或 HDI 容器的先决条件之一是您拥有企业帐户并在权利下添加了架构或 HDI 共享计划。

![SAP 架构](img/987003ecbf6481667095fe28c1915a4d.png)

## 创建 HDI 容器实例

导航到 Service Market Place 后，选择 `SAP HANA Schemas & HDI Containers` → `Create Instance`。

![SAP 容器](img/d59273b37ea9bc8a16b90e35e3a5c866.png)

接下来是从列表中选择如图所示的服务计划或 HDI 共享服务计划来创建 HDI 容器 → 单击“...”→ 创建。

![HDI容器](img/125eea1a0317eacba62571b8f74d5959.png)

选择计划、空间并提供实例名称 → 下一步。

![基本信息](img/132f9e4340e7931cfc34dcd274a0f71c.png)

根据要求传递参数 → `Next` → `Create`。您将收到一条消息，服务实例创建正在进行中。您可以在实例和订阅页面查看实例及其当前状态。

![参数 SAP](img/62ee6c9529fc0046c661c51de47eac3d.png)

## 检查实例状态

要检查实例状态，请导航到服务下的实例和订阅选项。状态选项卡显示实例创建成功后的状态。

![测试开发](img/f79a394d1be7c644d3206426dc4d1b87.png)

## 绑定应用程序

要通过 SAP HANA 架构和 HDI 容器将您的应用程序绑定到 SAP HANA Cloud 实例，请导航到 `Cloud Foundry Space` → 应用程序，这将显示所选应用程序当前绑定的所有应用程序的列表。

![HTML5应用程序](img/b4386cee726c4d7aa2f9d8c128b1de27.png)

选择服务绑定 → 服务类型选项卡，从目录中选择服务单选按钮，然后选择下一步 → 选择 SAP HANA 架构和 HDI 容器 → 选择服务计划 → 完成。

## 重启应用程序

创建绑定后，您必须重新启动应用程序。导航到 `Cloud Foundry` → 应用程序，然后单击停止。

![测试停止](img/ae87552d1673cbc21ef22ebb5327b676.png)