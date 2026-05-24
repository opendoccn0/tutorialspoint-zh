# R - 散点图

* * *

散点图显示在笛卡尔平面上绘制的许多点。每个点代表两个变量的值。在水平轴中选择一个变量，在垂直轴中选择另一个变量。

简单的散点图是使用**plot()**函数创建的。

### 句法

在 R 中创建散点图的基本语法是 -

```
plot(x, y, main, xlab, ylab, xlim, ylim, axes)

```

以下是所使用参数的描述 -

*   **x**是数据集，其值为横坐标。

*   **y**是数据集，其值为纵坐标。

*   **main**是图表的图块。

*   **xlab**是横轴上的标签。

*   **ylab**是垂直轴上的标签。

*   **xlim**是用于绘图的 x 值的限制。

*   **ylim**是用于绘图的 y 值的限制。

*   **轴**指示是否应在绘图上绘制两个轴。

### 例子

我们使用 R 环境中可用的数据集**“mtcars”**来创建基本散点图。让我们使用 mtcars 中的“wt”和“mpg”列。

[*现场演示*](http://tpcg.io/dTE79b) *```
input <- mtcars[,c('wt','mpg')]
print(head(input))

```

当我们执行上面的代码时，它会产生以下结果 -

```
                    wt      mpg
Mazda RX4           2.620   21.0
Mazda RX4 Wag       2.875   21.0
Datsun 710          2.320   22.8
Hornet 4 Drive      3.215   21.4
Hornet Sportabout   3.440   18.7
Valiant             3.460   18.1

```

## 创建散点图

下面的脚本将为 wt（重量）和 mpg（英里每加仑）之间的关系创建一个散点图。

[*现场演示*](http://tpcg.io/yVvVGa) *```
# Get the input values.
input <- mtcars[,c('wt','mpg')]

# Give the chart file a name.
png(file = "scatterplot.png")

# Plot the chart for cars with weight between 2.5 to 5 and mileage between 15 and 30.
plot(x = input$wt,y = input$mpg,
   xlab = "Weight",
   ylab = "Milage",
   xlim = c(2.5,5),
   ylim = c(15,30),		 
   main = "Weight vs Milage"
)

# Save the file.
dev.off()

```

当我们执行上面的代码时，它会产生以下结果 -

![使用 R 绘制散点图](img/941eadeecc7a044fc7e053b550a69b61.png)

## 散点图矩阵

当我们有两个以上变量并且我们想要找到一个变量与其余变量之间的相关性时，我们使用散点图矩阵。我们使用**pairs()**函数创建散点图矩阵。

### 句法

在 R 中创建散点图矩阵的基本语法是 -

```
pairs(formula, data)

```

以下是所使用参数的描述 -

*   **公式**表示成对使用的一系列变量。

*   **data**表示从中获取变量的数据集。

### 例子

每个变量都与剩余的每个变量配对。为每对绘制散点图。

[*现场演示*](http://tpcg.io/aiaS5F) *```
# Give the chart file a name.
png(file = "scatterplot_matrices.png")

# Plot the matrices between 4 variables giving 12 plots.

# One variable with 3 others and total 4 variables.

pairs(~wt+mpg+disp+cyl,data = mtcars,
   main = "Scatterplot Matrix")

# Save the file.
dev.off()

```

当执行上面的代码时，我们得到以下输出。

![使用 R 绘制散点图矩阵](img/48f55bf41ebd1cc84079eb6b94fc1be0.png)***