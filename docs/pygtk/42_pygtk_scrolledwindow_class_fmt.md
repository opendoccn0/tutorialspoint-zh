# PyGTK - ScrolledWindow 类

创建滚动窗口是为了访问比父窗口更大的区域的其他小部件。一些小部件（例如 `TreeView` 和 `TextView`）本机支持滚动。对于其他标签或表格，应提供视口。

以下语法用于 `gtk.ScrolledWindow` 类的构造函数 -
```
sw = gtk.ScrolledWindow(hadj, vadj)
```

以下是 `gtk.ScrolledWindow` 类的方法 -
*   `ScrolledWindow.set_hadjustment()` - 这将水平调整设置为 `gtk.Adjustment` 对象
*   `ScrolledWindow.set_vadjustment()` - 这将垂直调整设置为 `gtk.Adjustment` 对象
*   `ScrolledWindow.set_Policy(hpolicy, vpolicy)` - 设置“hscrollbar_policy”和“vscrollbar_policy”属性。使用以下预定义常量之一 -
    *   `gtk.POLICY_ALWAYS` - 滚动条始终存在
    *   `gtk.POLICY_AUTOMATIC` - 滚动条仅在需要时才出现，即内容比窗口大
    *   `gtk.POLICY_NEVER` - 滚动条从不存在
*   `ScrolledWindow.add_with_viewport(child)` - 此方法用于将没有本机滚动功能的小部件（由 `child` 指定）添加到滚动窗口。这是一个方便的功能，相当于将 `child` 添加到 `gtk.Viewport`，然后将视口添加到滚动窗口。

以下代码在 `gtk.Table` 对象周围添加一个尺寸为 10 x 10 的滚动窗口。由于表格对象不支持自动调整，因此将其添加到视口中。
```
sw = gtk.ScrolledWindow()
table = gtk.Table(10,10)
```

使用两个嵌套循环添加 10 行，每行 10 列。每个单元格中都放置了一个 `gtk.Button` 小部件。
```
for i in range(1,11):
   for j in range(1,11):
      caption = "Btn"+str(j)+str(i)
      btn = gtk.Button(caption)
      table.attach(btn, i, i+1, j, j+1)
```

现在，这个足够大的表格与视口一起添加到滚动窗口中。
```
sw.add_with_viewport(table)
```

## 例子

观察以下代码 -
```
import gtk

class PyApp(gtk.Window):

    def __init__(self):
        super(PyApp, self).__init__()

        self.set_title("ScrolledWindow and Viewport")
        self.set_size_request(400,300)
        self.set_position(gtk.WIN_POS_CENTER)
        sw = gtk.ScrolledWindow()
        table = gtk.Table(10,10)
        table.set_row_spacings(10)
        table.set_col_spacings(10)
        for i in range(1,11):
            for j in range(1,11):
                caption = "Btn"+str(j)+str(i)
                btn = gtk.Button(caption)
                table.attach(btn, i, i+1, j, j+1)
        sw.add_with_viewport(table)
        self.add(sw)

        self.connect("destroy", gtk.main_quit)
        self.show_all()

PyApp()
gtk.main()
```

上面的代码将生成以下输出 -
![滚动窗口](img/ba897ce0db3b5c7779f1df55579270eb.png)