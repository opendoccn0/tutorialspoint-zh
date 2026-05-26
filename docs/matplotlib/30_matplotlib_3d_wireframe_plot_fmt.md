# Matplotlib - 3D 线框图

---

线框图采用值网格并将其投影到指定的三维表面上，并且可以使生成的三维形式非常容易可视化。`plot_wireframe()`函数用于此目的 -

```python
from mpl_toolkits import mplot3d
import numpy as np
import matplotlib.pyplot as plt
def f(x, y):
   return np.sin(np.sqrt(x ** 2 + y ** 2))

x = np.linspace(-6, 6, 30)
y = np.linspace(-6, 6, 30)

X, Y = np.meshgrid(x, y)
Z = f(X, Y)

fig = plt.figure()
ax = plt.axes(projection='3d')
ax.plot_wireframe(X, Y, Z, color='black')
ax.set_title('wireframe')
plt.show()
```

上面的代码行将生成以下输出 -

![线框](img/213e3d29c2c28aa00fb26970efd8ada9.png)