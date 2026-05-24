# QlikView - 条形图

* * *

条形图是非常广泛使用的图表方法，以条形形式研究两个维度之间的关系。图中条形的高度代表一维的值。条形的数量表示另一个维度的值或分组值的序列。

## 输入数据

让我们考虑以下输入数据，它代表不同产品线和产品类别的销售数据。

```
Product_Line,Product_category,Value
Sporting Goods,Outdoor Recreation,5642
Food, Beverages & Tobacco,2514
Apparel & Accessories,Clothing,2365
Apparel & Accessories,Costumes & Accessories,4487
Sporting Goods,Athletics,812
Health & Beauty,Personal Care,6912
Arts & Entertainment,Hobbies & Creative Arts,5201
Arts & Entertainment,Paintings,8451
Arts & Entertainment,Musical Instruments,1245
Hardware,Tool Accessories,456
Home & Garden,Bathroom Accessories,241
Food,Drinks,1247
Home & Garden,Lawn & Garden,5462
Office Supplies,Presentation Supplies,577
Hardware,Blocks,548
Baby & Toddler,Diapering,1247
Baby & Toddler,Toys,257
Home & Garden,Pipes,1241
Office Supplies,Display Board,2177

```

## 加载脚本

使用脚本编辑器将上述数据加载到 QlikView 内存中。从“文件”菜单打开脚本编辑器或按**Control+E**。从“文件中的数据”选项卡中选择“表文件”选项，然后浏览包含上述数据的文件。编辑加载脚本以添加以下代码。单击“确定”并按**“Control+R”**将数据加载到 QlikView 的内存中。

```
LOAD Product_Line, 
     Product_category, 
     Value
FROM
[C:\Qlikview\data\product_sales.csv]
(txt, codepage is 1252, embedded labels, delimiter is ',', msq);

```

### 创建表格框（工作表对象）

对于上面的数据，让我们创建一个**表格框**，它将以表格形式显示数据。转到菜单**布局→新建工作表对象→表格框**并选择列，如下所示。

![2_text_object_create_table_box](img/aa80d362b2290cd5fb3377ff383389ae.png)

单击**“应用”**，然后单击**“确定”**以完成表框的创建。出现以下屏幕。

![3_text_object_create_table_box](img/1e2dfffb859723df2713ca50d083ebf8.png)

## 使用快速图表向导

要开始创建条形图，我们将使用快速图表向导。单击它后，将出现以下屏幕，提示选择图表类型。选择**条形图**并单击下一步。

![5_bar_chart_chart_type](img/7ea2e950cbcbf2ec03bbe469223de8bc.png)

### 选择图表维度

选择产品线作为第一个维度。

![6_bar_chart_chart_diemnsion](img/0464d452f9134ed5f56a4d4af843a07d.png)

### 选择图表表达式

图表表达式用于将**Sum、Average 或 Count 等**函数应用于具有数值的字段。我们将在名为 Value 的字段上应用 Sum 函数。点击下一步。

![7_bar_chart_chart_表达式](img/bd95b9e2944d9b5f81dcf6c60ee64b7c.png)

### 选择图表格式

图表格式定义图表的样式和方向。我们选择每个类别中的第一个选项。点击下一步。

![8_bar_chart_chart_format](img/5ae7d897bc5f5fb3770b5c7480b62738.png)

### 条形图

条形图如下所示。它显示了不同产品线的字段值的高度。

![9_bar_chart_display](img/920f321bb71aa62e6bddff8f5a10b913.png)