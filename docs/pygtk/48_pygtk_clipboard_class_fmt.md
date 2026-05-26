# PyGTK - 剪贴板类

## Clipboard 对象

`Clipboard` 对象保存同一应用程序的两个进程或两个小部件之间的共享数据。`gtk.Clipboard` 是 `gtk.SelectionData` 类的高级接口。

### 构造函数

以下是 `gtk.Clipboard` 构造函数的原型：

```python
gtk.Clipboard(display, selction)
```

这里，`display` 参数对应于要为其创建或检索剪贴板的 `gtk.gdk.Display` 对象。默认情况下，它是标准输出设备。`selction` 参数默认为 `CLIPBOARD`，一个表示内部字符串的对象。

PyGTK 提供了一个方便的函数来创建具有默认值的剪贴板对象：

```python
gtk.clipboard.get()
```

### 方法

`gtk.Clipboard` 类具有以下方法：

*   `Clipboard.store()` - 这会将当前剪贴板数据存储在某处，以便即使在应用程序退出后它也会保留下来。
*   `Clipboard.clear()` - 这将删除剪贴板的内容。
*   `Clipboard.set_text(text)` - 这将剪贴板的内容设置为字符串。
*   `Clipboard.request_text()` - 这请求剪贴板的内容作为文本。当稍后收到文本时，将使用 `user_data` 指定的数据调用回调。回调的签名是：
    *   `def callback(clipboard, text, data)` - `text` 将包含从剪贴板检索的文本。

### 使用示例

作为剪贴板的演示，以下代码在顶层 `gtk.Window` 上使用两个 `TextView` 和两个按钮。“Set”按钮调用 `on_set()` 函数，该函数将第一个 `textView` 中的文本放入剪贴板。

```python
buf = self.tv1.get_buffer()
text = buf.get_text(buf.get_start_iter(), buf.get_end_iter())
self.clipboard = gtk.clipboard_get()
self.clipboard.set_text(text)
self.clipboard.store()
```

当按下第二个按钮（“检索”）时，通过 `request_text()` 方法从剪贴板获取数据：

```python
self.clipboard.request_text(self.readclipboard, user_data = None)
```

`user_data` 的内容进入回调方法 `readclipboard()`，该方法将其显示在第二个文本视图上。

```python
def readclipboard(self, clipboard, text, data):
   buffer = gtk.TextBuffer()
   buffer.set_text(text)
   self.tv2.set_buffer(buffer)
```

## 例子

以下是剪贴板操作的完整代码：

```python
import gtk

class PyApp(gtk.Window):

    def __init__(self):
        super(PyApp, self).__init__()

        self.set_title("Clipboard demo")
        self.set_size_request(300,200)
        self.set_position(gtk.WIN_POS_CENTER)

        vbox = gtk.VBox(False, 5)
        self.tv1 = gtk.TextView()
        vbox.add(self.tv1)
        self.tv2 = gtk.TextView()
        vbox.add(self.tv2)

        hbox = gtk.HBox(True, 3)
        Set = gtk.Button("set")
        Set.set_size_request(70, 30)
        retrieve = gtk.Button("retrieve")
        hbox.add(Set)
        hbox.add(retrieve)

        halign = gtk.Alignment(1, 0, 0, 0)
        halign.add(hbox)
        vbox.pack_start(halign, False, False, 3)

        self.add(vbox)

        Set.connect("clicked", self.on_set)
        retrieve.connect("clicked", self.on_retrieve)
        self.connect("destroy", gtk.main_quit)

        self.show_all()

    def on_set(self, widget):
        buf = self.tv1.get_buffer()
        text = buf.get_text(buf.get_start_iter(), buf.get_end_iter())
        self.clipboard = gtk.clipboard_get()
        self.clipboard.set_text(text)
        self.clipboard.store()

    def on_retrieve(self, widget):
        self.clipboard.request_text(self.readclipboard, user_data=None)

    def readclipboard(self, clipboard, text, data):
        buffer = gtk.TextBuffer()
        buffer.set_text(text)
        self.tv2.set_buffer(buffer)

PyApp()
gtk.main()
```

上面的代码将生成以下输出：

![剪贴板演示](img/898cc85dd89ed0d8f69a8076ff867892.png)