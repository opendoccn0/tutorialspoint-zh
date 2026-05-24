# QlikView - 增量负载

* * *

随着 QlikView 文档数据源中数据量的增加，加载文件所需的时间也会增加，从而减慢分析过程。最小化加载数据所需时间的一种方法是仅加载源中的新记录或更新的记录。这种仅将新的或更改的记录从源加载到 QlikView 文档的概念称为**增量加载**。

为了从源中识别新记录，我们对每行使用顺序唯一键或​​日期时间戳。这些唯一键或数据时间字段的值必须从源文件流向 QlikView 文档。

让我们考虑以下包含零售商店中的产品详细信息的源文件。将其另存为本地系统中的 .csv 文件，并可通过 QlikView 进行访问。一段时间后，添加了更多产品，并且某些产品的描述发生了变化。

```
Product_Id,Product_Line,Product_category,Product_Subcategory
1,Sporting Goods,Outdoor Recreation,Winter Sports & Activities
2,"Food, Beverages & Tobacco",Food Items,Fruits & Vegetables
3,Apparel & Accessories,Clothing,Uniforms
4,Sporting Goods,Athletics,Rugby
5,Health & Beauty,Personal Care
6,Arts & Entertainment,Hobbies & Creative Arts,Musical Instruments
7,Arts & Entertainment,Hobbies & Creative Arts,Orchestra Accessories
8,Arts & Entertainment,Hobbies & Creative Arts,Crafting Materials
9,Hardware,Tool Accessories,Power Tool Batteries
10,Home & Garden,Bathroom Accessories,Bath Caddies
11,"Food, Beverages & Tobacco",Food Items,Frozen Vegetables
12,Home & Garden,Lawn & Garden,Power Equipment

```

### 将数据加载到 QlikView 中

我们将使用脚本编辑器 (Control+E) 通过选择“表文件”选项来加载上述 CSV 文件，如下所示。这里我们也将数据保存到本地系统的QVD文件中。将 QlikView 文档另存为 .qvw 文件。

![incr_laod_create_qvd](img/2d1215120bed9326d6805add5d75b0bd.png)

### 验证加载的数据。

**我们可以通过创建一个名为Table Box 的**工作表对象来检查加载到 QlikView 文档的数据。这可以在“布局”菜单和**“新建工作表对象**”子菜单中找到。

![表框选项](img/da08282cee927446a65cdf8d0b6af977.png)

### 创建表格布局

选择**“表框”工作**表对象后，我们将进入下一个屏幕，该屏幕用于选择要创建的表中的列及其位置。我们选择以下列及其位置，然后单击完成。

![Incr_load_product_details](img/d869ea17a941c3c5d2b67e61374ba019.png)

### 查看现有数据

将出现下图，显示上一步中列出的数据。

![增量加载数据](img/05b9a7c7eba956e796a5317ac270f912.png)

### 更新源数据

让我们将以下三个记录添加到源数据中。在这里，产品 ID 是唯一的数字，代表新记录。

```
13,Office Supplies,Presentation Supplies,Display
14,Hardware,Tool Accessories,Jigs
15,Baby & Toddler,Diapering,Baby Wipes

```

### 增量加载脚本

现在，我们编写脚本以仅从源中提取新记录。

```
// Load the data from the stored qvd.
Stored_Products:
LOAD Product_Id, 
     Product_Line, 
     Product_category, 
     Product_Subcategory
FROM
[E:\Qlikview\data\products.qvd]
(qvd);

//Select the maximum value of Product ID.
Max_Product_ID:
Load max(Product_Id) as MaxId
resident Stored_Products;

//Store the Maximum value of product Id in a variable.
Let MaxId = peek('MaxId',-1);

	 drop table Stored_Products;

//Pull the rows that are new.	 
NewProducts:
LOAD Product_Id,Product_Line, Product_category,Product_Subcategory
	 from [E:\Qlikview\data\product_categories.csv]
	 (txt, codepage is 1252, embedded labels, delimiter is ',', msq)
	 where Product_Id > $(MaxId);

//Concatenate the new values with existing qvd.
Concatenate
LOAD Product_Id,Product_Line, Product_category, 
     Product_Subcategory
FROM [E:\Qlikview\data\products.qvd](qvd);

//Store the values in qvd.
store NewProducts into [E:\Qlikview\data\products.qvd](qvd);

```

上面的脚本仅获取新记录，这些记录已加载并存储到 qvd 文件中。我们看到新产品 ID 为 13、14 和 15 的记录。

![增量加载最终数据](img/851e992cf992c24af30da38d9a9248a8.png)