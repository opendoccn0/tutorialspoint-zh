# ggplot2 - 多面板图

* * *

多面板图意味着在单个图中一起创建多个图形。我们将使用`par()`函数通过传递图形参数`mfrow`和`mfcol`将多个图形放入单个图中。

这里我们将使用“AirQuality”数据集来实现多面板图。让我们首先了解数据集，看看如何创建多面板图。该数据集包含部署在意大利城市现场的气体多传感器设备的响应。记录每小时响应平均值以及来自认证分析仪的气体浓度参考值。

## par()函数的见解

了解`par()`函数以创建所需多面板图的维度。

```r
> par(mfrow=c(1,2))
> # set the plotting area into a 1*2 array
```

这将创建一个尺寸为 1*2 的空白图。

![par()函数洞察](img/3ecee4a7691801e56df9480b64101797.png)

现在使用以下命令创建上述数据集的条形图和饼图。使用图形参数`mfcol`也可以实现同样的现象。

## 创建多面板图

两者之间的唯一区别在于，`mfrow`按行填充子图区域，而`mfcol`按列填充。

```r
> Temperature <- airquality$Temp
> Ozone <- airquality$Ozone
> par(mfrow=c(2,2))
> hist(Temperature)
> boxplot(Temperature, horizontal=TRUE)
> hist(Ozone)
> boxplot(Ozone, horizontal=TRUE)
```

![创建多面板图](img/aec9bc95362f0a47cdce9bba3ebc3987.png)

箱线图和条形图是在单个窗口中创建的，基本上创建了多面板图。

`par`函数中尺寸发生变化的相同绘图如下所示 -

```r
par(mfcol = c(2, 2))
```

![箱线图和条形图](img/171a6c7812f2e006195d9a164e852b66.png)