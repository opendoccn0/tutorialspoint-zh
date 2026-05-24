# QlikView - 饼图

* * *

饼图是将值表示为具有不同颜色**的**圆的切片。切片被标记，并且与每个切片对应的数字也显示在图表中。QlikView 使用图表向导或图表工作表对象创建饼图。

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

使用脚本编辑器将上述数据加载到 QlikView 内存中。从“文件”菜单打开脚本编辑器或按**Control+E**。从“文件中的数据”选项卡中选择“表文件”选项，然后浏览包含上述数据的文件。编辑加载脚本以添加以下代码。单击“确定”并按“Control+R”将数据加载到 QlikView 的内存中。

```
LOAD Product_Line, 
     Product_category, 
     Value
FROM
[C:\Qlikview\data\product_sales.csv]
(txt, codepage is 1252, embedded labels, delimiter is ',', msq);

```

## 使用快速图表向导

要开始创建饼图，我们将使用快速图表向导。单击它后，将出现以下屏幕，提示选择图表类型。选择**饼图**并单击下一步。

![2_pie_chart_chart_type](img/69fba46a38dbcc3fcde9940689ddaa4b.png)

### 选择图表维度

选择产品线作为第一个维度。

![3_饼图_维度](img/69956fb56611accbbd21852f9272763f.png)

### 选择图表表达式

图表表达式用于将**Sum、Average 或 Count 等**函数应用于具有数值的字段。我们将在名为 Value 的字段上应用 Sum 函数。点击下一步。

![4_饼图表达式](img/b1a869c686c659dc14ebbfe9306bcb9f.png)

### 选择图表格式

图表格式定义图表的样式和方向。我们选择第三个选项。点击下一步。

![5_饼图格式](img/7c5d78f06347e71080a76bb61c2d01c9.png)

### 饼图

条形图如下所示。它显示了不同产品线的字段值的高度。

![6_饼图显示](img/894dae235b78bed61d1539e6bc418bb3.png)