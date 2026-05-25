# HANA 与 BWA

* * *

BW Accelerator (BWA) 和 HANA 都是内存中工具，并为您提供通过在内存中保留 InfoCube 副本来加速查询性能的选项。BWA 是第一个将内存概念引入数据仓库的公司，SAP HANA 允许整个应用程序在 HANA 内存数据库上运行。

以下是 SAP HANA 和 BWA 之间的主要区别 -

## BW 加速器 (BWA)

*   BW Accelerator 专为 Business Warehouse 系统 7.0 或更高版本设计，可加速查询性能。它通过将 InfoCube 数据的副本保留在内存中来减少数据采集时间。

*   BWA 是一种无需对 BI/BW 应用程序进行任何更改即可实现更好性能的解决方案。

*   它读取 SAP BW/BI 数据并提供加速的读取过程并将结果提供给 BI/BW 查询。

*   您可以使用 BWA 的加速查询在 BusinessObjects 等分析工具甚至仪表板中创建 BEx 报告或报告。

## SAP HANA 内存中

SAP HANA 是一个内存数据库和平台，用于提供高性能分析应用程序。数据可以从 SAP 和非 SAP 数据源复制到 HANA 数据库，并使用 BusinessObjects 报告工具进行查看和分析。

*   SAP HANA 使用基于 SLT 复制触发器的数据配置支持实时数据加载和报告。

*   数据集加载到 SAP HANA，并使用 BI 工具，您可以使用 HANA 数据模型进行数据分析和报告。

*   您可以访问 SAP HANA 中的 SAP 和非 SAP 数据，包括 SAP BW。

*   数据存储在基于列的存储中，因此提供数据压缩并减少执行聚合的时间。无需保存聚合数据，并且可以即时执行聚合。

**注意**-

*   当您迁移由 HANA 提供支持的 SAP BW 时，BWA 已过时。您可以咨询 BWA 硬件供应商以获取 BWA 许可证。当您获得 SAP HANA 的新硬件设备时，很少有硬件供应商允许您使用 BWA 硬件。

*   SAP BW on HANA 和 BWA 上的查询运行时间相当。在某些情况下，与 BWA 相比，HANA 上的 BW 上的查询运行速度更快。

*   当您在 HANA 上使用 BW 时，所有 BWA 索引构建都会被消除。当执行数据加载时，它立即可用。