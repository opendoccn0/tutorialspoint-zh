# Matplotlib - PyLab 模块

***

PyLab 是 Matplotlib 面向对象绘图库的程序接口。Matplotlib 是整个包；`matplotlib.pyplot` 是 Matplotlib 中的一个模块；PyLab 是与 Matplotlib 一起安装的模块。

PyLab 是一个便捷模块，可在单个名称空间中批量导入 `matplotlib.pyplot`（用于绘图）和 NumPy（用于数学和处理数组）。尽管许多示例使用 PyLab，但不再推荐。

## 基本绘图

绘制曲线是使用 `plot` 命令完成的。它需要一对相同长度的数组（或序列） -

```python
from numpy import *
from pylab import *
x = linspace(-3, 3, 30)
y = x**2
plot(x, y)
show()
```

上面的代码行生成以下输出 -

![基本绘图](img/26b324317e1d999c1306924873018b9e.png)

要绘制符号而不是线条，请提供额外的字符串参数。

| 符号 | `-`, `--`, `-.`, `,`, `.`, `o`, `^`, `v`, `<`, `>`, `s`, `+`, `x`, `D`, `d`, `1`, `2`, `3`, `4`, `h`, `H`, `p`, `|`, `_` |
| 颜色 | `b`, `g`, `r`, `c`, `m`, `y`, `k`, `w` |

现在，考虑执行以下代码 -

```python
from pylab import *
x = linspace(-3, 3, 30)
y = x**2
plot(x, y, 'r.')
show()
```

它绘制红点，如下所示 -

![附加字符串参数](img/d8fd7268f3345bfa845f41127905070a.png)

绘图可以重叠。只需使用多个绘图命令即可。使用 `clf()` 清除绘图。

```python
from pylab import *
plot(x, sin(x))
plot(x, cos(x), 'r-')
plot(x, -sin(x), 'g--')
show()
```

上面的代码行生成以下输出 -

![多个绘图命令](img/38be7492bd6758855a9f5f4ddcf933b5.png)