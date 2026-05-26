# SAP HANA - MDX 提供商

---

MDX Provider 用于将 MS Excel 连接到 SAP HANA 数据库系统。它提供了将`HANA`系统连接到Excel的驱动程序，并进一步用于数据建模。您可以使用 Microsoft Office Excel 2010/2013 与 32 位和 64 位 Windows 的`HANA`连接。

SAP HANA 支持两种查询语言 - `SQL`和`MDX`。两种语言都可以使用：用于`SQL`的`JDBC`和`ODBC`，以及用于`MDX`处理的`ODBO`。Excel 数据透视表使用`MDX`作为查询语言从 SAP HANA 系统读取数据。`MDX`被定义为 Microsoft `ODBO`（OLE DB for OLAP）规范的一部分，用于数据选择、计算和布局。`MDX`支持多维数据模型并支持报告和分析需求。

MDX 提供程序支持使用 SAP 和非 SAP 报告工具在`HANA studio`中定义的信息视图。现有的物理表和模式提供了信息模型的数据基础。

![MDX 提供商](img/87428658d03b554fd0948f2829b54a65.png)

从要连接的数据源列表中选择 SAP HANA MDX 提供程序后，请传递 HANA 系统详细信息，例如主机名、实例号、用户名和密码。

![数据源](img/2282032228b9b48fbe1f49cac877f238.png)

连接成功后，您可以选择“包名称”→“HANA 建模视图”来生成数据透视表。

![数据连接向导](img/7ac7bd2f27dcdac86bd37c6851bc6ad3.png)

`MDX`紧密集成到`HANA`数据库中。`HANA`数据库的连接和会话管理处理`HANA`执行的语句。当这些语句被执行时，它们被`MDX`接口解析，并为每个`MDX`语句生成一个计算模型。此计算模型创建一个执行计划，为`MDX`生成标准结果。这些结果由 OLAP 客户端直接使用。

要使`MDX`连接到`HANA`数据库，需要`HANA`客户端工具。您可以从`SAP 市场`下载此客户端工具。`HANA`客户端安装完成后，您将在 MS Excel 的数据源列表中看到 SAP HANA MDX 提供程序的选项。