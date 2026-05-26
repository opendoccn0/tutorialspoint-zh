# PyGTK - 单选按钮类

单个 `RadioButton` 小部件提供与 `CheckButton` 类似的功能。然而，当同一容器中存在多个单选按钮时，用户可以从可用选项之一中进行相互排斥的选择。如果容器中的每个单选按钮都属于同一组，则当选择其中一个时，其他按钮将自动取消选择。

## 构造函数

以下是 `gtk.RadioButton` 类的构造函数：

```
gtk.RadioButton(group = None, Label = None, unerline = None)
```

为了创建按钮组，请为第一个单选按钮提供 `group=None`，并为后续选项提供第一个按钮的对象作为组。

与 `ToggleButton` 和 `CheckButton` 的情况一样，`RadioButton` 也会发出“切换”信号。在下面给出的示例中，`gtk.RadioButton` 小部件的三个对象被放置在 `VBox` 中。所有这些都连接到回调函数 `on_selected()`，以处理切换信号。

回调函数识别源 `RadioButton` 小部件的标签并将其显示在 `VBox` 中放置的标签上。

## 例子

观察以下代码：

```
import gtk

class PyApp(gtk.Window):

    def __init__(self):
        super(PyApp, self).__init__()
        self.set_title("Radio Button")
        self.set_default_size(250, 200)
        self.set_position(gtk.WIN_POS_CENTER)
        vbox = gtk.VBox()

        btn1 = gtk.RadioButton(None, "Button 1")
        btn1.connect("toggled", self.on_selected)
        btn2 = gtk.RadioButton(btn1,"Button 2")
        btn2.connect("toggled", self.on_selected)
        btn3 = gtk.RadioButton(btn1,"Button 3")
        btn3.connect("toggled", self.on_selected)

        self.lbl = gtk.Label()
        vbox.add(btn1)
        vbox.add(btn2)
        vbox.add(btn3)
        vbox.add(self.lbl)
        self.add(vbox)
        self.connect("destroy", gtk.main_quit)
        self.show_all()

    def on_selected(self, widget, data=None):
        self.lbl.set_text(widget.get_label()+" is selected")

if __name__ == '__main__':
   PyApp()
   gtk.main()
```

上面的代码将生成以下输出：

![单选按钮](img/c8ca92d8c1ae9a61c0a21956434dc64d.png)