# PyQt - QDialog 类

***

`QDialog`小部件提供了一个顶级窗口，主要用于收集用户的响应。它可以配置为`模态`（阻止其父窗口）或`无模式`（可以绕过对话框窗口）。

PyQt API 有许多预配置的对话框小部件，例如 `InputDialog`、`FileDialog`、`FontDialog` 等。

## 例子

在下面的示例中，`Dialog` 窗口的 `WindowModality` 属性决定它是模态还是非模态。对话框上的任何一个按钮都可以设置为默认按钮。当用户按下 `Escape` 键时，`QDialog.reject()` 方法将丢弃该对话框。

单击顶级 `QWidget` 窗口上的按钮时，会生成一个对话框窗口。对话框的标题栏上没有最小化和最大化控件。

用户无法将此对话框降级到后台，因为其 `WindowModality` 设置为 `ApplicationModal`。

```python
import sys
from PyQt4.QtGui import *
from PyQt4.QtCore import *

def window():
   app = QApplication(sys.argv)
   w = QWidget()
   b = QPushButton(w)
   b.setText("Hello World!")
   b.move(50,50)
   b.clicked.connect(showdialog)
   w.setWindowTitle("PyQt Dialog demo")
   w.show()
   sys.exit(app.exec_())

def showdialog():
   d = QDialog()
   b1 = QPushButton("ok",d)
   b1.move(50,50)
   d.setWindowTitle("Dialog")
   d.setWindowModality(Qt.ApplicationModal)
   d.exec_()

if __name__ == '__main__':
   window()
```

上面的代码产生以下输出 -

![QDialog 类输出](img/f0d8b0e0877098ce191c38725c1a39e6.png)