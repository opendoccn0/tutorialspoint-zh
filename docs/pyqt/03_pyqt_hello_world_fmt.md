# PyQt - 你好世界

使用 PyQt 创建一个简单的 GUI 应用程序涉及以下步骤 -

*   导入 `QtGui` 模块。
*   创建一个应用程序对象。
*   `QWidget` 对象创建顶级窗口。在其中添加 `QLabel` 对象。
*   将标签的标题设置为“hello world”。
*   通过 `setGeometry()` 方法定义窗口的大小和位置。
*   通过 `app.exec_()` 方法进入应用程序的主循环。

```python
import sys
from PyQt4 import QtGui

def window():
   app = QtGui.QApplication(sys.argv)
   w = QtGui.QWidget()
   b = QtGui.QLabel(w)
   b.setText("Hello World!")
   w.setGeometry(100,100,200,50)
   b.move(50,20)
   w.setWindowTitle(“PyQt”)
   w.show()
   sys.exit(app.exec_())

if __name__ == '__main__':
   window()
```

上面的代码产生以下输出 -

![你好世界](img/f791d0fe5b93435cc88179e4a34017a1.png)