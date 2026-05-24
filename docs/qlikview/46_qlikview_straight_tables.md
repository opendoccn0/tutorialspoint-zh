# QlikView - 直表

* * *

直表格是最广泛使用的工作表对象，用于在 QlikView 中显示数据。它们非常简单但功能强大，具有列重新排列、排序和背景着色等功能。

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

使用脚本编辑器将上述数据加载到 QlikView 内存中。从“文件”菜单打开脚本编辑器或按**Control+E**。从“文件中的数据”选项卡中选择“表文件”选项，然后浏览包含上述数据的文件。出现以下屏幕。

![1_文件_向导](img/f7c411653f3212962aca7127a2dbbb69.png)

单击“确定”并按“Control+R”将数据加载到 QlikView 的内存中

## 创建表格框

接下来，我们创建一个表格框类型的新工作表对象。我们按照如下所示的菜单进行操作。

![3_straight_table_menu](img/0764fac741fc12472f104954bea4522e.png)

### 选择列

QlikView 提示选择将显示在最终表格框中的列。我们选择所有列并使用**“升级”或“降级”**选项来设置列的顺序。

![4_straight_table_choose_fields](img/9282aa1104667f43f27993129eb2d51b.png)

### 选择显示样式

接下来，我们选择样式选项卡为显示数据提供特定的背景颜色。当前的样式选项列出了许多预构建的样式。我们选择每两排有**条纹的****睡衣红** 。

**![6_straight_table_pyjama 6_straight_table_pyjama](img/f8056275859829e91ff617e8e69d3dc4.png)

### 列重新排序

我们可以通过在列标题上按住鼠标按钮，然后将其拖动到所需位置来重新排序列的位置。

![7_straight_table_pyjama_reorder](img/a11f8d8be0c0b3a91abab113aa2cdf5a.png)**