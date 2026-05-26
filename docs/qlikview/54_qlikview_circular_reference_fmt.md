# QlikView - 循环参考

当我们可以使用两个或多个不同路径从一个表遍历到另一个表时，就会发生循环引用。这意味着您可以直接使用列将 `Table1` 与 `Table2` 连接，也可以先将 `Table1` 与 `Table3` 连接，然后将 `Table3` 与 `Table2` 连接。这可能会导致加载所有这三个表的数据模型形成的输出结果不正确。一旦 QlikView 识别出循环引用，就会阻止将此类数据加载到其内存中。

## 输入数据

让我们考虑以下三个 CSV 数据文件，它们用作进一步说明的输入。

```
SalesCountries:
ProductID,ProductCategory,Country,SaleAmount
1,Outdoor Recreation,Italy,4579
2,Clothing,USA,4125
3,Costumes & Accessories,South Korea,6521
4,Athletics,Japan,4125
5,Personal Care,Brazil,5124
6,Arts & Entertainment,China,1245
7,Hardware,South America,456
8,Home & Garden,Peru,241
9,Food,India,1247
10,Home & Garden,Singapore,5462
11,Office Supplies,Hungary,577

ProductCountry:
ProductID, Country
3,Brazil
3,China
2,Korea
1,USA
2,Singapore
7,Sri Lanka
1,Italy

```

## 加载脚本

我们使用脚本编辑器加载上述输入数据，通过按 `Control+E` 调用该编辑器。选择“表文件”选项并浏览查找“输入文件”。

![1_cr_load_脚本](img/c758892c2062ded641364fefaa49cae1.png)

## 数据加载

创建上述脚本后，我们使用命令 `Control+R` 将数据加载到 QlikView 的内存中。这是当我们收到错误提示时提到正在加载的表中存在循环引用的时候。

![2_警告](img/914040114df28c3f39eca50450cad103.png)

## 数据模型

为了找到上述警告的确切原因，我们可以使用表查看器的菜单命令 `Control+T` 查看数据模型。出现以下屏幕，清楚地显示循环引用。这里可以使用字段 `Region` 直接实现 `RegionCountry` 和 `SalesRegion` 之间的连接。也可以通过首先转到表 `ProductCountry`，使用字段 `Country`，然后将 `ProductID` 与 `SalesRegion` 进行映射来实现。

![3_cr_数据_模型](img/7d221f845236d4fc59d3bd0ecb28faa3.png)

## 解决循环引用

上述循环引用可以通过重命名数据集中的某些列来解决，这样 QlikView 就不会使用列名称自动在表之间形成关联。为此，我们将 `RegionCountry` 中的国家/地区列重命名为 `SalesCountry`。在数据集 `ProductCountry` 中，我们将 `Country` 列重命名为 `ProductCountry`。

![4_cr_load_script_rectified](img/c8e3b9dc4d6ca080a7eca915bf95e65e.png)

## 修正的数据模型

使用命令 `Control+T` 可以看到重命名上面的列后的纠正后的数据模型。现在我们可以看到表之间的关系没有形成循环。

![5_cr_data_model_rectified](img/5bbdb747fb77b78caf9923057a26c604.png)

按 `Control+R` 重新加载数据不会再向我们发出警告，我们可以使用此数据来创建报告。