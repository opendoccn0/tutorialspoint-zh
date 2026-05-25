# SAP 简单物流 - Fiori UX

* * *

SAP Fiori UX 代表最终用户的**SAP S/4 HANA 环境的 Fiori 用户体验。**术语 UI 与 UX 的不同之处在于 UI 代表用户界面，它定义用户和设备之间的界面。用户体验试图为用户创造积极的体验。

SAP Fiori Launchpad 是一个基于角色的 UI 客户端，用于并行访问 Fiori 应用程序。SAP Fiori Launchpad 包含两种类型的用户界面客户端 - Enterprise Portal 和 NetWeaver Business Client。UI Theme Designer 可用于自定义 Fiori Launchpad。

SAP Fiori 应用程序由三种类型的应用程序组成 -

*   交易应用程序
*   分析应用程序
*   情况说明书

## 交易应用程序

事务性应用程序在 SAP HANA 数据库上运行最佳，但可以与任何具有可接受性能的数据库一起部署。这些应用程序允许用户在移动设备以及台式机或笔记本电脑上运行简单的 SAP 事务。

## 情况说明书

情况说明书用于钻取业务运营中的关键信息和上下文信息。在 SAP Fiori 磁贴中，您可以深入了解更多详细信息。

情况说明书还允许您导航到事务应用程序以运行 SAP 事务。一些概况介绍还提供了地理地图的集成选项。

情况说明书仅在 SAP HANA 数据库上运行，并且需要 ABAP 堆栈。它们无法移植到 SAP HANA Live 第 2 层架构。

## 分析应用程序

分析应用程序用于提供有关业务运营的基于角色的实时信息。分析应用程序将 SAP HANA 的强大功能与 SAP 业务套件集成在一起。它通过前端网络浏览器中的大量数据提供实时信息。

使用分析应用程序，您可以密切监控关键绩效指标 (KPI)。您可以对业务运营进行复杂的聚合和计算，并根据市场状况的变化立即做出反应。

SAP Fiori Analytical 应用程序在 SAP HANA 数据库上运行并使用虚拟数据模型。

![虚拟数据模型](img/91be6049d569ff3892e7cdeaa9f449a3.png)

在下图中，您可以看到可以访问所有磁贴的 SAP Fiori Launchpad。

![发射台](img/4205decfeb08f9ddc42225dcd46dd8d8.png)

您还可以自定义 SAP Fiori 主页。以下选项可用 -

*   用户偏好
*   个性化主页
*   打开应用程序查找器
*   注销

![用户偏好](img/2f038ba86c6cbad57919768a8585d653.png)

单击“个性化主页”时，可以通过单击“添加组”来添加新组。您还可以从 Fiori Launchpad 中删除任何现有应用程序。

![添加组](img/7060271f40c5f58dbadeefb76d47b297.png)

SAP Fiori 架构由以下级别组成 -

*   HTML5 客户端可通过网络浏览器访问。

*   ABAP 前端服务器，实现了中央 Ul 组件和 SAP Fiori 角色。

*   ABAP后端系统。

*   数据库 SAP HANA 或任何数据库。