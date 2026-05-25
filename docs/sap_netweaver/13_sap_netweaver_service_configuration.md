# SAP NetWeaver - 服务配置

* * *

要在本地使用 NetWeaver Business Client，您需要配置后端系统的服务。需要配置不同的服务。

## ICM 中的 HTTP/HTTPS 设置

您必须在 Internet Communication Manager 中配置 HTTP/HTTPS 设置，才能启用 SAP 系统和 Business Client 应用程序之间的通信。

NetWeaver Business Client 使用 HTTP 访问 ABAP 服务器。因此，至少配置一个端口并且该端口应该处于活动状态非常重要。

要配置HTTP服务，**请使用事务SMICM**

![HTTP HTTPS 设置](img/9b3cd09a3be97de011b83b6a6676f9ef.png)

要显示后端系统中配置的服务，请单击“转到”→“服务”

![服务](img/8ddf85d25b21253d0ab8c66d561fcc52.png)

如果 HTTP 或 HTTPS 服务尚不存在或者您想要进行更改，您可以按照路径 - 服务 → 创建或服务 → 更改来创建或编辑服务。

![创建HTTP](img/7537e73cd85456bb2ff0196cc9e42ee8.png)

要激活/停用某项服务，请选择该服务并单击服务 → 激活。

![启用](img/38c3f37ca7b46b7f62b7b022ff652886.png)

## 激活 ICF 中的服务

使用 Internet 通信框架，您可以使用标准协议与 SAP 系统进行通信。为了能够在您的系统中使用 NWBC，您需要使用 SICF 事务（**/sap/bc/nwbc**及其下的组件）在系统上激活 SICF 服务。

**步骤 1** - 要激活服务，请调用**事务：SICF**

![交易SICF](img/5012486a4ae4eb65a16dc1b267c172e2.png)

**步骤 2** - 将层次结构类型设置为服务，然后单击执行 (F8)。

![维护服务](img/6b03914b97f0f2948a264c4d8c1e2ba6.png)

**步骤 3** - 展开 default_host 下的节点。

**步骤 4** - 可以通过向下导航到以下服务树来访问业务客户端的 cockpit 子节点：**default_host/sap/bc/nwbc**

![默认主机](img/5045d48695fe9bde333b393dc1de29d2.png)

**步骤 5** - 选择相关服务节点并选择服务/主机 → 激活。

![服务主机激活](img/ec92053b6504faa8294d9492aecb1107.png)

**步骤 6** - 选择任何服务并单击停用。系统将提示您确认停用。

**步骤 7** - 转到“信息”选项卡，如下面的屏幕截图所示，您可以看到停用的结果。单击“是”即可停用相应的服务。

![停用服务](img/85012438970f994879b9eab32140e19b.png)