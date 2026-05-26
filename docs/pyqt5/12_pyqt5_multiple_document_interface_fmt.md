# PyQt5 - 多文档界面

典型的 GUI 应用程序可能有多个窗口。选项卡式和堆叠式小部件允许一次激活一个这样的窗口。然而，很多时候这种方法可能没有用，因为其他窗口的视图被隐藏了。

同时显示多个窗口的一种方法是将它们创建为独立的窗口。这称为 SDI（单文档接口）。这需要更多的内存资源，因为每个窗口可能有自己的菜单系统、工具栏等。

MDI（多文档界面）应用程序消耗更少的内存资源。子窗口相对于彼此放置在主容器内。容器小部件称为`QMdiArea`。

`QMdiArea`小部件通常占据`QMainWindow`对象的中央小部件。该区域中的子窗口是`QMdiSubWindow`类的实例。可以将任何`QWidget`设置为`subWindow`对象的内部小部件。MDI 区域中的子窗口可以按级联或平铺方式排列。

下表列出了`QMdiArea`类和`QMdiSubWindow`类的重要方法：

| 序号 | 方法与说明 |
| :--- | :--- |
| 1 | `addSubWindow()` 在 MDI 区域中添加一个小部件作为新的子窗口 |
| 2 | `removeSubWindow()` 删除属于子窗口内部小部件的小部件 |
| 3 | `setActiveSubWindow()` 激活子窗口 |
| 4 | `cascadeSubWindows()` 以级联方式排列`QMdiArea`中的子窗口 |
| 5 | `tileSubWindows()` 以平铺方式排列`QMdiArea`中的子窗口 |
| 6 | `closeActiveSubWindow()` 关闭活动子窗口 |
| 7 | `subWindowList()` 返回 MDI 区域中的子窗口列表 |
| 8 | `setWidget()` 将`QWidget`设置为`QMdiSubWindow`实例的内部小部件 |

`QMdiArea`对象发出`subWindowActivated()`信号，而`windowStateChanged()`信号由`QMdiSubWindow`对象发出。

## 例子

在下面的示例中，由`QMainWindow`组成的顶级窗口具有菜单和`MdiArea`。

```python
self.mdi = QMdiArea()
self.setCentralWidget(self.mdi)
bar = self.menuBar()
file = bar.addMenu("File")

file.addAction("New")
file.addAction("cascade")
file.addAction("Tiled")
```

菜单的`triggered()`信号连接到`windowaction()`函数。

```python
file.triggered[QAction].connect(self.windowaction)
```

菜单的新操作在 MDI 区域中添加了一个子窗口，其标题具有增量编号。

```python
MainWindow.count = MainWindow.count+1
sub = QMdiSubWindow()
sub.setWidget(QTextEdit())
sub.setWindowTitle("subwindow"+str(MainWindow.count))
self.mdi.addSubWindow(sub)
sub.show()
```

菜单的级联和平铺按钮分别以级联和平铺方式排列当前显示的子窗口。

完整代码如下：

```python
import sys
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *

class MainWindow(QMainWindow):
   count = 0

   def __init__(self, parent = None):
      super(MainWindow, self).__init__(parent)
      self.mdi = QMdiArea()
      self.setCentralWidget(self.mdi)
      bar = self.menuBar()

      file = bar.addMenu("File")
      file.addAction("New")
      file.addAction("cascade")
      file.addAction("Tiled")
      file.triggered[QAction].connect(self.windowaction)
      self.setWindowTitle("MDI demo")

   def windowaction(self, q):
      print ("triggered")

      if q.text() == "New":
         MainWindow.count = MainWindow.count+1
         sub = QMdiSubWindow()
         sub.setWidget(QTextEdit())
         sub.setWindowTitle("subwindow"+str(MainWindow.count))
         self.mdi.addSubWindow(sub)
         sub.show()

      if q.text() == "cascade":
         self.mdi.cascadeSubWindows()

      if q.text() == "Tiled":
         self.mdi.tileSubWindows()

def main():
   app = QApplication(sys.argv)
   ex = MainWindow()
   ex.show()
   sys.exit(app.exec_())

if __name__ == '__main__':
   main()
```

运行上面的代码和三个层叠和平铺的窗口：

![多文档接口输出1](img/97286342e7dd2765c5f2854c2c7a3419.png)

![多文档接口输出2](img/5ea874b58ffb05193b481a3ed82b4519.png)

![多文档接口输出3](img/1721b7fa40f0e51eaa2cafb55e2d26b6.png)