# Bokeh - 设置范围

***

Bokeh 会根据正在处理的数据集自动设置绘图数据轴的数值范围。但是，有时您可能想要显式定义 x 轴和 y 轴上的值范围。这是通过将 `x_range` 和 `y_range` 属性分配给 `figure()` 函数来完成的。

这些范围是在 `range1d()` 函数的帮助下定义的。

## 例子

```
xrange = range1d(0,10)

```

要使用此范围对象作为 `x_range` 属性，请使用以下代码 -

```
fig = figure(x,y,x_range = xrange)

```