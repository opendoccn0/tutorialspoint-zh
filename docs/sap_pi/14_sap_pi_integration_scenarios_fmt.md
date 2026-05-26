# SAP PI - 集成场景

要在 SAP PI 中创建集成场景，您需要在 System Landscape Directory 中创建技术和业务系统。

SLD 作为 SAP NetWeaver 应用程序服务器 Java 上的 Java 软件组件 (`SAP JTECHT`) 实施。它基于开放的通用信息模型 (CIM) 标准，由 Distributed Management Task Force, Inc. 在 [www.dmtf.org](http://www.dmtf.org/) 上定义和发布。

SLD 是应用程序组件信息、产品和软件组件以及系统景观数据（技术和业务系统）的中央列表工具。

在 SLD 中，要从业务模型转移到技术模型，您可以使用流程步骤和软件组件之间的关系。

## 如何在SLD中转移软件组件？

当您安装系统架构目录时，会安装初始目录。

从 SAP Market Place，您可以导入更多最新目录。

您还可以根据项目和集成场景导入自己的软件组件和产品。

对于 A2A 场景，使用的是业务系统，并且它们存在于 SLD 中。对于 B2B 场景，您使用业务对象，它们驻留在集成目录中。

### 技术体系

技术系统是系统景观目录（SLD）的一部分，包含有关版本、数据库和补丁级别、操作系统等的信息。

技术系统有不同的模式 -

*   作为ABAP系统
*   AS Java系统
*   独立的Java系统
*   第三者

有不同的导入工具可用于将数据从技术系统传输到 SLD。SAP NetWeaver Administrator 是常见的 SAP AS JAVA > 7.1 导入工具。

### 业务系统

业务系统在SLD中充当发送方和接收方。他们从技术系统继承软件组件作为产品。SLD 中的业务系统不能添加新的软件组件。

使用 SAP AS ABAP，每个客户端都被定义为一个业务系统。在SAP AS Java中，每个技术系统都充当一个业务系统。

![使用 SAP 作为 ABAP](img/f513af4e1263a1e1bf8be851c0af7f5a.png)

![使用 SAP 作为 JAVA](img/cc9e14ec71f9bdbb822b92eac08fd6d9.png)