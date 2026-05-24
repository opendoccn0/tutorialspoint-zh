# ggplot2 - 背景颜色

* * *

有多种方法可以使用一个函数来改变绘图的整体外观，如下所述。但如果您想简单地更改面板的背景颜色，可以使用以下命令 -

## 实施小组背景

我们可以使用以下命令更改背景颜色，这有助于更改面板（panel.background） -

```
> ggplot(iris, aes(Sepal.Length, Species))+geom_point(color="firebrick")+
+ theme(panel.background = element_rect(fill = 'grey75'))

```

下图清楚地描绘了颜色的变化 -

![实施面板背景](img/3e2e8e1c71b1643ec88511dde34c35d4.png)

## 实施Panel.grid.major

我们可以使用属性“panel.grid.major”更改网格线，如下面的命令中所述 -

```
> ggplot(iris, aes(Sepal.Length, Species))+geom_point(color="firebrick")+
+    theme(panel.background = element_rect(fill = 'grey75'),
+    panel.grid.major = element_line(colour = "orange", size=2),
+    panel.grid.minor = element_line(colour = "blue"))

```

![实施面板背景](img/a96c7f2ce264bc6c079b908be69df1bf.png)

我们甚至可以更改绘图背景，特别是使用“plot.background”属性排除面板，如下所述 -

```
ggplot(iris, aes(Sepal.Length, Species))+geom_point(color="firebrick")+
+   theme(plot.background = element_rect(fill = 'pink'))

```

![剧情背景](img/f6b4ad83704bc20d144f09448f685972.png)