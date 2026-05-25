# Matplotlib - Subplot2grid() 函数

* * *

此函数为在网格的特定位置创建轴对象提供了更大的灵活性。它还允许轴对象跨越多行或多列。

```
Plt.subplot2grid(shape, location, rowspan, colspan)

```

在以下示例中，图形对象的 3X3 网格填充了行和列跨度大小不同的轴对象，每个对象显示不同的图。

```
import matplotlib.pyplot as plt
a1 = plt.subplot2grid((3,3),(0,0),colspan = 2)
a2 = plt.subplot2grid((3,3),(0,2), rowspan = 3)
a3 = plt.subplot2grid((3,3),(1,0),rowspan = 2, colspan = 2)
import numpy as np
x = np.arange(1,10)
a2.plot(x, x*x)
a2.set_title('square')
a1.plot(x, np.exp(x))
a1.set_title('exp')
a3.plot(x, np.log(x))
a3.set_title('log')
plt.tight_layout()
plt.show()

```

执行上述行代码后，将生成以下输出 -

![Subplot2grid 函数](img/d09fa29ebf0cbe361dcd89bd52753983.png)