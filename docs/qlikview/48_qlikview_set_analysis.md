# QlikView - 集合分析

* * *

QlikView 的集合分析功能用于将不同工作表对象中的数据分成多个集合，并保持其中某些集合中的值不变。简而言之，它创建一个选项，不将某些工作表对象与其他工作表对象关联，而默认Behave是所有工作表对象相互关联。这有助于过滤一个工作表对象中的数据并在其他工作表对象中查看相应的结果，而选择作为不同集合的工作表对象则根据其自己的过滤器显示值。

## 输入数据

让我们考虑以下输入数据，它代表不同产品线和产品类别的销售数据。

```
Product_Line,Product_category,Month,Value
Arts & Entertainment,Hobbies & Creative Arts,Jan,5201
Arts & Entertainment,Paintings,Feb,8451
Arts & Entertainment,Musical Instruments,Jan,1245
Baby & Toddler,Diapering,Mar,1247
Baby & Toddler,Toys,Dec,257
Apparel & Accessories,Clothing,Feb,574
Apparel & Accessories,Costumes & Accessories,Apr,1204
Arts & Entertainment,Musical Instruments,Apr,3625
Baby & Toddler,Diapering,Apr,1281
Apparel & Accessories,Clothing,Jul,2594
Arts & Entertainment,Paintings,Sep,6531
Baby & Toddler,Toys,May,7421
Apparel & Accessories,Clothing,Aug,2541
Arts & Entertainment,Paintings,Oct,2658
Arts & Entertainment,Musical Instruments,Mar,1185
Baby & Toddler,Diapering,Jun,1209

```

## 加载脚本

使用脚本编辑器将上述数据加载到 QlikView 内存中。从“文件”菜单打开脚本编辑器或按**Control+E**。从“文件中的数据”选项卡中选择“表文件”选项，然后浏览包含上述数据的文件。将出现如下所示的屏幕。

![1_set_ana_load_script](img/44d6df6a37799e05d27de5005edb46b7.png)

### 创建表格框

**使用菜单选项布局→新建工作表对象→表框**选择所有可用于创建表格框的字段，并使用菜单选项**布局→新建工作表对象→列表框选择**包含月份字段的列表框。此外，创建一个垂直表格图表，显示每个产品类别下的总销售额。

![4_set_ana_sales_表](img/2bb499f2f553b60e7adb445ae3560852.png)

### 数据关联

现在我们可以通过选择其中一个工作表对象中的一些值来观察这三个工作表对象之间的关联。让我们从月份列表框中选择四月和一月。我们可以在表格框中看到值的变化以及显示相关值的图表。

![5_set_ana_association](img/917dc3b87fb19f19c87f15f79024dcc5.png)

### 克隆对象

接下来，我们克隆销售总额图表以生成一组不与其他工作表对象关联的新数据。右键单击图表**“销售总额” ，然后单击****“克隆”**选项，如下所示。同一图表的另一个副本出现在 QlikView 文档中。

![6_set_ana_clone](img/bee54e9492953305de54cc9b40bfa524.png)

### 设置表达式

接下来，我们选择图表**Sales Sum**的第二个副本，然后右键单击它以获取图表属性。**我们创建一个名为“销售值”的表达式，并在“定义”**选项卡下编写公式，如下所示。

![7_set_ana_set表达式](img/894c0f4b238fe522c80946f29c83dfa4.png)

### 应用集合分析

完成上述步骤后，我们发现当选择六月时，我们会在“表框”和“销售总和”图表中获得关联的值。然而，四月份的销售额没有变化，因为它是基于设置表达式的数据。

![8_set_ana_final](img/c95d6894662010d41aa36e6f34a2f61c.png)