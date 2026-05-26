# Bi 4.0 连接到 Hana Views

## 报告工具

`WebI` 和 `Crystal Reports` 是用于报告的最常见的 BI 工具。`WebI` 使用称为 `Universe` 的语义层连接到数据源，这些 `Universe` 用于工具中的报告。这些 `Universe` 是在 `Universe` 设计工具 `UDT` 或信息设计工具 `IDT` 的帮助下设计的。`IDT` 支持启用多源的数据源。但是，`UDT` 仅支持单一源。

用于设计交互式仪表板的主要工具 - `Design Studio` 和 `Dashboard Designer`。`Design Studio` 是用于设计仪表板的未来工具，它通过 `BI` 消费者服务 `BICS` 连接使用 `HANA` 视图。仪表板设计 (`xcelsius`) 使用 `IDT` 通过关系或 `OLAP` 连接使用 `HANA` 数据库中的架构。

`SAP Lumira` 具有直接连接 `HANA` 数据库或从 `HANA` 数据库加载数据的内置功能。`HANA` 视图可以直接在 `Lumira` 中使用以进行可视化和创建故事。

`Office Analysis` 使用 `OLAP` 连接来连接到 `HANA` 信息视图。可以在 `CMC` 或 `IDT` 中创建此 `OLAP` 连接。

![报告工具](img/80aadf1356e26bd0b5cca3424b00fa14.png)

上图中，所有 `BI` 工具都用实线显示，可以使用 `OLAP` 连接直接与 `SAP HANA` 连接和集成。它还描述了需要使用 `IDT` 进行关系连接以连接到 `HANA` 的工具，并以虚线显示。

## 关系连接与 OLAP 连接

这个想法基本上是，如果您需要从表或传统数据库访问数据，那么您的连接应该是关系连接，但如果您的源是应用程序并且数据存储在多维数据集中（多维，如信息多维数据集、信息模型），那么您将使用 `OLAP` 连接。

*   关系连接只能在 `IDT/UDT` 中创建。
*   `OLAP` 可以在 `IDT` 和 `CMC` 中创建。

另一件需要注意的事情是，关系连接总是生成要从报表中触发的 `SQL` 语句，而 `OLAP` 连接通常会创建 `MDX` 语句

## 信息设计工具

在信息设计工具 (`IDT`) 中，您可以使用 `JDBC` 或 `ODBC` 驱动程序创建与 `SAP HANA` 视图或表的关系连接，并使用此连接构建 `Universe` 以提供对仪表板和 `Web Intelligence` 等客户端工具的访问，如上图所示。

您可以使用 `JDBC` 或 `ODBC` 驱动程序创建与 `SAP HANA` 的直接连接。