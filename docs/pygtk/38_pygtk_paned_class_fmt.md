# PyGTK - 窗格类

Paned 类是小部件的基类，它可以水平（`gtk.Hpaned`）或垂直（`gtk.Vpaned`）显示两个可调整窗格。使用 `pack1()` 和 `pack2()` 方法将子窗口小部件添加到窗格中。

窗格小部件在两个窗格之间绘制一个分隔滑块，并提供一个手柄来调整它们的相对宽度/高度。如果窗格内子部件的 `resize` 属性设置为 `True`，它将根据窗格的大小调整大小。

以下方法可用于 `HPaned` 以及 `VPaned` 类：

*   `Paned.add1(child)` - 这会将 `child` 指定的小部件添加到顶部或左侧窗格。
*   `Paned.add2(child)` - 这会将 `child` 指定的小部件添加到底部或右侧窗格。
*   `Paned.pack1(child, resize, Shrink)` - 这会将 `child` 指定的小部件添加到带有参数的顶部或左侧窗格中。如果 `resize` 为 `True`，则在调整窗格小部件的大小时，应调整子级的大小。如果 `Shrink` 为 `True`，则可以使 `child` 小于其最小大小请求。
*   `Paned.pack2(child, resize, Shrink)` - 设置两个窗格之间分隔线的位置。

两种类型的 `Paned` 小部件都会发出以下信号：

| 信号名称 | 描述 |
| :--- | :--- |
| `accept-position` | 当 `paned` 具有焦点时会发出此信号，导致具有焦点的子窗口小部件被激活。 |
| `cancel-position` | 当 `paned` 具有焦点时按下 `Esc` 键时会发出此信号。 |
| `move-handle` | 当窗格具有焦点并且分隔符移动时会发出此信号。 |

## 例子

以下示例使用 `gtk.Hpaned` 小部件。在左窗格中，添加了一个 `TreeView` 小部件，在右窗格中，添加了一个 `TextView` 小部件。当选择 `TreeView` 中的任何行时，它将发出 `row-activated` 信号，该信号连接到回调函数。`on_activated()` 函数检索行的文本并显示在文本视图面板中。

观察代码：

```python
import gtk, gobject

class PyApp(gtk.Window):
   def __init__(self):
      super(PyApp, self).__init__()
      self.set_title("HPaned widget Demo")
      self.set_default_size(250, 200)
      vp = gtk.HPaned()
      sw = gtk.ScrolledWindow()
      sw.set_policy(gtk.POLICY_AUTOMATIC, gtk.POLICY_AUTOMATIC)

      tree = gtk.TreeView()
      languages = gtk.TreeViewColumn()
      languages.set_title("GUI Toolkits")
      cell = gtk.CellRendererText()
      languages.pack_start(cell, True)
      languages.add_attribute(cell, "text", 0)
      treestore = gtk.TreeStore(str)
      it = treestore.append(None, ["Python"])

      treestore.append(it, ["PyQt"])
      treestore.append(it, ["wxPython"])
      treestore.append(it, ["PyGTK"])
      treestore.append(it, ["Pydide"])

      it = treestore.append(None, ["Java"])
      treestore.append(it, ["AWT"])
      treestore.append(it, ["Swing"])
      treestore.append(it, ["JSF"])
      treestore.append(it, ["SWT"])

      tree.append_column(languages)
      tree.set_model(treestore)

      vp.add1(tree)
      self.tv = gtk.TextView()
      vp.add2(self.tv)
      vp.set_position(100)
      self.add(vp)

      tree.connect("row-activated", self.on_activated)
      self.connect("destroy", gtk.main_quit)
      self.show_all()

   def on_activated(self, widget, row, col):
      model = widget.get_model()
      text = model[row][0]
      print text

      buffer = gtk.TextBuffer()
      buffer.set_text(text+" is selected")
      self.tv.set_buffer(buffer)

if __name__ == '__main__':
   PyApp()
   gtk.main()
```

上面的代码将生成以下输出：

![Hpaned 小部件演示](img/d55fb1f3830e8d0946f48ad1992f2a35.png)