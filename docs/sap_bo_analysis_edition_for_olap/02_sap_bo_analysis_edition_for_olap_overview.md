# SAP BO 分析 - 概述

* * *

OLAP 分析版是一种 BI 报告工具，您可以使用它连接到 OLAP 数据源。它帮助企业管理者做出决策，并分析业务数据。您创建一个新工作区，然后添加图表和交叉表对象以及 OLAP 数据源以将数据获取到这些对象中。

在 OLAP 的 Analysis 版本中，您可以同时连接到多个数据提供者。例如，您可以拥有一个工作区，其中数据来自 SAP BW 多维数据集，也来自 Microsoft Analysis 多维数据集。

可以使用以下链接通过 Web 浏览器中的 BI Launchpad 访问此工具 -

**http://localhost:8080/BOE/BI**

在上面的链接中，localhost 代表 BI 服务器的名称。当您尝试访问 BI Launchpad 的同一系统上有 BI 服务器时，您可以在 URL 中使用本地主机，否则您必须提及 BI 服务器的名称才能打开 BI Launchpad。

![商业智能启动板](img/98367a4223b2b52c31f573adb3913e36.png)

要打开应用程序，请导航至屏幕顶部的“应用程序”下拉列表。您可以在下拉列表中看到 Analysis Edition for OLAP 工具。

![版本工具](img/56d8a5bec0e82b2eee63e93121ba3b6d.png)

您应该在 SAP BusinessObjects 服务器上安装工具，并建立从本地系统到 BI 平台的连接。您还可以访问 SAP BO Analysis for Microsoft Office，它将 Analysis 与 Microsoft Excel 和 PowerPoint 集成。

![访问工具](img/0ab4f6674af26476b62e1ac2d22a9626.png)

所有连接和分析工作区均在中央管理控制台 (CMC) 中进行管理。您可以通过 Web 将 Analysis 工作区分发给大量用户。

## 什么是 OLAP 数据源？

关系数据源包含一种格式的数据，为了满足业务需求，您需要创建多维产品。OLAP 数据表示各个事务的分层聚合。聚合数据的分析速度比关系数据快得多。

OLAP 数据源还允许数据层次结构，您可以在其中钻取到不同的数据级别。OLAP数据模型也称为**数据立方体**。

![数据立方体](img/5d827b0bbcd83595c4a80d5be964e6f6.png)

使用数据立方体，您可以通过不同的方式分析数据，以满足不同的业务需求。在上面的立方体中，您可以分析 -

*   产品在一年中不同时间的销售情况如何？（按时间划分的产品）

*   产品在各个地区的销售情况如何？（按地区划分的产品）

*   不同时期产品在各个地区的销售情况如何？（按地区和时间划分的产品）