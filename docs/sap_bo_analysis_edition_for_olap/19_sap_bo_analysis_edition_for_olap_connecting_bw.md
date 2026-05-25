# SAP BO 分析 - 连接到 SAP BW

* * *

在 Analysis Edition for OLAP 中，您可以连接到 SAP BW 数据源并利用属性和变量。

当您连接到 BEx 查询时，会定义变量。然后系统将提示您选择变量的值。OLAP 工具中的分析支持各种变量类型 -

*   关键日期变量
*   层次结构变量
*   特征变量
*   公式变量
*   货币变量

## 连接到 SAP BW

当您在工具中选择新工作区时，系统将提示您选择数据源。

![创建新工作区](img/26788595a5f1cfad6f7cf3457f0e03e6.png)

在“开放数据源”选项中，您可以选择不同的 OLAP 数据类型或 BEx 查询。您还可以连接到 HANA 建模视图。

![联机分析处理类型](img/d6887c9deb122421b6f87019c9b1adba.png)

您可以直接连接到 Cube/InfoProvider，也可以选择 Query/Query View 连接到 SAP BEx 查询。当您选择 Cube 时，它​​会在 BW 和 HANA 数据库建模视图中显示 InfoCube。当您从下拉列表中选择“查询”时，您可以看到 BEx 查询列表。

![建模视图](img/54576180a1ade491e33da873f2ed37ed.png)

![查询视图](img/e2374000ad4fa83bc0621eb3965c310e.png)

当您从下拉列表中选择全部时，您可以看到指向不同 InfoProvider、BEx 查询或直接 InfoCube 的所有 OLAP 连接。当您选择 OLAP 连接时，您可以根据连接属性看到 SAP BW/HANA 系统中所有 InfoCube 的列表。

通过导航到“文件夹”选项卡来选择任何 InfoProvider，然后单击“确定”按钮。

![信息提供者](img/57dc41ab00d18ee51ec3dff67e8348ad.png)

您可以在工作区中查看添加到元数据资源管理器的所有关键人物和特征的列表。您可以通过这种方式连接到 SAP BW 数据源来执行分析。

![元数据](img/4e563f56478e931449f3cd42679bc186.png)