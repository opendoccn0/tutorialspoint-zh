# PyGTK - EventBox 类

PyGTK 工具包中的某些小部件没有自己的窗口。此类无窗口小部件无法接收事件信号。这样的小部件（例如`标签`）如果放入事件框内就可以接收信号。

`EventBox` 是一个不可见的容器，为无窗口小部件提供窗口。它有一个简单的构造函数，没有任何参数：

```
gtk.EventBox()
```

## 例子

在下面的示例中，`gtk.EventBox` 的两个小部件被放置在顶层窗口中。每个事件框内都会添加一个`标签`。事件框现在连接到回调函数来处理其上的 `button_press_event`。由于事件框本身是不可见的，因此事件实际上发生在嵌入的`标签`上。因此，当我们点击任何`标签`时，就会调用相应的回调函数。

观察代码：

```
import gtk

class PyApp(gtk.Window):

    def __init__(self):
        super(PyApp, self).__init__()
        self.set_title("EventBox demo")
        self.set_size_request(200,100)
        self.set_position(gtk.WIN_POS_CENTER)
        fixed = gtk.Fixed()

        event1 = gtk.EventBox()
        label1 = gtk.Label("Label 1")
        event1.add(label1)
        fixed.put(event1, 80,20)

        event1.connect("button_press_event",self.hello1)
        event2 = gtk.EventBox()
        label2 = gtk.Label("Label 2")
        event2.add(label2)
        event2.connect("button_press_event",self.hello2)
        fixed.put(event2, 80,70)

        self.add(fixed)
        self.connect("destroy", gtk.main_quit)
        self.show_all()

    def hello1(self, widget, event):
        print "clicked label 1"

    def hello2(self, widget, event):
        print "clicked label 2"

PyApp()
gtk.main()
```

上面的代码生成以下输出：

![事件框演示](img/4089f5141a30b2d9a65c14d951933051.png)

当在控制台上单击`标签 1`时，将打印消息“clicked label 1”。类似地，当单击`标签 2`时，将打印“clicked label 2”消息。