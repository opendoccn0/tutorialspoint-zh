# HANA 上的 SAP BW - 迁移

* * *

当您计划将 BW 系统迁移到 HANA 时，您需要执行各种检查以帮助成功迁移。您可以参考 SAP 支持启动板上提供的不同 SAP 说明。

[https://launchpad.support.sap.com/#/notes/](https://launchpad.support.sap.com/#/notes/)

在迁移之前，您需要执行可行性检查以了解加载过程并查看性能改进。由于 SAP HANA 需要 Unicode，因此如果您有非 Unicode 系统，则需要执行 Unicode 转换，或者您也可以将 Unicode 转换计划为迁移的一部分。

要执行数据库迁移，您必须执行硬件检查。要将 BW 系统迁移到 HANA，您必须执行硬件大小调整，这可以使用报告 /SDF/HANA_BW_SIZING 执行。

要访问完整的清单工具，您可以参考support.sap.com 上的**SAP 说明：1729988**。搜索知识库文章。

![SAP 注释](img/36ad372e28766a39482b18a6ef548740.png)

该工具可自动检查操作的最佳实践指南以及将现有 SAP BW 部署迁移到 SAP HANA 平台的先决条件。

![SAP HANA 平台](img/a902440e2d2317695fd51779657dc68f.png)

您还可以检查其他 K-base SAP 注释，即本 SAP 注释引用的内容，如以下屏幕截图所示。

![请参阅 SAP 注释](img/221529de2fe5ff755be991bd8752e22c.png)

## 迁移过程中的问题

执行 SAP HANA 迁移时，您可能会遇到不同类型的错误。以下是您在迁移过程中可以参考的一些 SAP 注释 -

*   **SAP 注释 1846872** - HANA 报告“设备上没有剩余空间”错误

*   **SAP 注释 1787489** - SAP HANA 数据库：性能跟踪

*   **SAP Note 1786918** - 调查高内存消耗所需的信息

*   **SAP Note 1747042** - 提供对 HANA 数据库实例的支持访问

*   **SAP Note 1740136** - SAP HANA：错误的安装选项可能会导致持久性损坏

*   **SAP 注释 1897157** - 由于 hdbnsutil 失败，安装或升级失败

*   **SAP Note 1894412** - SAP HANA 名称服务器在版本升级后崩溃

*   **SAP Note 1634848** - SAP HANA 数据库服务连接

*   **SAP Note 1592925** - SAP HANA Studio 服务连接