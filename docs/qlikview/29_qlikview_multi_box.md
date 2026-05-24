# QlikView - 多盒

* * *

多**框**将多个字段中的所有值的列表表示为下拉值。与列表框类似，在多框中选择一个值会突出显示其他工作表对象中的相关值。这有助于更快的视觉分析。在各种工作表对象之间遵循向下钻取路径也非常有用。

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

使用脚本编辑器将上述数据加载到 QlikView 内存中。从“文件”菜单打开脚本编辑器或按**Control+E**。从“**文件中的数据**”选项卡中选择**“表文件”**选项，然后浏览包含上述数据的文件。编辑加载脚本以添加以下代码。单击**确定**，然后单击**Control+R**将数据加载到 QlikView 的内存中。

 ******```
LOAD Product_Line, 
     Product_category, 
     Value
FROM
[C:\Qlikview\data\product_sales.csv]
(txt, codepage is 1252, embedded labels, delimiter is ',', msq);

```

## 创建多盒

创建 Multi Box 需要通过菜单**Layout → New Sheet Object → Multi Box**进行导航。以下屏幕显示了这些步骤。

![多盒创建](img/34ec68d5c86ac9b685aa7139a201500f.png)

接下来，我们选择产品销售表的字段来构建 Multi Box。

![多框字段](img/d0129a4c330022d69060ae4aa7ff8128.png)

## 多盒数据

完成上述步骤后将出现以下屏幕，其中将产品类别的值显示为多选框。

![多盒数据](img/bff46685dd6191fd5afd86add0ca6774.png)

## 多盒和关联

其他工作表对象会自动与多用框关联，并且通过从多用框中选择值可以轻松观察该关联。

![多盒关联](img/c76bd1706b55883f5c1b49e7a31c30f6.png)******