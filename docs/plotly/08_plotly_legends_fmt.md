# Plotly - 传奇

***

默认情况下，具有多条迹线的 Plotly 图表会自动显示图例。如果只有一条迹线，则不会自动显示。要显示，请将`Layout`对象的`showlegend`参数设置为`True`。

```python
layout = go.Layout(showlegend = True)
```

图例的默认标签是跟踪对象名称。要设置图例标签，请显式设置迹线的`name`属性。

在以下示例中，绘制了两条具有`name`属性的散点迹线。

```python
import numpy as np
import math #needed for definition of pi

xpoints = np.arange(0, math.pi*2, 0.05)
y1 = np.sin(xpoints)
y2 = np.cos(xpoints)
trace0 = go.Scatter(
   x = xpoints,
   y = y1,
   name='Sine'
)
trace1 = go.Scatter(
   x = xpoints,
   y = y2,
   name = 'cos'
)
data = [trace0, trace1]
layout = go.Layout(title = "Sine and cos", xaxis = {'title':'angle'}, yaxis = {'title':'value'})
fig = go.Figure(data = data, layout = layout)
iplot(fig)
```

该图如下所示 -

![图例跟踪对象](img/b6dfdf98e9762190d7ba8a99c34f2487.png)