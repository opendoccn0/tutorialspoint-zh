# Plotly - 添加按钮下拉菜单

Plotly 通过在绘图区域使用不同的控件（例如按钮、下拉菜单和滑块等）提供高度的交互性。这些控件与绘图布局的 `updatemenu` 属性合并在一起。您可以通过指定要调用的方法来添加按钮及其行为。

## 方法类型

有四种可能的方法可以与按钮关联，如下所示：

*   `restyle` - 修改数据或数据属性
*   `relayout` - 修改布局属性
*   `update` - 修改数据和布局属性
*   `animate` - 开始或暂停动画

## 使用 `restyle` 方法

修改图形的数据和数据属性时应使用 `restyle` 方法。在以下示例中，`Updatemenu()` 方法通过 `restyle` 方法将两个按钮添加到布局中。

```python
go.layout.Updatemenu(
    type = "buttons",
    direction = "left",
    buttons = list([
        dict(args = ["type", "box"], label = "Box", method = "restyle"),
        dict(args = ["type", "violin"], label = "Violin", method = "restyle" )]
    )
)
```

`type` 属性的值默认为 `buttons`。要呈现按钮的下拉列表，请将类型更改为 `dropdown`。在按上述方式更新其布局之前，将 Box 跟踪添加到 `Figure` 对象。根据单击的按钮呈现箱线图和小提琴图的完整代码如下：

```python
import plotly.graph_objs as go
fig = go.Figure()
fig.add_trace(go.Box(y = [1140,1460,489,594,502,508,370,200]))
fig.layout.update(
    updatemenus = [
        go.layout.Updatemenu(
            type = "buttons", direction = "left", buttons=list(
                [
                    dict(args = ["type", "box"], label = "Box", method = "restyle"),
                    dict(args = ["type", "violin"], label = "Violin", method = "restyle")
                ]
            ),
            pad = {"r": 2, "t": 2},
            showactive = True,
            x = 0.11,
            xanchor = "left",
            y = 1.1,
            yanchor = "top"
        ),
    ]
)
iplot(fig)
```

代码的输出如下：

![小提琴按钮](img/ff5f0943c7515cc44e090c378a9b989e.png)

单击“小提琴”按钮可显示相应的小提琴图。

![下拉列表按钮](img/87de25b4935631a5c9b03104a56dccc8.png)

如上所述，`Updatemenu()` 方法中 `type` key 的值被分配给 `dropdown` 以显示按钮的下拉列表。该图如下所示：

![更新方法](img/c036c8aabacc61174f8673eeba7c4fa5.png)

## 使用 `update` 方法

修改图表的数据和布局部分时应使用 `update` 方法。以下示例演示了如何更新以及显示哪些迹线，同时更新布局属性（例如图表标题）。对应于正弦波和余弦波的两条散点迹线被添加到 `Figure` 对象中。`visible` 属性为 `True` 的迹线将显示在绘图上，而其他迹线将被隐藏。

```python
import numpy as np
import math #needed for definition of pi

xpoints = np.arange(0, math.pi*2, 0.05)
y1 = np.sin(xpoints)
y2 = np.cos(xpoints)
fig = go.Figure()
# Add Traces
fig.add_trace(
    go.Scatter(
        x = xpoints, y = y1, name = 'Sine'
    )
)
fig.add_trace(
    go.Scatter(
        x = xpoints, y = y2, name = 'cos'
    )
)
fig.layout.update(
    updatemenus = [
        go.layout.Updatemenu(
            type = "buttons", direction = "right", active = 0, x = 0.1, y = 1.2,
            buttons = list(
                [
                    dict(
                        label = "first", method = "update",
                        args = [{"visible": [True, False]},{"title": "Sine"} ]
                    ),
                    dict(
                        label = "second", method = "update",
                        args = [{"visible": [False, True]},{"title": "Cos"}]
                    )
                ]
            )
        )
    ]
)
iplot(fig)
```

最初，将显示正弦曲线。如果单击第二个按钮，则会出现 `cos` 迹线。请注意，图表标题也会相应更新。

![正弦曲线](img/8f5d4f2031abda16a74c69b487147837.png)

## 使用 `animate` 方法

为了使用 `animate` 方法，我们需要向 `Figure` 对象添加一个或多个 `Frame`。除了数据和布局之外，框架还可以作为图对象中的键添加。帧关键点指向一系列图形，触发动画时将循环显示每个图形。

您可以通过向布局添加 `updatemenus` 数组来添加、播放和暂停按钮以在图表中引入动画。

```python
"updatemenus": [{
    "type": "buttons", "buttons": [{
        "label": "Your Label", "method": "animate", "args": [frames]
    }]
}]
```

在以下示例中，首先绘制散点曲线轨迹。然后添加帧，它是 50 个 `Frame` 对象的列表，每个对象代表曲线上的一个红色标记。请注意，按钮的 `args` 属性设置为 `None`，因此所有帧都具有动画效果。

```python
import numpy as np
t = np.linspace(-1, 1, 100)
x = t + t ** 2
y = t - t ** 2
xm = np.min(x) - 1.5
xM = np.max(x) + 1.5
ym = np.min(y) - 1.5
yM = np.max(y) + 1.5
N = 50
s = np.linspace(-1, 1, N)
#s = np.arange(0, math.pi*2, 0.1)
xx = s + s ** 2
yy = s - s ** 2
fig = go.Figure(
    data = [
        go.Scatter(x = x, y = y, mode = "lines", line = dict(width = 2, color = "blue")),
        go.Scatter(x = x, y = y, mode = "lines", line = dict(width = 2, color = "blue"))
    ],
    layout = go.Layout(
        xaxis=dict(range=[xm, xM], autorange=False, zeroline=False),
        yaxis=dict(range=[ym, yM], autorange=False, zeroline=False),
        title_text="Moving marker on curve",
        updatemenus=[
            dict(type="buttons", buttons=[dict(label="Play", method="animate", args=[None])])
        ]
    ),
    frames = [go.Frame(
        data = [
            go.Scatter(
                x = [xx[k]], y = [yy[k]], mode = "markers", marker = dict(
                    color = "red", size = 10
                )
            )
        ]
    )
    for k in range(N)]
)
iplot(fig)
```

代码的输出如下所示：

![播放按钮](img/35ebdd00531b6931848b8553328d8606.png)

单击“播放”按钮时，红色标记将开始沿着曲线移动。