# Bokeh - 面积图

面积图是共享共同索引的两个系列之间的填充区域。Bokeh 的 `Figure` 类有两种方法，如下所示 -

## `varea()`

`varea()` 方法的输出是一个垂直有向区域，具有一个 `x` 坐标数组和两个 `y` 坐标数组 `y1` 和 `y2`，这两个数组将在其间填充。

| 序号 | 参数 | 描述 |
| :--- | :--- | :--- |
| 1 | `x` | 区域点的 `x` 坐标。 |
| 2 | `y1` | 区域一侧的点的 `y` 坐标。 |
| 3 | `y2` | 区域另一侧的点的 `y` 坐标。 |

### 例子

```python
from bokeh.plotting import figure, output_file, show
fig = figure()
x = [1, 2, 3, 4, 5]
y1 = [2, 6, 4, 3, 5]
y2 = [1, 4, 2, 2, 3]
fig.varea(x = x,y1 = y1,y2 = y2)
output_file('area.html')
show(fig)
```

### 输出

![瓦雷亚](img/388c2894fb4ec9b709cb5788f71cff4e.png)

## `harea()`

另一方面，`harea()` 方法需要 `x1`、`x2` 和 `y` 参数。

| 序号 | 参数 | 描述 |
| :--- | :--- | :--- |
| 1 | `x1` | 区域一侧的点的 `x` 坐标。 |
| 2 | `x2` | 区域另一侧的点的 `x` 坐标。 |
| 3 | `y` | 区域点的 `y` 坐标。 |

### 例子

```python
from bokeh.plotting import figure, output_file, show
fig = figure()
y = [1, 2, 3, 4, 5]
x1 = [2, 6, 4, 3, 5]
x2 = [1, 4, 2, 2, 3]
fig.harea(x1 = x1,x2 = x2,y = y)
output_file('area.html')
show(fig)
```

### 输出

![哈雷亚](img/05d236eba1ecc3166505716b5121f98e.png)