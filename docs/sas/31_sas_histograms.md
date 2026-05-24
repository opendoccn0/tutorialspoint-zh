# SAS - 直方图

* * *

直方图是使用不同高度的条形图来图形显示数据。它将数据集中的各个数字分组为多个范围。它还表示对连续变量分布概率的估计。在 SAS 中，**PROC UNIVARIATE** 用于通过以下选项创建直方图。

### 句法

在 SAS 中创建直方图的基本语法是 -

```
PROC UNIVARAITE DATA = DATASET;
HISTOGRAM variables;
RUN;

```

以下是所使用参数的描述 -

*   **DATASET**是所使用的数据集的名称。

*   **变量**是用于绘制直方图的值。

## 简单直方图

通过指定变量名称和要考虑对值进行分组的范围来创建简单的直方图。

### 例子

在下面的示例中，我们考虑可变马力的最小值和最大值，并取范围为 50。因此，这些值以 50 为步长组成一组。

```
proc univariate data = sashelp.cars;
   histogram horsepower
   / midpoints = 176 to 350 by 50;
run;

```

当我们执行上面的代码时，我们得到以下输出 -

![直方图1](img/cd2ce3c3a30ff445caa54f18eef80797.png)

## 曲线拟合直方图

我们可以使用附加选项将一些分布曲线拟合到直方图中。

### 例子

在下面的示例中，我们用 EST 的平均值和标准差值拟合分布曲线。该选项使用和估计参数。

```
proc univariate data = sashelp.cars noprint;
histogram horsepower
/ 
normal ( 
   mu = est
   sigma = est
   color = blue
   w = 2.5 
)
barlabel = percent
midpoints = 70 to 550 by 50;
run;

```

当我们执行上面的代码时，我们得到以下输出 -

![直方图2](img/6cdf554d40f290c48cdb1c17fce1d885.png)