# R - 折线图

* * *

折线图是通过在一系列点之间绘制线段来连接它们的图形。这些点按其坐标（通常是 x 坐标）值之一排序。折线图通常用于识别数据趋势。

R 中的plot **()**函数用于创建折线图。

### 句法

在 R 中创建折线图的基本语法是 -

```
plot(v,type,col,xlab,ylab)

```

以下是所使用参数的描述 -

*   **v**是包含数值的向量。

*   **type**采用值“p”仅绘制点，“l”仅绘制线，“o”则绘制点和线。

*   **xlab**是 x 轴的标签。

*   **ylab**是 y 轴的标签。

*   **main**是图表的标题。

*   **col**用于为点和线赋予颜色。

### 例子

使用输入向量和类型参数“O”创建简单的折线图。下面的脚本将在当前 R 工作目录中创建并保存折线图。

[*现场演示*](http://tpcg.io/Ua5dRH) *```
# Create the data for the chart.
v <- c(7,12,28,3,41)

# Give the chart file a name.
png(file = "line_chart.jpg")

# Plot the bar chart. 
plot(v,type = "o")

# Save the file.
dev.off()

```

当我们执行上面的代码时，它会产生以下结果 -

![使用 R 的折线图](img/3d579c71f8a16f16a247d5dea8f1cafc.png)

## 折线图标题、颜色和标签

折线图的功能可以通过使用附加参数来扩展。我们为点和线添加颜色，为图表添加标题，并为轴添加标签。

### 例子

[*现场演示*](http://tpcg.io/v5OW6y) *```
# Create the data for the chart.
v <- c(7,12,28,3,41)

# Give the chart file a name.
png(file = "line_chart_label_colored.jpg")

# Plot the bar chart.
plot(v,type = "o", col = "red", xlab = "Month", ylab = "Rain fall",
   main = "Rain fall chart")

# Save the file.
dev.off()

```

当我们执行上面的代码时，它会产生以下结果 -

![R 中标有标题的折线图](img/066cce149d7a286cbe9ba5dfc8ebce76.png)

## 折线图中的多条线

**使用lines()**函数可以在同一张图表上绘制多条线。

绘制第一条线后，lines() 函数可以使用附加向量作为输入来绘制图表中的第二条线，

[*现场演示*](http://tpcg.io/ArITw9) *```
# Create the data for the chart.
v <- c(7,12,28,3,41)
t <- c(14,7,6,19,3)

# Give the chart file a name.
png(file = "line_chart_2_lines.jpg")

# Plot the bar chart.
plot(v,type = "o",col = "red", xlab = "Month", ylab = "Rain fall", 
   main = "Rain fall chart")

lines(t, type = "o", col = "blue")

# Save the file.
dev.off()

```

当我们执行上面的代码时，它会产生以下结果 -

![R 中多条线的折线图](img/1ae5899a19b88e7c268c4dfc58dd71cd.png)***