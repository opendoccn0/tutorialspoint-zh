# SAP BEx - 架构

在本章中，我们将详细讨论 SAP Business Explorer 的架构以及如何将其与 SAP BusinessObjects 集成。

## 业务探索者 - 架构

SAP Business Explorer 由多个工具组成，可用于设计查询、执行报告分析、创建 Web 应用程序。BEx Web 分析器、报表设计器和查询设计器使用 SAP NetWeaver BW 系统中的 BI 内容，并使用 BI Consumer Service（也称为 BICS）进行通信。

使用 Business Explorer 开发的内容可以在`NetWeaver Portal`中发布，也可以在复合应用程序中使用。

下图显示了 SAP Business Explorer 套件的功能区域/基本架构 -

![建筑学](img/36d834b20950786231f6bd6e91cec21a.png)

### SAP BEx 架构中的组件

在底部，BW 系统中有 SAP NetWeaver BI 内容。BI 内容以 `InfoProviders` 的 OLAP 多维数据集的形式进行管理。`InfoCube` 被定义为用于 BEx 查询中分析的多维数据集。`InfoCube` 由一组关系表组成，这些表通过逻辑连接来实现星型模式。

您可以将一个或多个 `InfoSource` 或 `InfoProvider` 中的数据添加到 `InfoCube`。它们可作为信息提供者用于分析和报告目的。

### BI 消费者服务 (BICS)

`BICS` 用于将 Business Explorer 查询连接到 SAP NetWeaver BW 系统。在 `IDT` 中创建 OLAP 连接时，您可以使用 `BICS` 连接到 SAP BW 系统。

![BIC S](img/5d315713b12e819d7d528ac74daedce4.png)

接下来是 SAP Business Explorer Suite，其中包含多个用于执行查询分析和设计以及报告格式化的工具。Web 应用程序开发 (WAD) 可用于应用程序开发，并且可使用广播信息将内容发布到门户或复合应用程序上。

BEx 分析器提供了 Excel 集成选项，您可以分析选定的 `InfoProvider` 数据，并通过在 BEx 查询设计器中创建的查询中导航来将其用于规划。

在顶部，您有表示层，用于发布使用 SAP Business Explorer 创建的对象。`NetWeaver Portal` 可用于发布项目，您也可以在复合应用程序中使用它们或使用 Microsoft Excel 进一步分析。

## Business Explorer – 与 BO 集成

您可以将 SAP Business Warehouse 系统与 SAP BusinessObjects 集成，然后 Business Explorer 的使用会增加报告和查询选项。SAP BusinessObjects 提供了一整套分析报告、仪表板和数据可视化工具。

可以执行以下集成 -

*   您可以集成 SAP BusinessObjects Dashboard (Xcelsius) 工具，在 SAP BW 服务器中的 BI 内容之上创建交互式仪表板。

*   还可以将 Crystal Report 与 BW 集成，该 BW 可用于在 BW 内容之上生成基于表单的数据，这些数据可用于打印目的。

*   还可以调用 SAP BusinessObjects BI Launchpad 中使用 BEx Web 应用程序设计器创建的 Web 应用程序，并将其存储和发布到 BO 存储库服务器中。

要将 SAP BW 系统集成到 BusinessObjects 工具，您可以创建到 BEx 查询的 `BICS` 连接。您可以在使用 `BICS` 连接创建 OLAP 连接时选择多维数据集。

![整合BO](img/9fa9296100bd0de3767b1b1a7436d009.png)