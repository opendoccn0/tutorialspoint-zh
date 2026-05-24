# QlikView - 数据透视表

* * *

数据透视表广泛用于数据分析中，以呈现数据中多个可用维度的值总和。QlikView 的图表选项具有通过选择适当的图表类型来创建数据透视表的功能。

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

使用脚本编辑器将上述数据加载到 QlikView 的内存中。从“文件”菜单打开脚本编辑器或按**Control+E**。从“文件中的数据”选项卡中选择“表文件”选项，然后浏览包含上述数据的文件。出现以下屏幕。

![1_文件_向导](img/f7c411653f3212962aca7127a2dbbb69.png)

单击“确定”并按“Control+R”将数据加载到 QlikView 的内存中。

### 选择图表类型

接下来，我们使用图表向导选择**数据透视表**选项。点击下一步。

![2_pivot_select_chart](img/f95453d65d6ea22d633bebb2be90d1af.png)

### 选择图表维度

在下一个屏幕中，我们选择 Product_Line 作为图表的第一个维度。

![3_pivot_choose_dimension](img/b3cf9608a2b2f4554adab85d63a95817.png)

### 选择图表表达式

下一个屏幕提示我们选择图表表达式，在其中选择值的总和。

![4_pivot_choose_sum](img/fd9610890262a9850b957d26e0340523.png)

### 选择图表格式

单击下一步后，我们将出现选择图表格式的屏幕，其中我们选择**睡衣** **绿**作为样式和默认模式。

![5_pivot_chart_style](img/557c11ed7b788cf642f33c75a0d02de6.png)

### 数据透视图数据

完成上述步骤后，我们得到了最终的图表，如下所示。

![6_pivot_pivot_final](img/9e8877e9f21d31167c315be77318d181.png)