# Matplotlib - 网格

轴对象的 `grid()` 函数将图形内网格的可见性设置为打开或关闭。您还可以显示网格的主要/次要（或两者）刻度。此外，可以在 `grid()` 函数中设置 `color`、`ls` 和 `lw` 属性。

```python
import matplotlib.pyplot as plt
import numpy as np
fig, axes = plt.subplots(1,3, figsize = (12,4))
x = np.arange(1,11)
axes[0].plot(x, x**3, 'g',lw=2)
axes[0].grid(True)
axes[0].set_title('default grid')
axes[1].plot(x, np.exp(x), 'r')
axes[1].grid(color='b', ls = '-.', lw = 0.25)
axes[1].set_title('custom grid')
axes[2].plot(x,x)
axes[2].set_title('no grid')
fig.tight_layout()
plt.show()
```

![网格](img/b76d5f36cc1dd1eeb9e859c896774a0b.png)