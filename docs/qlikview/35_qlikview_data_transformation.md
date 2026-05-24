# QlikView - 数据转换

* * *

数据转换是将现有数据修改为新数据格式的过程。它还可能涉及过滤掉某些特定值或向现有数据集添加一些特定值。QlikView 可以将数据读取到内存并使用许多内置函数后进行数据转换。

## 输入数据

让我们考虑以下输入数据，它代表每个月的销售数据。它存储为 csv 文件，名称为quarterly_sales.csv

```
Month,SalesVolume
March,2145
April,2458
May,1245
Sales Values in Q2
June,5124
July,7421
August,2584
Sales Values in Q3
September,5314
October,7846
November,6532
December,4625
January,8547
February,3265

```

## 加载数据

使用脚本编辑器将上述数据加载到 QlikView 内存中。从“文件”菜单打开脚本编辑器或按**Control+E。**从“文件中的数据”选项卡中选择“表文件”选项，然后浏览找到文件quarterlt_sales.csv。点击下一步。

![1_dt_文件向导](img/2b17c6bbc31667be984aa837bb98cc5b.png)

### 转型向导

下一个屏幕提示我们选择一些数据转换。单击按钮**启用转换步骤**。

![2_dt_edit_transformations](img/c95fac036a4f823a648f2cd1a00a109b.png)

### 变换类型

在此步骤中，我们将选择转换来消除描述季度的行。我们选择**垃圾→删除标记**并选择不需要的两行。点击下一步。

![3_dt_garbage_rows](img/49d1dd4c0702cc17bcb50ad1302038b1.png)

### 文件向导选项

选择转换类型和要删除的行后，下一个屏幕会提示我们进行任何进一步的转换，例如选择 where 子句或添加任何前缀。我们将忽略此步骤并单击“完成”。

![4_dt_next_garbage_rows](img/8714cb3b42a5690fdcd8c310f5cf413a.png)

### 加载已转换数据的脚本

下面给出了完成所有转换步骤后上述数据的加载脚本。

![5_dt_load_script](img/d4596313ba7b97c1743fbeda3e1fca9a.png)

### 显示转换后的数据

**可以使用表格框工作**表对象来显示转换后的数据。下面给出了创建它的步骤。

![6_dt_create_table_box](img/58000aefd75f2e70db6d0acb1d4cd05f.png)

接下来，我们选择表格框的字段。

![7_dt_table_box_fields](img/42fefb3b35774c8a4da0637a906d7919.png)

表格框现在显示工作表中的数据。

![8_dt_fina_数据](img/7ffa1496273dd90303d151d6df537ce6.png)