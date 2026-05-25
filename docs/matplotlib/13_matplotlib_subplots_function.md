# Matplotlib - Subplots() 函数

* * *

Matplotlib 的spyplot API 有一个名为 subplots() 的便捷函数，它充当实用程序包装器，有助于在一次调用中创建子图的常见布局，包括封闭的图形对象。

```
Plt.subplots(nrows, ncols)

```

该函数的两个整数参数指定子图网格的行数和列数。该函数返回一个图形对象和一个包含等于 nrows*ncols 的轴对象的元组。每个轴对象都可以通过其索引进行访问。在这里，我们创建一个 2 行 x 2 列的子图，并在每个子图中显示 4 个不同的图。

```
import matplotlib.pyplot as plt
fig,a =  plt.subplots(2,2)
import numpy as np
x = np.arange(1,5)
a[0][0].plot(x,x*x)
a[0][0].set_title('square')
a[0][1].plot(x,np.sqrt(x))
a[0][1].set_title('square root')
a[1][0].plot(x,np.exp(x))
a[1][0].set_title('exp')
a[1][1].plot(x,np.log10(x))
a[1][1].set_title('log')
plt.show()

```

上面的代码行生成以下输出 -

![子图函数](img/15b794793b4d6f83a6b439b9936dd4c0.png)