# QlikView - 聚合函数

* * *

QlikView 聚合函数用于从表的行生成聚合数据。创建加载脚本时，这些函数将应用于列。下面给出的是聚合函数的示例列表。在应用聚合函数时，我们还需要适当地应用**Group by子句。**

*   **SUM**给出列数值的总和。
*   **AVG**给出列数值的平均值。
*   **MAX**给出列数值的最大值。
*   **MIN**给出列数值的最小值。

## 例子

考虑在本地系统中存储为product_sales.csv 的以下数据。它代表商店中不同产品线和产品类别的销售数字。

```
Product_Line,Product_category,Quantity,Value
Sporting Goods,Outdoor Recreation,12,5642
Food, Beverages & Tobacco,38,2514
Apparel & Accessories,Clothing,54,2365
Apparel & Accessories,Costumes & Accessories,29,4487
Sporting Goods,Athletics,11,812
Health & Beauty,Personal Care,21,6912
Arts & Entertainment,Hobbies & Creative Arts,58,5201
Arts & Entertainment,Paintings,73,8451
Arts & Entertainment,Musical Instruments,41,1245
Hardware,Tool Accessories,2,456
Home & Garden,Bathroom Accessories,36,241
Food,Drinks,54,1247
Home & Garden,Lawn & Garden,29,5462
Office Supplies,Presentation Supplies,22,577
Hardware,Blocks,53,548
Baby & Toddler,Diapering,19,1247

```

### 创建加载脚本

**我们使用Control+E**在新的 QlikView 文档中打开脚本编辑器。以下代码创建所需的表作为内联数据。创建此脚本后，按 Control+R 将数据重新加载到 QlikView 文档中。

![聚合_创建_脚本](img/141a322eb317ca4cf4efa002c13b4b07.png)

### 创建工作表对象

让我们创建一个**Table Box**工作表对象来显示 Aggregate 函数生成的数据。转到菜单**布局 → 新建工作表对象 → 表格框**。将出现以下窗口，其中我们提到表的标题并选择要显示的所需字段。单击确定将在 QlikView Table Box 中显示 CSV 文件中的数据，如下所示。

![聚合数据](img/36219f19a161b8f029957ead0ed4fb4f.png)

### 应用 SUM() 函数

下面给出的加载脚本用于查找产品线和产品类别的销售数量和销售价值的总和。

![聚合总和脚本](img/6b02ee93826e1b8170d52d2fd7bee5d4.png)

单击确定并按**Control+R**将数据重新加载到 QlikView 文档中。**现在，按照上面 -创建工作表对象**中给出的相同步骤来创建 QlikView 表格框以显示脚本结果，如下所示。

![聚合总和数据](img/543c7d606707b2a0b28a1e5564656206.png)

### 应用 AVG() 函数

下面给出的加载脚本用于创建每个产品线的销售数量和销售价值的平均值。

```
# Average sales of Quantity and value in each Product Line.
LOAD Product_Line, 
     avg(Quantity),
	 avg(Value)
FROM
[E:\Qlikview\data\product_sales.csv]
(txt, codepage is 1252, embedded labels, delimiter is ',', msq)
Group by Product_Line;

```

单击确定并按**Control+R**将数据重新加载到 QlikView 文档中。**现在，按照上面 -创建工作表对象**中给出的相同步骤来创建 QlikView 表格框以显示脚本结果，如下所示。

![聚合平均数据](img/88a2ef866c3866b714457c4ea7c96d23.png)

### 应用 MAX() 和 MIN() 函数

下面给出的是用于创建每个产品线的最大和最小销售数量的加载脚本。

```
# Maximum and Minimum sales in each product Line.
LOAD Product_Line,
     max(Quantity) as MaxQuantity,
     min(Quantity) as MinQuantity
FROM
[E:\Qlikview\data\product_sales.csv]
(txt, codepage is 1252, embedded labels, delimiter is ',', msq)
Group by Product_Line;

```

单击确定并按**Control+R**将数据重新加载到 QlikView 文档中。现在，按照与上面相同的步骤 -**创建工作表对象**来创建 QlikView 表格框以显示脚本的结果，如下所示。

![聚合最大最小数据](img/cc1e424510a121a96aca5fa8c980630f.png)