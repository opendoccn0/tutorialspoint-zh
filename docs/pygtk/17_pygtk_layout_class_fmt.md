# PyGTK - 布局类

`gtk.Layout` 是一个类似于 `gtk.Fixed` 的容器小部件。通过指定绝对坐标将小部件放置在布局小部件中。然而，布局与固定小部件的不同之处如下：

*   布局小部件可以具有无限的宽度和高度。宽度和高度的最大值受无符号整数的大小限制。
*   `gtk.DrawingArea` 小部件可以包含在布局容器中。`DrawingArea` 是一个画布，可以在上面绘制线条、矩形等 2D 元素。
*   为了将布局容器放置在尺寸较小的顶层窗口中，可以将其与滚动条相关联，或者可以将其放置在 `ScrolledWindow` 中。

`gtk.Layout` 类具有以下构造函数：

```
gtk.Layout(hadjustment = None, vadjustment = None)
```

`hadjustment` 和 `vadjustment` 属性表示具有可调整有界值的对象。

下表列出了常用的布局方法：

| 方法 | 描述 |
| :--- | :--- |
| `put(widget, x, y)` | 将子部件放置在指定的坐标处 |
| `set_size(width, height)` | 将 `Layout` 容器的大小设置为指定的宽度和高度 |

当与其关联的调整发生更改时，布局对象会发出 `set_scroll_adjustment` 信号。

## 例子

在以下示例中，标签位于布局容器的中心，而布局容器又将放置在较小尺寸的顶层窗口中。因此，它首先添加到 `ScrolledWindow`，然后将 `ScrolledWindow` 添加到主窗口。

观察代码：

```
import gtk

class PyApp(gtk.Window):

    def __init__(self):
        super(PyApp, self).__init__()
        self.set_title("layout")
        self.set_size_request(300,200)
        self.set_position(gtk.WIN_POS_CENTER)
        sc = gtk.ScrolledWindow()
        lo = gtk.Layout()
        lo.set_size(400,400)
        button = gtk.Button("Press Me")
        lo.put(button, 125,200)
        sc.add(lo)
        self.add(sc)
        self.connect("destroy", gtk.main_quit)
        self.show_all()

PyApp()
gtk.main()
```

上面的代码将生成以下输出：

![布局](img/4e1f382de168ba63890caef730ae6175.png)