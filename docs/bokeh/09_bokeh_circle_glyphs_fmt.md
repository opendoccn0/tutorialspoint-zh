# Bokeh - 圆形字形

图形对象有许多方法，可以使用这些方法绘制不同形状的矢量化字形，例如`圆形、矩形、多边形`等。

以下方法可用于绘制`圆形字形`：

## `Circle()`

`Circle()`方法向图形添加一个圆形字形，并需要其中心的`x`和`y`坐标。此外，还可以借助`fill_color`、`line-color`、`line_width`等参数进行配置。

## `Circle_cross()`

`Circle_cross()`方法添加带有穿过中心的“+”十字的圆形字形。

## `Circle_x()`

`Circle_x()`方法添加一个带有穿过中心的“X”十字的圆。

## 例子

以下示例显示了添加到Bokeh图中的各种圆形字形的使用：

```python
from bokeh.plotting import figure, output_file, show
plot = figure(plot_width = 300, plot_height = 300)
plot.circle(x = [1, 2, 3], y = [3,7,5], size = 20, fill_color = 'red')
plot.circle_cross(x = [2,4,6], y = [5,8,9], size = 20, fill_color = 'blue',fill_alpha = 0.2, line_width = 2)
plot.circle_x(x = [5,7,2], y = [2,4,9], size = 20, fill_color = 'green',fill_alpha = 0.6, line_width = 2)
show(plot)
```

## 输出

![圆十字](img/ff69c0c6042447cc875b1947600bcc82.png)