# Plotly - 使用 Jupyter Notebook 内联绘图

* * *

在本章中，我们将研究如何使用 Jupyter Notebook 进行内联绘图。

为了在笔记本内显示绘图，您需要启动plotly的笔记本模式，如下所示 -

```
from plotly.offline import init_notebook_mode
init_notebook_mode(connected = True)

```

保持脚本的其余部分不变，并按**Shift+Enter**运行笔记本单元。图表将在笔记本内部离线显示。

```
import plotly
plotly.tools.set_credentials_file(username = 'lathkar', api_key = '************')
from plotly.offline import iplot, init_notebook_mode
init_notebook_mode(connected = True)

import plotly
import plotly.graph_objs as go
import numpy as np
import math #needed for definition of pi

xpoints = np.arange(0, math.pi*2, 0.05)
ypoints = np.sin(xpoints)
trace0 = go.Scatter(
   x = xpoints, y = ypoints
)
data = [trace0]
plotly.offline.iplot({ "data": data,"layout": go.Layout(title="Sine wave")})

```

Jupyter 笔记本输出如下所示 -

![Jupyter笔记本](img/a618eec06573a7760e7bb76ea5883183.png)

绘图输出在**右上角显示一个****工具栏**。它包含用于下载**png、放大****和缩小、框和套索、选择和悬停的按钮。**

******![工具栏](img/7d7e52fdac4a10de079c70ed51da3f1c.png)******