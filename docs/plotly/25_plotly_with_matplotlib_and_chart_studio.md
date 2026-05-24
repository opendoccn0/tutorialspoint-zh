# 使用 Matplotlib 和 Chart Studio 绘图

* * *

本章介绍名为 Matplotlib 的数据可视化库和名为 Chart Studio 的在线绘图工具。

## Matplotlib

Matplotlib 是一个流行的 Python 数据可视化库，能够生成可用于生产的静态图。您可以借助**plotly.tools模块中的****mpl_to_plotly()**函数将静态**matplotlib图形**转换为交互式绘图。

 ****以下脚本使用**Matplotlib 的 PyPlot API生成****正弦波线图**。

 **```
from matplotlib import pyplot as plt
import numpy as np
import math 
#needed for definition of pi
x = np.arange(0, math.pi*2, 0.05)
y = np.sin(x)
plt.plot(x,y)
plt.xlabel("angle")
plt.ylabel("sine")
plt.title('sine wave')
plt.show()

```

现在我们将其转换为绘图，如下所示 -

```
fig = plt.gcf()
plotly_fig = tls.mpl_to_plotly(fig)
py.iplot(plotly_fig)

```

代码的输出如下所示 -

![Matplotlib](img/8d621431b4fa5488a83a977313e0ad35.png)

## 图表工作室

Chart Studio 是 Plotly 提供的在线绘图制作工具。它提供了一个图形用户界面，用于将数据导入网格并进行分析以及使用统计工具。可以嵌入或下载图表。它主要用于更快、更高效地创建图表。

登录到plotly的帐户后，通过访问链接[https://plot.ly/create](https://chart-studio.plot.ly/create/)启动图表工作室应用程序。该网页在绘图区域下方提供了一个空白工作表。**Chart Studio 允许您通过按 +跟踪按钮**添加绘图跟踪。

![图表工作室](img/c1c6ef7168eeccb379602d4b3b747215.png)

菜单中提供了各种绘图结构元素，例如注释、样式等以及保存、导出和共享绘图的工具。

让我们在工作表中添加数据，并从迹线类型中添加**选择条形图迹线。**

![选择酒吧](img/e1026b5aaf12d6ae302103a46c1a8ee1.png)

单击类型文本框并选择条形图。

![选择栏](img/8d738b4d4ed4773e065cb48b629e0845.png)

然后，提供**x**轴和**y**轴的数据列并输入绘图标题。

![数据列](img/1d56d505f476f87eabc08255db7a8058.png)******