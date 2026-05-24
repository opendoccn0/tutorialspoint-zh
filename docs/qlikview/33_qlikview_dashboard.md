# QlikView - 仪表板

* * *

仪表板是一项强大的功能，可以同时显示多个字段的值。QlikeView的内存数据关联功能可以显示所有sheet对象中的动态值。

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

### 选择矩阵

我们从上述输入数据中选择字段作为要在仪表板中显示的矩阵。为此，我们按照菜单**布局→选择字段**中的步骤操作。

![3_dahboard_matrices_fileds](img/2d0ce360f4fe8df22e163c1760422dc9.png)

在下一个屏幕中，选择要在仪表板中显示的可用字段。单击“确定”。

![4_dahboard_listbox_fields](img/bae930ae04f29b3a2fcfcaa8b2c26ed4.png)

出现以下屏幕，显示所有字段

![5_dahboard_listbox_display](img/c53b7354ae4dc607b452ad75121a0beb.png)

### 将图表添加到仪表板

**现在，我们通过右键单击工作表中的任意位置并选择“新建工作表对象”→“图表”，**将图表添加到仪表板。

![6_dahboard_add_chart](img/439ff43a914d1e9788d810317f63790e.png)

### 选择图表类型

让我们选择图表类型作为条形图来显示各种产品线的销售值。

![7_dahboard_add_bar_chart](img/59ede8c165f624188820759cb668d7fa.png)

### 图表维度

让我们选择产品线作为图表维度。

![8_dahboard_chart_dimension](img/ff274696a9cadec3e1f2f202aef7029c.png)

### 图表表达

显示“产品线”维度的销售值的表达式是在表达式编辑器中编写的。

![9_dahboard_chart_表达式](img/d92ac4f1adb619b8a289cfd9a6d62d8f.png)

### 仪表板

下面给出的是完成上述步骤后显示的仪表板。

![10_dahboard_数据](img/42eb12c102e4b1b51ee9bacc7a3eea1d.png)

### 使用仪表板

可以选择上述仪表板中的值来过滤特定产品，图表也会相应变化。此外，相关值也会突出显示。

![11_dahboard_data-关联](img/5b1a0daba9236e8d09661fc357c9f01a.png)