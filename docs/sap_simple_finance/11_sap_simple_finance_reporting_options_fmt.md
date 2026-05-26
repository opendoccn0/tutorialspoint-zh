# SAP Simple Finance - 报告选项

* * *

SAP S/4 HANA 提供各种灵活的报告选项。您可以在后端和前端系统中选择不同的报告选项。您可以在 Simple Finance 系统之上执行实时报告。可以使用 SAP BusinessObjects 报告工具（例如 SAP Lumira）完成报告，也可以通过 SQL 或智能业务应用程序进行报告。

您还可以使用嵌入式 BW 支持 Business Suite 中的业务流程，例如财务集成业务规划以及对 SAP BW OLAP 场景的支持。

![SAP BW OLAP](img/591a1a4aa3b85a1d1f344c1b418f4799.png)

以下是 SAP BW 对 HANA Live Views 嵌入式支持的主要优势 -

*   BW系统中的层次结构支持
*   用户管理
*   实时报告 HANA Live 视图
*   即时计算
*   NetWeaver系统中的用户管理

以下是基于收益的性能考虑因素 -

*   可能的 ABAP 代码注入
*   HANA 优化 使用
*   应用服务器上的负载均衡
*   带宽缓存

当您使用 SAP BW 嵌入式选项进行报告时，唯一的缺点是管理 BW 技术堆栈。

## 后端报告选项

![后端报告](img/5e1dbd722d0c61e01390ee656725a514.png)

## 前端报告选项

![前端报告](img/1e900729924594a02153c40cc67977ef.png)

## 需要记住的要点

在 SAP S/4 HANA 报告选项中，上面列表中的 Crystal Reports、Xcelsius、AO 和 BEx 等工具很少，不支持 S/4 HANA 的云部署模型。

大多数工具都具有报告目的所需的单独许可证 - Web Intelligence、Lumira、BO Explorer、AO、BO Explorer、BeX 和 Xcelsius。S/4 HANA 包括有限的运行时许可证以及 Simple Finance for Design Studio 作为前端报告工具。