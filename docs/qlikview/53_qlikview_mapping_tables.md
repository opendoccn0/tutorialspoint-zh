# QlikView - 映射表

* * *

映射表是一个表，创建它是为了在两个表之间映射列值。它也称为查找表，仅用于从其他表中查找相关值。

## 输入数据

让我们考虑以下输入数据文件，它代表不同地区的销售额。

```
ProductID,ProductCategory,Region,SaleAmount
1,Outdoor Recreation,Europe,4579
2,Clothing,Europe,4125
3,Costumes & Accessories,South Asia,6521
4,Athletics,South Asia,4125
5,Personal Care,Australia,5124
6,Arts & Entertainment,North AMerica,1245
7,Hardware,South America,456
8,Home & Garden,South America,241
9,Food,South Asia,1247
10,Home & Garden,South Asia,5462
11,Office Supplies,Australia,577

```

以下数据代表国家及其地区。

```
Region,Country
Europe,Germany
Europe,Italy
South Asia,Singapore
South Asia,Korea
North AMerica,USA
South America,Brazil
South America,Peru
South Asia,China
South Asia,Sri Lanka

```

## 加载脚本

使用脚本编辑器将上述数据加载到 QlikView 内存中。从“文件”菜单打开脚本编辑器或按**Control+E**。从“**文件中的数据**”选项卡中选择**“表文件”**选项，然后浏览包含上述数据的文件。单击**确定**并按下**Control+R**将数据加载到 QlikView 的内存中。

******![1_mt_load_脚本](img/9684a13e21b8e68720152d3844cce8a6.png)

### 创建表格框

让我们为上面的每个表创建两个表框，如下所示。这里我们无法获取销售区域报告中国家/地区的值。

![2_mt_table_boxes](img/4aa00711a1fac8391ce3e30123389742.png)

## 创建映射表

以下脚本生成映射表，该表将 sales 表中的区域值与 MapCountryRegion 表中的国家/地区值进行映射。

![3_mt_mapping_脚本](img/adce0b44fadf9650b3d8116406538c3b.png)

### 表格图表

完成上述步骤并创建一个表框来查看数据后，我们从“销售”表中获取国家/地区列以及其他列。

![4_mt_final_数据](img/d54c588ee63308ac612a260ef7df525e.png)******