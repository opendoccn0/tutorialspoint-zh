# QlikView - 窥视功能

* * *

QlikView 中的peek **()**函数用于从先前记录中获取字段值并在计算中使用它。

## 输入数据

让我们考虑如下所示的每月销售数据。使用文件名monthly_sales.csv 保存数据。

```
Month,Sales Volume
March,2145
April,2458
May,1245
June,5124
July,7421
August,2584
September,5314
October,7846
November,6532
December,4625
January,8547
February,3265

```

## 加载脚本

使用脚本编辑器将上述数据加载到 QlikView 内存中。从“文件”菜单打开脚本编辑器或按**Control+E**。从包含上述数据的文件中选择**“表文件”选项。**编辑加载脚本以添加以下代码。单击**确定**，然后单击**Control+R**将数据加载到 QlikView 的内存中。

```
LOAD Month, 
     [Sales Volume],
     peek('Sales Volume') as Prevmonth
FROM
[C:\Qlikview\data\monthly_sales.csv]
(txt, codepage is 1252, embedded labels, delimiter is ',', msq);

```

## 创建工作表对象

让我们创建一个**Table Box**工作表对象来显示上述脚本生成的数据。转到菜单项**“布局”→“新建工作表对象”→“表格框”**。将出现以下窗口，其中我们提到表的标题并选择要显示的所需字段。单击确定将在 QlikView 表格框中显示 csv 文件中的数据，如下所示。还可以按如下所示设置排序顺序，以按照与源中字段**“月份”**相同的顺序获取结果。

![每月销售负载订单](img/b42858992c3ee9fd084406ae9196aad8.png)

完成上述步骤并单击**“完成”**后，我们将看到显示数据的表框，如下所示。

![Monthly_sales_prevmonth](img/39ffb4f5508d3fb4c8c2ce677a65f405.png)

## 在计算中使用 peek() 函数

peek **()**可用于涉及其他列的计算。让我们显示每个月销量的百分比变化。以下脚本实现了此结果。

```
LOAD
Month, [Sales Volume],
peek('Sales Volume') as Prevvolume,
(([Sales Volume]-peek('Sales Volume')))/peek('Sales Volume')*100  as Difference
FROM
[C:\Qlikview\data\monthly_sales.csv]
(txt, codepage is 1252, embedded labels, delimiter is ',', msq); 
```

### 创建工作表对象

让我们创建一个**Table Box**工作表对象来显示上述脚本生成的数据。转到菜单项**“布局”→“新建工作表对象”→“表格框”**。将出现以下窗口，其中我们提到表的标题并选择要显示的所需字段。单击确定将在 QlikView Table Box 中显示 CSV 文件中的数据，如下所示。

![Monthly_sales_prevmonth_diff](img/399da92a69b290c93533a35d45a0efa1.png)