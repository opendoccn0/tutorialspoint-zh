# Matplotlib - 设置限制

* * *

Matplotlib 自动得出要沿绘图的 x、y（如果是 3D 绘图，则为 z 轴）轴显示的变量的最小值和最大值。但是，可以使用**set_xlim()**和**set_ylim()**函数显式设置限制。

在下图中，显示了 x 轴和 y 轴的自动缩放限制 -

```
import matplotlib.pyplot as plt
fig = plt.figure()
a1 = fig.add_axes([0,0,1,1])
import numpy as np
x = np.arange(1,10)
a1.plot(x, np.exp(x))
a1.set_title('exp')
plt.show()

```

![设定限制](img/9616a1f72c6ea3f378db5846eb2c811a.png)

现在我们将 x 轴的限制格式设置为（0 到 10），将 y 轴的限制格式设置为（0 到 10000） -

```
import matplotlib.pyplot as plt
fig = plt.figure()
a1 = fig.add_axes([0,0,1,1])
import numpy as np
x = np.arange(1,10)
a1.plot(x, np.exp(x),'r')
a1.set_title('exp')
a1.set_ylim(0,10000)
a1.set_xlim(0,10)
plt.show()

```

![格式化限制](img/216827abff2140d64c9e83f4fd77989f.png)