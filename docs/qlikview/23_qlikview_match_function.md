# QlikView - 匹配功能

* * *

QlikView 中的Match **()**函数用于将表达式中的字符串值与列中存在的数据值进行匹配。它类似于我们在SQL语言中看到的in函数。它对于获取包含特定字符串的行很有用，并且它还有一个以 wildmatch() 函数形式的扩展。

让我们将以下数据视为下面示例的输入文件。

```
Product_Id,Product_Line,Product_category,Product_Subcategory
1,Sporting Goods,Outdoor Recreation,Winter Sports & Activities
2,Food, Beverages & Tobacco,Food Items,Fruits & Vegetables
3,Apparel & Accessories,Clothing,Uniforms
4,Sporting Goods,Athletics,Rugby
5,Health & Beauty,Personal Care
6,Arts & Entertainment,Hobbies & Creative Arts,Musical Instruments
7,Arts & Entertainment,Hobbies & Creative Arts,Orchestra Accessories
8,Arts & Entertainment,Hobbies & Creative Arts,Crafting Materials
9,Hardware,Tool Accessories,Power Tool Batteries
10,Home & Garden,Bathroom Accessories,Bath Caddies
11,Food, Beverages & Tobacco,Food Items,Frozen Vegetables
12,Home & Garden,Lawn & Garden,Power Equipment
13,Office Supplies,Presentation Supplies,Display
14,Hardware,Tool Accessories,Jigs
15,Baby & Toddler,Diapering,Baby Wipes

```

## 使用 Match() 函数加载脚本

以下脚本显示加载脚本，该脚本读取名为product_categories.csv 的文件。**我们在Product_Line**字段中搜索与字符串“Food”和“Sporting Goods”匹配的值。

![匹配的函数脚本](img/f0ac0b5eaad06f00c5b73305f776693c.png)

### 创建工作表对象

让我们创建一个 Table Box 工作表对象来显示 match 函数生成的数据。转到菜单**布局 → 新建工作表对象 → 表格框**。将出现以下窗口，在其中我们提及表的标题，然后选择要显示的所需字段。单击确定将在 QlikView Table Box 中显示 CSV 文件中的数据，如下所示。

![匹配的函数数据](img/fe615a2e35827841c65c7e3568b9e81e.png)

## 使用 Wildmatch() 函数加载脚本

wildmatch **()**函数是 match() 函数的扩展，其中我们可以使用通配符作为字符串的一部分，用于将值与正在搜索的字段中的值进行匹配。我们搜索字符串“Off*”、“*ome*”。

![野配脚本](img/e72f1f0bf7d970bb36e800577d0d2256.png)

### 创建工作表对象

让我们创建一个**Table Box**工作表对象来显示 wildmatch 函数生成的数据。转到菜单项“布局”→“新建工作表对象”→“表格框”。将出现以下窗口，在其中我们提及表的标题，然后选择要显示的所需字段。单击确定将在 QlikView Table Box 中显示 CSV 文件中的数据，如下所示。

![野生匹配数据](img/a2a2f865921abcceab9a30f62b84479e.png)