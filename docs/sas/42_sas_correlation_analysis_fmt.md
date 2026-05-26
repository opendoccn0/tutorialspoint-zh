# SAS - 相关性分析

相关分析处理变量之间的关系。相关系数是两个变量之间线性关联的度量。相关系数的值始终在 -1 和 +1 之间。SAS 提供过程`PROC CORR`来查找数据集中一对变量之间的相关系数。

### 句法

在 SAS 中应用 `PROC CORR` 的基本语法是：

```
PROC CORR DATA = dataset options;
VAR variable;
```

以下是所使用参数的描述：
*   `dataset`是数据集的名称。
*   `options`是带有绘制矩阵等过程的附加选项。
*   `variable`是用于查找相关性的数据集的变量名称。

### 例子

数据集中可用的一对变量之间的相关系数可以通过在 `VAR` 语句中使用它们的名称来获得。在下面的示例中，我们使用数据集`CARS1`并获得显示`horsepower`和`weight`之间的相关系数的结果。

```
PROC SQL;
create table CARS1 as
SELECT invoice, horsepower, length, weight
   FROM 
   SASHELP.CARS
   WHERE make in ('Audi','BMW')
;
RUN;

proc corr data = cars1 ;
VAR horsepower weight ;
BY make;
run;
```

执行上述代码时，我们得到以下结果：
![corr_ana_2](img/3d675a1873e144f7e4da3dd6a73cc827.png)

## 所有变量之间的相关性

只需应用数据集名称的过程即可获得数据集中所有可用变量之间的相关系数。

### 例子

在下面的示例中，我们使用数据集`CARS1`并获得显示每对变量之间的相关系数的结果。

```
proc corr data = cars1 ;
run;
```

执行上述代码时，我们得到以下结果：
![校正_ana_1](img/c85001b8bb7a998097d0fda595ca41a7.png)

## 相关矩阵

我们可以通过在 `PROC CORR` 语句中选择绘制矩阵的选项来获得变量之间的散点图矩阵。

### 例子

在下面的示例中，我们得到`horsepower`和`weight`之间的矩阵。

```
proc corr data = cars1 plots = matrix ;
VAR horsepower weight ;
run;
```

执行上述代码时，我们得到以下结果：
![corr_ana_3](img/87763f85be35f3a2777ff108d67841b8.png)