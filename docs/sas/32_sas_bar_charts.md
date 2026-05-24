# SAS - 条形图

* * *

条形图表示矩形条中的数据，条形的长度与变量的值成比例。SAS 使用过程**PROC SGPLOT**创建条形图。我们可以在条形图中绘制简单条形和堆叠条形。在条形图中，每个条形都可以指定不同的颜色。

### 句法

在 SAS 中创建条形图的基本语法是 -

```
PROC SGPLOT DATA = DATASET;
VBAR variables;
RUN;

```

以下是所使用参数的描述 -

*   **DATASET** - 是所使用的数据集的名称。

*   **变量**- 是用于绘制直方图的值。

## 简单的条形图

简单条形图是将数据集中的变量表示为条形的条形图。

### 例子

下面的脚本将创建一个条形图，将汽车的长度表示为条形。

```
PROC SQL;
create table CARS1 as
SELECT make, model, type, invoice, horsepower, length, weight
   FROM 
   SASHELP.CARS
   WHERE make in ('Audi','BMW')
;
RUN;

proc SGPLOT data = work.cars1;
vbar length ;
title 'Lengths of cars';
run;
quit;

```

当我们执行上面的代码时，我们得到以下输出 -

![条形图1](img/a7978202a92cb2c4e553eb36a2587db4.png)

## 堆积条形图

堆积条形图是一种条形图，其中数据集中的变量相对于另一个变量进行计算。

### 例子

下面的脚本将创建一个堆叠条形图，其中计算每种汽车类型的汽车长度。我们使用 group 选项来指定第二个变量。

```
proc SGPLOT data = work.cars1;
vbar length /group = type ;
title 'Lengths of Cars by Types';
run;
quit;

```

当我们执行上面的代码时，我们得到以下输出 -

![条形图2](img/0720e389d418affea205ab343a590c29.png)

## 簇状条形图

创建簇状条形图是为了显示变量的值如何在文化中传播。

### 例子

下面的脚本将创建一个聚集条形图，其中汽车的长度聚集在汽车类型周围。因此，我们看到长度为 191 的两个相邻条形图，一个用于汽车类型“轿车”，另一个用于汽车类型“旅行车” 。

```
proc SGPLOT data = work.cars1;
vbar length /group = type GROUPDISPLAY = CLUSTER;
title 'Cluster of Cars by Types';
run;
quit;

```

当我们执行上面的代码时，我们得到以下输出 -

![条形图3](img/8dec5c81fed88727bc2c7e546934fed6.png)