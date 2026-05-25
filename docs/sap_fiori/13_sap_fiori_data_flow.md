# SAP Fiori - 数据流

* * *

SAP Fiori Data Flow 涵盖了用户通过 Launchpad 发出请求时 Fiori 系统环境中的数据流流程。这包括前端服务器和后端服务器中的运行时数据流。

**前端服务器**- Web 服务器和 OData 代理。

**后端服务器**- OData 提供者。

![数据流](img/37d0dc595bbd3ad4b0ea425f0d944120.png)

*   SAP Fiori 使用**HTTP/HTTPS**协议。它是一个请求-响应运行时架构。

*   UI 对象和 Launchpad 数据存储在前端服务器中。调用 Launchpad 时，应用程序通过 OData 服务调用读取 Launchpad 定义。

*   **/UI2/PAGE_BUILDER_PERS**是 Launchpad 的 OData 服务之一。

## Fiori Data Flow 中的前端服务器

*   SAP Fiori 前端服务器充当 Web 服务器 (HTTPS)。

*   它包含所有已注册的 OData 服务，并充当 OData 服务的端点。

*   它还包含 UI 和 Launchpad 对象。

*   所有前端用户都在前端服务器中定义，并为他们分配了正确的角色。

*   为了与后端系统通信，它使用后端系统的别名，并使用可信 RFC 连接与后端服务器交互。

*   Fiori应用程序调用OData服务来获取一些数据。前端服务器中的网关系统知道服务的系统别名，并帮助从后端系统获取数据。

## Fiori数据流中的后端服务器

*   后端服务器包含 SAP Business suite 7，用于 ERP、CRM、SRM、SCM 等关键应用程序。

*   它包含应用程序数据并用于定制应用程序。

*   该系统包含 2 个 OData 类 -

*   模型提供者

*   数据提供者

*   要访问后端系统，在前端服务器上创建的应用程序用户应该具有授权**S_RFCACL**。此权限应分配给 Business suite 中的用户。

![前后端数据流](img/599c5fc73ee3e834c364b61bcd293961.png)

前端服务器到后端服务器之间的连接必须是可信的RFC连接。这意味着后端系统可以验证相同的ID，而无需输入密码。如前所述，用户 ID 应具有**S_RFCACL**授权才能进行可信登录。

用户应在前端服务器中分配 UI 角色，在后端服务器中分配后端角色。

## 如何检查SAP Fiori中的数据流？

转到 Launchpad，右键单击**灰色区域 → Inspect Element**。

![检查元素](img/4dd0a0288dc56293856f0741b11011fb.png)

如果单击**“网络”**选项卡，您将看不到任何内容。现在刷新 Launchpad 浏览器链接并查看对不同服务的调用。

![网络选项卡](img/4eeab6c63d9ee1ceafff2b95d87df14f.png)

OData 服务 URL 链接，在新选项卡中打开。

![O数据网址](img/efcb83ec7a2d69565b5a7a9fbb5c2092.png)

您可以在OData服务详细信息中搜索我的应用程序 -

![我的应用程序](img/896e39d9094caf13493248ba3d158201.png)