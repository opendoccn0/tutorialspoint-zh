# HANA Live 上的 SAP BW

SAP HANA Live 提高了所有业务套件应用程序的分析质量。不需要 BW 建模或 ABAP 编程，您可以使用开放标准 - `SQL` 和 `MDX` 访问报告框架。

虚拟数据模型的使用隐藏了 SAP 业务套件应用程序的复杂性，并且可以通过数据模型轻松访问数据。虚拟数据模型由以下类型的视图组成。

## 查询视图

它们可直接在基于 `HTML5` 的分析应用程序中使用，或在 `BusinessObjects` 等分析工具中使用。查询视图通常不会在其他视图中重用，并且始终保留在层次结构的顶部。

## 重用视图

这些视图是虚拟数据模型的核心，可以在其他视图中重用。它们并非旨在直接用于其他分析工具 - `Business Objects`。

## 私人景观

它们基于数据库表、其他私有视图或重用视图。它们不包含任何明确的业务场景，因此它们不被归类为重用视图，因此不能与其他视图一起使用。

## HANA 实时架构

SAP HANA Live 虚拟数据模型是在 `SAP Business suite` 表的基础上设计的。虚拟数据模型提供的数据可以使用基于 `HTML5` 的应用程序或 `SAP BusinessObjects` 等分析工具来使用。

以下是 SAP HANA Live 架构的图示。

![HANA 实时架构](img/b1d1f9ce04919e7fa486bea73db27bbd.png)

SAP HANA Live 中的所有报告均基于底层计算引擎和来自 `SAP Business suite` 应用程序的实时数据，因此无需等待数据加载。

如果客户想要创建新的报告来增强现有报告，他们只需更改虚拟数据模型或创建新的 HANA 模型即可快速支持报告开发。

![创建新报告](img/c406d77f09a10ac469f1a0e7d2fe7f02.png)

## SAP HANA Live 的技术系统架构

以下两种方法可用于在 `SAP Business suite` 上部署 SAP HANA Live。

### 并排场景

在此场景中，您有两个系统，并且使用 `SAP Landscape Transformation` 进行数据复制。要执行 SAP HANA Live 视图，您需要复制 HANA 数据库中的相应表。

### 集成场景

SAP HANA Live 和 Business Suite 系统共享相同的 `SAP HANA` 设备，此场景适用于直接在 `SAP HANA` 上运行的应用程序。