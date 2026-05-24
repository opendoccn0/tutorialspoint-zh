# ggplot2 - 主题

* * *

在本章中，我们将重点讨论如何使用自定义主题来更改工作区的外观和感觉。我们将使用“ggthemes”包来理解R工作区中主题管理的概念。

让我们实施以下步骤来使用上述数据集中所需的主题。

## GG主题

在 R 工作区中安装“ggthemes”包以及所需的包。

```
> install.packages("ggthemes")
> Library(ggthemes)

```

![GG主题](img/e862655d2d7c0d596fce4b94f01d74fa.png)

实施新主题，以生产年份和排量产生制造商的传奇。

```
> library(ggthemes)
> ggplot(mpg, aes(year, displ, color=factor(manufacturer)))+
+ geom_point()+ggtitle("This plot looks a lot different from the default")+
+ theme_economist()+scale_colour_economist()

```

![实施新主题](img/477304ce1cb3cce50624059eb145c448.png)

可以看出，与以前的主题管理相比，刻度文本、图例和其他元素的默认大小有点小。一次更改所有文本元素的大小非常容易。这可以通过创建自定义主题来完成，我们可以在下面的步骤中观察到所有元素的大小都是相对于 base_size (rel()) 的。

```
> theme_set(theme_gray(base_size = 30))
> ggplot(mpg, aes(x=year, y=class))+geom_point(color="red")

```

![实施新主题](img/1a5e87cefcf4708b82556f5efb83787a.png)