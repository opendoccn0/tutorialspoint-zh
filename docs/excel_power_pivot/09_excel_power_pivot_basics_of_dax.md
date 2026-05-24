# Excel Power Pivot - DAX 基础知识

* * *

**DAX（数据分析表达）**语言是 Power Pivot 的语言。Power Pivot 使用 DAX 进行数据建模，方便您用于自助式 BI。DAX 基于数据表和数据表中的列。请注意，它不像 Excel 中的公式和函数那样基于表中的单个单元格。

您将在本章中学习数据模型中存在的两个简单计算 - 计算列和计算字段。

## 计算列

计算列是数据模型中的列，由计算定义并扩展数据表的内容。它可以可视化为 Excel 表中由公式定义的新列。

## 使用计算列扩展数据模型

假设您在数据表中有按区域划分的产品销售数据，并且在数据模型中有产品目录。

![扩展数据模型](img/38d384721a9ad71efcc69d4579e371b0.png)

使用此数据创建 Power PivotTable。

![数据](img/514a10641b1a925117189a3c702b580b.png)

正如您所观察到的，Power PivotTable 汇总了所有地区的销售数据。假设您想知道每种产品的毛利润。您知道每种产品的价格、销售成本以及销售的单位数量。

![毛利](img/7e302fa586e13c23f34254ff15687dc7.png)

但是，如果您需要计算毛利润，则需要在每个区域的数据表中再添加两列 - 产品总价格和毛利润。这是因为，数据透视表需要数据表中的列来汇总结果。

如您所知，产品总价格为产品价格 * 单位数量，毛利润为总金额 - 产品总价格。

您需要使用 DAX 表达式添加计算列，如下所示 -

*   单击 Power Pivot 窗口的数据视图中的 East_Sales 选项卡以查看 East_Sales 数据表。

*   单击功能区上的“设计”选项卡。

*   单击添加。

![East_Sales 选项卡](img/c41a59073e2020d32826fcc297b3b030.png)

右侧带有标题的列 - 添加列突出显示。

![添加列](img/6d566ea54b8271c79c4456edbd34b002.png)

类型 = **[产品价格] * [数量 单位]**并按**Enter**。

![方程式吧](img/a7a9e20772f46376e7f9ef9e8178533b.png)

**将插入标题为CalculatedColumn1 的**新列，其中包含根据您输入的公式计算出的值。

![计算列1](img/0b1fa38971668add151d985961064f4d.png)

*   双击新计算列的标题。

*   将标头重命名为**TotalProductPrice**。

![产品总价](img/0228d24ab8dc332dda41c868671e8ed6.png)

再添加一列毛利润计算列，如下 -

*   单击功能区上的“设计”选项卡。

*   单击添加。

*   右侧带有标题的列 - 添加列突出显示。

*   在公式栏中输入 = **[TotalSalesAmount] − [TotaProductPrice] 。**

*   按 Enter 键。

**将插入标题为CalculatedColumn1 的**新列，其中包含根据您输入的公式计算出的值。

![新专栏](img/9e93f555e3e842f9d12500d55b606a4f.png)

*   双击新计算列的标题。

*   将标题重命名为毛利润。

![标题为毛利润](img/2983f2c0407595a34ed6a06a93d17d79.png)

以类似的方式在**North_Sales**数据表中添加计算列。合并所有步骤，继续如下 -

*   单击功能区上的“设计”选项卡。

*   单击添加。右侧带有标题的列 - 添加列突出显示。

*   类型 = **[产品价格] * [数量 单位]**在公式栏中，然后按 Enter。

*   将插入标题为CalculatedColumn1 的新列，其中包含根据您输入的公式计算出的值。

*   双击新计算列的标题。

*   将标头重命名为**TotalProductPrice**。

*   单击功能区上的“设计”选项卡。

*   单击添加。右侧带有标题的列 - 添加列突出显示。

*   在公式栏中输入 = **[TotalSalesAmount] − [TotaProductPrice] ，然后按 Enter。****将插入标题为CalculatedColumn1 的**新列，其中包含根据您输入的公式计算出的值。

*   双击新计算列的标题。

*   将标题重命名为**Gross Profit**。

对 South Sales 数据表和 West Sales 数据表重复上述步骤。

![北方_销售](img/975e18ab0cd96c94b73058494f826436.png)

您有必要的列来汇总毛利润。现在，创建 Power PivotTable。

![总结毛利](img/7103f19de399b0f9d6a3757182c1e64b.png)

您可以通过 Power Pivot 中的计算列总结可能的**毛利润**，并且只需几个无差错的步骤即可完成这一切。

您还可以按区域对产品进行总结，如下所示 -

![利润](img/652320e445a653cdc8885916eaccfa10.png)

## 计算字段

假设您要计算每个区域按产品赚取的利润百分比。您可以通过向数据表添加计算字段来实现此目的。

*   单击Power Pivot 窗口中**East_Sales**表中的 Gross Profit 列下方。

*   在公式栏中输入**EastProfit: = SUM ([毛利润]) / sum ([TotalSalesAmount]) 。**

*   按 Enter 键。

![东盈](img/14451509876c3013373533083bcc2502.png)

计算字段 EastProfit 插入到毛利润列下方。

*   右键单击计算字段 - EastProfit。

*   从下拉列表中选择**格式。**

![选择格式](img/b2374122db6071487aa910da61ea9ff5.png)

将出现“格式设置”对话框。

*   选择“类别”下的**“数字”**。

*   在“格式”框中，选择“百分比”，然后单击“确定”。

![选择号码](img/88d55b88e0cf8836d95a1be4faa3ce60.png)

计算字段 EastProfit 的格式为百分比。

![百分比](img/08d1d7b52d23f7ea3b3a80215b40ccf3.png)

重复步骤插入以下计算字段 -

*   North_Sales 数据表中的 NorthProfit。

*   South_Sales 数据表中的 SouthProfit。

*   West_Sales 数据表中的 WestProfit。

**注意**- 您不能使用给定名称定义多个计算字段。

单击电源数据透视表。您可以看到计算字段出现在表中。

![重复步骤](img/fbfb3e031258e974d697b89c43fb4d81.png)

*   从数据透视表字段列表中的表中选择字段 - EastProfit、NorthProfit、SouthProfit 和 WestProfit。

*   排列字段，使毛利润和百分比利润一起出现。电源数据透视表如下所示 -

![利润百分比](img/d584cd6db2f1cb79cdbceffc95ae7f3d.png)

**注意**-在早期版本的 Excel 中，**计算字段**称为**“度量” 。**