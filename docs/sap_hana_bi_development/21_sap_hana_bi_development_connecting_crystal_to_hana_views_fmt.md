# 将 Crystal 连接到 HANA 视图

要在 SAP HANA 视图之上使用 Crystal Reports，您可以使用 OLAP 连接，该连接直接指向 HANA 视图中的业务层。您还可以直接连接到在 SAP HANA 视图和表之上创建的 Universe。水晶报表可以连接到多个数据源，包括：

*   宇宙
*   SAP BEx 查询
*   HANA 视图
*   Excel 电子表格

要连接到数据源，请转至文件 → 新建 → 从数据源。

![连接数据源](img/ee694da272a84fd106deca97d2f7f6e6.png)

以下是将 Crystal Reports 连接到 HANA 系统的三种方式 - 数据库层或 HANA 视图。

| 水晶报表版本 | 联系 | 笔记 |
| :--- | :--- | :--- |
| 水晶报表 2011 SP4 | 数据库连接ODBC | 命令对象和 SQL 表达式可用 |
| 企业水晶报表4.0 SP4 | 数据库连接ODBC | FP3 及更高版本提供直接数据连接 |
| 企业水晶报表4.0 SP4 | 宇宙 (.unx) | 关系宇宙 |

![Crystal 向 HANA 报告](img/dcb47373bbae87cdc1afdbdaa423680d.png)

以下是定义与 HANA 的直接连接或宇宙的使用的场景。

## 将 Universe 连接与 Crystal Reports 结合使用

*   当您已经有一个通过业务层发布的 Universe 时
*   当需要带有变量的 HANA 视图时

## 使用与 HANA 视图的直接连接

*   当 Universe 不可用时
*   当您使用 Crystal Reports 2011 而不是 Crystal Reports for Enterprise 进行报告时
*   当您愿意使用命令对象或 SQL 表达式来使用自定义 SQL 查询时
*   当您想要直接访问存储过程、表和视图时