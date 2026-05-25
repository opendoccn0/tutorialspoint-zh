# Bokeh - 轴

在本章中，我们将讨论各种类型的轴。

| 先生编号 | 轴 | 描述 |
| --- | --- | --- |
| 1 | 分类轴 | Bokeh图显示沿 x 轴和 y 轴的数值数据。为了沿任一轴使用分类数据，我们需要指定 `FactorRange` 来指定其中一个轴的分类维度。 |
| 2 | 对数刻度轴 | 如果 x 和 y 数据系列之间存在幂律关系，则最好在两个轴上使用对数刻度。 |
| 3 | 双轴 | 可能需要在单个绘图上显示代表不同范围的多个轴。可以通过定义`extra_x_range`和`extra_y_range`属性来配置图形对象 |

## 分类轴

在目前的示例中，Bokeh图显示了沿 x 轴和 y 轴的数值数据。为了沿任一轴使用分类数据，我们需要指定 `FactorRange` 来指定其中一个轴的分类维度。例如，使用给定列表中的字符串作为 x 轴 -

```
langs = ['C', 'C++', 'Java', 'Python', 'PHP']
fig = figure(x_range = langs, plot_width = 300, plot_height = 300)
```

### 例子

在下面的示例中，显示了一个简单的条形图，显示了注册提供的各种课程的学生人数。

```
from bokeh.plotting import figure, output_file, show
langs = ['C', 'C++', 'Java', 'Python', 'PHP']
students = [23,17,35,29,12]
fig = figure(x_range = langs, plot_width = 300, plot_height = 300)
fig.vbar(x = langs, top = students, width = 0.5)
show(fig)
```

### 输出

![分类轴](img/b445fd1a89ca81fb8e40bf2d9bd705f9.png)

要以不同的颜色显示每个条形，请将 `vbar()` 函数的颜色属性设置为颜色值列表。

```
cols = ['red','green','orange','navy', 'cyan']
fig.vbar(x = langs, top = students, color = cols,width=0.5)
```

### 输出

![Plotly](img/1dd64af417fb1a03dfa020768295d2ca.png)

要使用 `vbar_stack()` 或 `hbar_stack()` 函数渲染垂直（或水平）堆叠条，请将 `stackers` 属性设置为要连续堆叠的字段列表，并将 `source` 属性设置为包含与每个字段对应的值的 dict 对象。

在下面的示例中，`sales` 是一个字典，显示三个月内三种产品的销售数据。

```
from bokeh.plotting import figure, output_file, show
products = ['computer','mobile','printer']
months = ['Jan','Feb','Mar']
sales = {'products':products,
   'Jan':[10,40,5],
   'Feb':[8,45,10],
   'Mar':[25,60,22]}
cols = ['red','green','blue']#,'navy', 'cyan']
fig = figure(x_range = products, plot_width = 300, plot_height = 300)
fig.vbar_stack(months, x = 'products', source = sales, color = cols,width = 0.5)
show(fig)
```

### 输出

![销售词典](img/73ae20dbdad8699a09e5a44c16c21e5b.png)

分组条形图是通过在`bokeh.transform`模块中的 `dodge()` 函数的帮助下指定条形的视觉位移来获得的。

`dodge()` 函数为每个条形图引入相对偏移，从而实现组的视觉印象。在以下示例中，`vbar()` 字形对于特定月份的每组条形图以 0.25 的偏移量分隔。

```
from bokeh.plotting import figure, output_file, show
from bokeh.transform import dodge
products = ['computer','mobile','printer']
months = ['Jan','Feb','Mar']
sales = {'products':products,
   'Jan':[10,40,5],
   'Feb':[8,45,10],
   'Mar':[25,60,22]}
fig = figure(x_range = products, plot_width = 300, plot_height = 300)
fig.vbar(x = dodge('products', -0.25, range = fig.x_range), top = 'Jan',
   width = 0.2,source = sales, color = "red")
fig.vbar(x = dodge('products', 0.0, range = fig.x_range), top = 'Feb',
   width = 0.2, source = sales,color = "green")
fig.vbar(x = dodge('products', 0.25, range = fig.x_range), top = 'Mar',
   width = 0.2,source = sales,color = "blue")
show(fig)
```

### 输出

![视觉位移](img/9005c5de59954c722282f3084afd62b4.png)

## 对数刻度轴

当图的一个轴上的值随着另一个轴上的值呈指数增长而另一个轴上的值线性增加时，通常需要将前一个轴上的数据以对数刻度显示。例如，如果 x 和 y 数据系列之间存在幂律关系，则最好在两个轴上使用对数刻度。

Bokeh.plotting API 的 `figure()` 函数接受 `x_axis_type` 和 `y_axis_type` 作为参数，可以通过传递“log”作为这些参数之一的值来将其指定为对数轴。

第一张图显示了 x 和 10x 之间的线性标度图。在第二张图中，`y_axis_type` 设置为“log”

```
from bokeh.plotting import figure, output_file, show
x = [0.1, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0]
y = [10**i for i in x]
fig = figure(title = 'Linear scale example',plot_width = 400, plot_height = 400)
fig.line(x, y, line_width = 2)
show(fig)
```

### 输出

![对数刻度轴](img/ecfc098ec8bf811a1a5e78c51e0fccb4.png)

现在更改 `figure()` 函数来配置 `y_axis_type='log'`

```
fig = figure(title = 'Linear scale example',plot_width = 400, plot_height = 400, y_axis_type = "log")
```

### 输出

![线性标尺](img/e6fdfaa56a31251c8e0653dca1187601.png)

## 双轴

在某些情况下，可能需要在单个绘图上显示表示不同范围的多个轴。可以通过定义 `extra_x_range` 和 `extra_y_range` 属性来配置图形对象。在向图形添加新字形时，将使用这些命名范围。

我们尝试在同一图中显示正弦曲线和直线。两个字形都有不同范围的 y 轴。正弦曲线和直线的 x 和 y 数据系列通过以下方式获得 -

```
from numpy import pi, arange, sin, linspace
x = arange(-2*pi, 2*pi, 0.1)
y = sin(x)
y2 = linspace(0, 100, len(y))
```

这里，x 和 y 之间的图表示正弦关系，x 和 y2 之间的图是直线。`Figure` 对象使用显式 `y_range` 进行定义，并添加表示正弦曲线的线字形，如下所示 -

```
fig = figure(title = 'Twin Axis Example', y_range = (-1.1, 1.1))
fig.line(x, y, color = "red")
```

我们需要一个额外的 y 范围。它定义为 -

```
fig.extra_y_ranges = {"y2": Range1d(start = 0, end = 100)}
```

要在右侧添加额外的 y 轴，请使用 `add_layout()` 方法。将代表 x 和 y2 的新线字形添加到图中。

```
fig.add_layout(LinearAxis(y_range_name = "y2"), 'right')
fig.line(x, y2, color = "blue", y_range_name = "y2")
```

这将产生具有双 y 轴的图。完整代码和输出如下 -

```
from numpy import pi, arange, sin, linspace
x = arange(-2*pi, 2*pi, 0.1)
y = sin(x)
y2 = linspace(0, 100, len(y))
from bokeh.plotting import output_file, figure, show
from bokeh.models import LinearAxis, Range1d
fig = figure(title='Twin Axis Example', y_range = (-1.1, 1.1))
fig.line(x, y, color = "red")
fig.extra_y_ranges = {"y2": Range1d(start = 0, end = 100)}
fig.add_layout(LinearAxis(y_range_name = "y2"), 'right')
fig.line(x, y2, color = "blue", y_range_name = "y2")
show(fig)
```

### 输出

![双轴](img/56562b0686921841f46edb8c1a8c914e.png)