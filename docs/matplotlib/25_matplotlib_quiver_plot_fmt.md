# Matplotlib - 箭袋图

颤动图将速度矢量显示为箭头，其分量 (`u`,`v`) 位于点 (`x`,`y`)。

```
quiver(x,y,u,v)
```

上述命令在 `x` 和 `y` 中每对相应元素中指定的坐标处将向量绘制为箭头。

## 参数

下表列出了 `Quiver` 图的不同参数 -

| X | 一维或二维数组、序列。箭头位置的 x 坐标 |
| y | 一维或二维数组、序列。箭头位置的 y 坐标 |
| 你 | 一维或二维数组、序列。箭头向量的 x 分量 |
| v | 一维或二维数组、序列。箭头向量的 y 分量 |
| C | 一维或二维数组、序列。箭头颜色 |

下面的代码绘制了一个简单的箭袋图 -

```
import matplotlib.pyplot as plt
import numpy as np
x,y = np.meshgrid(np.arange(-2, 2, .2), np.arange(-2, 2, .25))
z = x*np.exp(-x**2 - y**2)
v, u = np.gradient(z, .2, .2)
fig, ax = plt.subplots()
q = ax.quiver(x,y,u,v)
plt.show()
```

![更快的Plotly](img/6cd38cf5cceccf190163f59af5e2d6d2.png)