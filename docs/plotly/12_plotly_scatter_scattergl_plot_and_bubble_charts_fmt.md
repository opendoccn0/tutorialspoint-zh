# 散点图、Scattergl图和气泡图

本章重点介绍散点图、Scattergl图和气泡图的详细信息。首先，我们来学习一下散点图。

## 散点图

散点图用于在水平轴和垂直轴上绘制数据点，以显示一个变量如何影响另一个变量。数据表中的每一行都由一个标记表示，该标记的位置取决于其在`X`轴和`Y`轴上设置的列中的值。

`graph_objs`模块（`go.Scatter`）的`scatter()`方法生成散点轨迹。这里，`mode`属性决定数据点的外观。`mode`的默认值是`lines`，显示连接数据点的连续线。如果设置为`markers`，则仅显示由小实心圆圈表示的数据点。当模式指定为`lines+markers`时，会显示圆形和线条。

在以下示例中，在笛卡尔坐标系中绘制三组随机生成的点的散点轨迹。下面解释了以不同模式属性显示的每条迹线。

```python
import numpy as np
N = 100
x_vals = np.linspace(0, 1, N)
y1 = np.random.randn(N) + 5
y2 = np.random.randn(N)
y3 = np.random.randn(N) - 5
trace0 = go.Scatter(
   x = x_vals,
   y = y1,
   mode = 'markers',
   name = 'markers'
)
trace1 = go.Scatter(
   x = x_vals,
   y = y2,
   mode = 'lines+markers',
   name = 'line+markers'
)
trace2 = go.Scatter(
   x = x_vals,
   y = y3,
   mode = 'lines',
   name = 'line'
)
data = [trace0, trace1, trace2]
fig = go.Figure(data = data)
iplot(fig)
```

`Jupyter`笔记本单元的输出如下 -

![Jupyter 笔记本电脑电池](img/0c450f59855b1b2c4df594066eb15fd4.png)

## Scattergl图

`WebGL`（Web图形库）是一种`JavaScript API`，用于在任何兼容的Web浏览器中渲染交互式`2D`和`3D`图形，而无需使用插件。`WebGL`与其他Web标准完全集成，允许图形处理单元（`GPU`）加速图像处理的使用。

在`Plotly`中，您可以使用`Scattergl()`代替`Scatter()`来实现`WebGL`，以提高速度、改进交互性以及绘制更多数据的能力。`go.Scattergl()`函数在涉及大量数据点时提供更好的性能。

```python
import numpy as np
N = 100000
x = np.random.randn(N)
y = np.random.randn(N)
trace0 = go.Scattergl(
   x = x, y = y, mode = 'markers'
)
data = [trace0]
layout = go.Layout(title = "scattergl plot ")
fig = go.Figure(data = data, layout = layout)
iplot(fig)
```

输出如下 -

![散点图](img/f98ac4067392a39b1586ea4df8b346ad.png)

## 气泡图

气泡图显示数据的三个维度。每个实体及其关联数据的三个维度都被绘制为一个圆盘（气泡），其中两个维度通过圆盘的`xy`位置表示，第三个维度通过其大小表示。气泡的大小由第三个数据系列中的值确定。

气泡图是散点图的变体，其中数据点被气泡替换。如果您的数据具有如下所示的三个维度，那么创建气泡图将是一个不错的选择。

| 公司 | 产品 | 销售 | 分享 |
| :--- | :--- | :--- | :--- |
| A | 13 | 2354 | 23 |
| B | 6 | 5423 | 47 |
| C | 23 | 2451 | 30 |

气泡图是通过`go.Scatter()`跟踪生成的。上述数据系列中的两个作为`x`和`y`属性给出。第三维由标记显示，其大小代表第三数据系列。在上述情况下，我们使用`产品`和`销售额`作为`x`和`y`属性，使用`市场份额`作为`marker_size`。

在`Jupyter`笔记本中输入以下代码。

```python
company = ['A','B','C']
products = [13,6,23]
sale = [2354,5423,4251]
share = [23,47,30]
fig = go.Figure(data = [go.Scatter(
   x = products, y = sale,
   text = [
      'company:'+c+' share:'+str(s)+'%' 
      for c in company for s in share if company.index(c)==share.index(s)
   ],
   mode = 'markers',
   marker_size = share, marker_color = ['blue','red','yellow'])
])
iplot(fig)
```

输出如下所示 -

![气泡图](img/6286d5c4f4e2edba156162cea81f61ef.png)