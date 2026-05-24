# QlikView - 加入

* * *

QlikView 中的联接用于将两个数据集中的数据合并为一个。QlikView 中的联接与 SQL 中的联接含义相同。输出中仅显示与连接条件匹配的列和行值。如果您对加入完全陌生，您可能想首先[在这里了解它们。](/sql/sql-using-joins.htm)

## 输入数据

让我们考虑以下两个 CSV 数据文件，它们用作进一步说明的输入。

```
Product List:
ProductID,ProductCategory
1,Outdoor Recreation
2,Clothing
3,Costumes & Accessories
4,Athletics
5,Personal Care
6,Hobbies & Creative Arts

ProductSales:
ProductID,ProductCategory,SaleAmount
4,Athletics,1212
5,Personal Care,5211
6,Hobbies & Creative Arts,1021
7,Display Board,2177
8,Game,1145
9,soap,1012
10,Beverages & Tobacco,2514

```

## 内部联接

**我们使用脚本编辑器加载上述输入数据，通过按Control+E**调用该编辑器。**选择“表文件”**选项并浏览查找“输入文件”。然后我们编辑脚本中的命令以在表之间创建内部联接。

![加载脚本](img/53b97b84c12b8ea3818bc76168ce2ee6.png)

内连接仅获取两个表中都存在的行。在这种情况下，将获取**“产品列表”和“产品销售”**表中可用的行。我们使用菜单**布局****→ 新工作表对象 → 表框**创建一个表框，在其中选择要显示的所有三个字段 - ProductID、ProductCategory 和 SaleAmount。

![内部联接](img/fa6def01fe944ed43329dd6f47d9c5ef.png)

## 左连接

左连接涉及从左侧表中获取所有行以及从右侧表中获取匹配行。

### 加载脚本

```
Sales:
LOAD ProductID, 
     ProductCategory, 
     SaleAmount
FROM
[C:\Qlikview\data\product_lists.csv]
(txt, codepage is 1252, embedded labels, delimiter is ',', msq);

LEFT JOIN(Sales)

LOAD ProductID, 
     ProductCategory
FROM
[C:\Qlikview\data\Productsales.csv]
(txt, codepage is 1252, embedded labels, delimiter is ',', msq);

```

我们使用菜单**Layout → New Sheet Objects → Table Box创建一个****表格框**，在其中选择要显示的所有三个字段 - ProductID、ProductCategory 和 SaleAmount。

**![左连接](img/425d6f4b9b558940be481e1fcb36e2bd.png)

## 右连接

右连接涉及从右侧表中获取所有行以及从左侧表中获取匹配行。

### 加载脚本

```
Sales:
LOAD ProductID, 
     ProductCategory, 
     SaleAmount
FROM
[C:\Qlikview\data\product_lists.csv]
(txt, codepage is 1252, embedded labels, delimiter is ',', msq);

RIGHT JOIN(Sales)

LOAD ProductID, 
     ProductCategory
FROM
[C:\Qlikview\data\Productsales.csv]
(txt, codepage is 1252, embedded labels, delimiter is ',', msq);

```

我们使用菜单**Layout → New Sheet Objects → Table Box创建一个****表格框**，在其中选择要显示的所有三个字段 - ProductID、ProductCategory 和 SaleAmount。

**![右连接](img/5d75316f9b9283de1ad94231c403195a.png)

## 外连接

外连接涉及从右侧表和左侧表中获取所有行。

### 加载脚本

```
Sales:
LOAD ProductID, 
     ProductCategory, 
     SaleAmount
FROM
[C:\Qlikview\data\product_lists.csv]
(txt, codepage is 1252, embedded labels, delimiter is ',', msq);

OUTER JOIN(Sales)

LOAD ProductID, 
     ProductCategory
FROM
[C:\Qlikview\data\Productsales.csv]
(txt, codepage is 1252, embedded labels, delimiter is ',', msq);

```

我们使用菜单**布局****→ 新工作表对象 → 表框**创建一个表框，在其中选择要显示的所有三个字段 - ProductID、ProductCategory 和 SaleAmount。

![外连接](img/12fd021c20e38d5ce03e52d2854273fe.png)****