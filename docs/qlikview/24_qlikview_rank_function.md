# QlikView - 排名功能

* * *

QlikView 中的Rank **()**函数用于显示字段中值的排名以及返回具有特定排名值的行。所以它有两种场景使用。第一种情况是在 QlikView 图表中显示字段中值的排名，第二种情况是在聚合函数中仅显示具有特定排名值的行。

## 输入数据

下面给出了描述 Rank 函数的示例中使用的数据。您可以将其另存为 .csv 文件，保存在系统中 QlikView 可以访问的路径中。

```
Product_Id,Product_Line,Product_category,Quantity,Value
1,Sporting Goods,Outdoor Recreation,12,5642
2,Food, Beverages & Tobacco,38,2514
3,Apparel & Accessories,Clothing,54,2365
4,Apparel & Accessories,Costumes & Accessories,29,4487
5,Sporting Goods,Athletics,11,812
6,Health & Beauty,Personal Care,21,6912
7,Arts & Entertainment,Hobbies & Creative Arts,58,5201
8,Arts & Entertainment,Paintings,73,8451
9,Arts & Entertainment,Musical Instruments,41,1245
10,Hardware,Tool Accessories,2,456
11,Home & Garden,Bathroom Accessories,36,241
12,Food,Drinks,54,1247
13,Home & Garden,Lawn & Garden,29,5462
14,Office Supplies,Presentation Supplies,22,577
15,Hardware,Blocks,53,548
16,Baby & Toddler,Diapering,19,1247
17,Baby & Toddler,Toys,9,257
18,Home & Garden,Pipes,81,1241
19,Office Supplies,Display Board,29,2177

```

## 加载脚本

使用脚本编辑器将上述数据加载到 QlikView 内存中。从“文件”菜单打开脚本编辑器或按**Control+E**。从“**文件中的数据”选项卡**中选择**“表文件”**选项，然后浏览包含上述数据的文件。单击**确定**并按**Control+R**将数据加载到 QlikView 的内存中。

******![排名_laod_脚本](img/2f69e249e02795b2ceaf61b3965d29bc.png)

## 使用 Rank() 函数创建图表

接下来，我们按照下面给出的步骤创建一个图表，该图表显示了相对于维度 Product_Line 描述的字段**值**的排名。

### 选择图表类型

单击图表向导并选择选项**垂直表**作为图表类型。单击**“下一步”**。

![排名图类型](img/b8d6abc88f73fd7e049c3d83bf329870.png)

### 选择图表维度

从**第一个维度**下拉列表中，选择 Product_Line 作为维度。单击**“下一步”**。

![排名选择尺寸](img/a1d0681491cdbd6e3178bad45facdbde.png)

### 定义图表表达式

在自定义表达式字段中，提及排名表达式，如下所示。**这里我们考虑名为Value**的数字字段，它表示每个产品线下每个类别的销售值。单击**“下一步”**。

![排名图表达式](img/4d4b54a4b35d66b344bc26c0590dd24b.png)

### 显示图表

在上述步骤中单击“完成”后，将出现以下图表，显示每个产品线的销售额排名。

![排名图表数据](img/78b6619b60a695fe3617615797fb08bc.png)

## 使用带有 Rank 的聚合函数

max、min 等聚合函数可以将排名作为参数来返回满足特定排名值的行。我们认为脚本编辑器中存在以下表达式，它将给出每个产品线下包含最高销售额的行。

```
# Load the records with highest sales value for each product line.
LOAD Product_Line, 
     max(Value,1)
FROM
[E:\Qlikview\data\product_sales.csv]
(txt, codepage is 1252, embedded labels, delimiter is ',', msq)
group by Product_Line;

```

### 创建工作表对象

让我们创建一个**Table Box**工作表对象来显示上面给定脚本生成的数据。转到菜单**布局 → 新建工作表对象 → 表格框**。将出现以下窗口，其中我们提到表的标题并选择要显示的所需字段。单击确定将在 QlikView Table Box 中显示 CSV 文件中的数据，如下所示。

![等级聚合函数](img/796bc244c374a67f83d0ec06d4c05d94.png)******