# 报告和仪表板工具

SAP 提供 BusinessObjects 作为 BI 报告和仪表板工具，许多将 SAP ERP 实施为交易系统的组织都使用该工具。SAP BusinessObjects 由多个用于商业智能报告和仪表板的工具组成：

*   网络智能
*   仪表板设计器（之前称为 Xcelsius）
*   宇宙设计师（语义层）
*   SAP 水晶报表
*   SAP Lumira
*   SAP设计工作室
*   业务对象资源管理器
*   OLAP分析

所有这些工具都与 SAP BW 和 SAP HANA 紧密集成，并支持 SAP 系统的所有数据建模和 ETL 功能。

## Web Intelligence

`Web Intelligence` 用于详细报告，并使用查询面板和 `Universe Designer` 作为语义层来连接到非 SAP 数据源。

## Dashboard Designer

`Dashboard Designer` 是仪表板工具，它提供了许多预定义的模板用于创建静态和动态图表。

## Universe Designer

`Universe Designer` (UDT/IDT) 是一个为非 SAP 数据源构建语义层以及为 HANA 数据库对象构建数据模型的工具。可以使用语义层定义不同的功能，例如参数、过滤器、创建/删除对象、业务层视图、用于测试的预定义查询、聚合和变量映射。当语义层最终确定后，可以将其发布到 BO 服务器存储库，并可以在不同的 Webi 报告和仪表板中使用。

## SAP Crystal Reports

`SAP Crystal Reports` 用于提供像素完美的报告，用户可以在其中打印销售发票、账单、销售订单等。

## SAP Lumira

`SAP Lumira` 是新兴的数据可视化工具之一，为用户提供临时仪表板功能选项。

## SAP Design Studio

`SAP Design Studio` 也是一个高级仪表板工具，支持服务器端编程为客户创建交互式仪表板。

## SAP BusinessObjects Explorer

`SAP BusinessObjects Explorer` 是一款自助式 BI 工具，用于创建仪表板视图和数据可视化，并与团队中的其他用户共享。

## Analysis for OLAP

`Analysis for OLAP` 也是一种自助式多维分析工具，适用于 SAP BW 和 SAP HANA 上的报告。

![BI 报告和仪表板](img/515d00ad1f4d3886f39fb60c8070f3cf.png)

上图用实线显示了所有 BI 工具，可以使用 OLAP 连接直接与 SAP HANA 连接和集成。需要使用 `IDT` 进行关系连接以连接到 HANA 的工具以虚线显示。

SAP BusinessObjects 早期是一个单独的产品。2008年，SAP收购了该产品，并将其添加为SAP BI报告的关键工具之一。

以下是 SAP BO 工具按时间倒序排列的版本历史：

*   SAP Business Objects Business Intelligence 4.2 Service Pack 04（发布日期，2017 年）
*   SAP Business Objects Business Intelligence 4.2 Service Pack 03（发布日期，2016 年 9 月）
*   SAP BusinessObjects Business Intelligence 4.2（发布日期，2016 年 5 月 18 日）
*   SAP BusinessObjects Business Intelligence 4.1（发布日期，2013 年 11 月 23 日）
*   SAP BusinessObjects Business Intelligence 4.0（发布日期，2011 年 9 月 16 日）
*   SAP 业务对象 XI R3.0
*   SAP 业务对象 XI R3.1
*   业务对象 XI R1
*   业务对象 XI R2
*   业务对象 6.x
*   业务对象 5.x
*   业务对象 4.x
*   业务对象 3.x

## BI Launchpad

这些工具中很少有可以使用称为 `BI Launchpad` 的 Web 界面直接访问的。`BI Launchpad` 是 BusinessObjects 工具的基于 Java 或 HTML 的界面，用于执行分析报告和数据分析。您可以设置 `BI Launchpad` 的首选项，以确定通过 Launchpad 启动哪个工具界面。

使用 Web 或 Internet 应用程序通过 `BI Launchpad` 访问 Webi 界面，您可以执行以下任务：

*   在 `Web Intelligence` 中创建、编辑和刷新所有报表。
*   创建和编辑无数据源（Universe）中的所有查询，但不包括 Web 应用程序中的 BEx 查询。

`BI Launchpad` 有以下重要选项卡：

*   **主页**- 显示最近的消息、警报、文档和可以运行的应用程序。
*   **文档**- 显示可用的文档和文件夹，使查看、组织和管理文档变得更加容易。
*   **任何打开的文档**- 显示每个打开的文档。

您可以使用“应用程序”选项卡来启动包括 `Web Intelligence` 的应用程序。您可以使用“首选项”选项卡来定义 `BI Launchpad` 首选项。

要获取 BI 启动板详细信息和用户凭据，您可以联系 BO 管理员。`BI Launchpad` 具有以下 URL `http://BOSERVER:8080/BOE/BI`。要登录 `BI Launchpad`，请打开 Web 浏览器并输入管理员提供的 Launchpad URL。弹出以下屏幕。

![SAP业务对象](img/f06b7d78d2b689016265b549d528910c.png)