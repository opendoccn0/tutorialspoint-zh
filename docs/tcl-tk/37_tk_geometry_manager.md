# Tk - 几何管理器

* * *

几何管理器用于管理窗口和其他框架的几何形状。我们可以用它来处理窗口和框架的位置和大小。布局[小部件](/tcl-tk/tk_layout_widgets.htm)就是用于此目的。

## 定位和尺寸调整

定位和调整窗口大小的语法如下所示 -

```
wm geometry . wxh+/-x+/-y

```

这里，w指的是宽度，h指的是高度。它后面跟着一个“+”或“-”符号，接下来的数字指的是屏幕上的 x 位置。同样，下面带有数字的“+”或“-”符号指的是屏幕上的 y 位置

下面显示了上述语句的一个简单示例 -。

```
#!/usr/bin/wish

wm geometry . 300x200+100+100

```

当我们运行上面的程序时，我们将得到以下输出 -

![GeometryManager1 示例](img/eaf6128558000245a6b7307d89b5132d.png)

## 网格几何

网格几何的语法如下所示 -

```
grid gridName -column number -row number -columnspan number -rowspan number

```

列、行、列跨度或行跨度有助于提供网格几何形状。

下面显示了上述语句的一个简单示例 -

```
#!/usr/bin/wish

frame .myFrame1 -background red  -height 100 -width 100
frame .myFrame2 -background blue -height 100 -width 50
grid .myFrame1 -columnspan 10 -rowspan 10 -sticky w
grid .myFrame2 -column 10 -row 2

```

当我们运行上面的程序时，我们将得到以下输出 -

![网格几何](img/33ba4f4fb16f068782085e01fcc6cb5e.png)