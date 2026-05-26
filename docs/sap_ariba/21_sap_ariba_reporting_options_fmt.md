# SAP Ariba - 报告选项

在本章中，我们将看到 Ariba 系统支持的报告类型 -
*   预打包报告
*   调查数据
*   定制报告
*   多事实报告
*   导出报告
*   化合物报告

除此之外，如果您使用 `SAP S/4 HANA` 系统，它还提供与采购系统不同的标准报告。

![哈纳系统](img/952b9ddba9a77b4815fdca44daf9b4c2.png)

每个 Ariba 模块下都有各种仪表板视图，可以根据要求进行自定义并用于报告目的。

![Ariba 仪表板](img/4f747f3ed261c1aed8a37504870deabe.png)

## 修改报告数据

在 `SAP Ariba` 中，用户还可以修改提取报告数据的 `CSV` 文件，以指定报告属性或权限。可以使用以下集成事件更改报告属性 -
*   `ReportQueryPull` 集成事件 - 用于查询与每个报告关联的 `API` 查询。
*   `ReportMetaPull` 集成事件 - 此事件用于定义 Ariba 系统中每个报告的可视化和外观。
*   `ReportPermissionMap.csv` 文件 - 该文件定义 Ariba 系统中的报告列表，每个报告包含一行。
*   `ReportColumnMeta.csv` 文件 - 用于定义每个报告中的列名称。