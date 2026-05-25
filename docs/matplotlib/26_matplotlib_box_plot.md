# Matplotlib - 箱线图

* * *

箱形图也称为须状图，显示一组数据的摘要，其中包含最小值、第一四分位数、中位数、第三四分位数和最大值。在箱线图中，我们从第一个四分位数到第三个四分位数绘制一个方框。一条垂直线穿过中间的盒子。须线从每个四分位数到最小值或最大值。

![箱形图](img/03c369f31f9e2f5a4c0794e9625c341e.png)

让我们为箱线图创建数据。我们使用**numpy.random.normal()**函数来创建假数据。它需要三个参数：正态分布的平均值和标准差，以及所需值的数量。

```
np.random.seed(10)
collectn_1 = np.random.normal(100, 10, 200)
collectn_2 = np.random.normal(80, 30, 200)
collectn_3 = np.random.normal(90, 20, 200)
collectn_4 = np.random.normal(70, 25, 200)

```

我们上面创建的数组列表是创建箱线图所需的唯一输入。使用**data_to_plot**代码行，我们可以使用以下代码创建箱线图 -

```
fig = plt.figure()
# Create an axes instance
ax = fig.add_axes([0,0,1,1])
# Create the boxplot
bp = ax.boxplot(data_to_plot)
plt.show()

```

上面的代码行将生成以下输出 -

![代码行](img/dfea78cb55505df9f83e3f6eb676d296.png)