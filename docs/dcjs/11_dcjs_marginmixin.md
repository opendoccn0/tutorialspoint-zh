# DC.js - marginMixin

* * *

**marginMixin**为行图和坐标网格图提供边距实用函数。marginMixin 的层次结构如下图定义。

![边缘混合](img/1fbee0554bf2ff38b6059bc0e5dcfcc1.png)

marginMixin 提供了一种方法来设置基于坐标轴的图表的边距。

## 边距（[边距]）

获取或设置图表的左、右、上、下边距。图表的默认边距如下 -

```
a. Right - 50
a. Left - 30
a. Top - 10
a. Bottom - 30

```

```
var rightMargin = chart.margins().right; // 50 by default
chart.margins().bottom = 60;

```