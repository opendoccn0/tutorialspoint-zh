# PyQt5 - 布局管理

通过指定以像素为单位的绝对坐标，可以将 GUI 小部件放置在容器窗口内。坐标与 `setGeometry()` 方法定义的窗口尺寸相关。

## setGeometry() 语法

```
QWidget.setGeometry(xpos, ypos, width, height)
```

在以下代码片段中，尺寸为 300 x 200 像素的顶级窗口显示在监视器上的位置 (10, 10)。

```
import sys
from PyQt4 import QtGui

def window():
   app = QtGui.QApplication(sys.argv)
   w = QtGui.QWidget()

   b = QtGui.QPushButton(w)
   b.setText("Hello World!")
   b.move(50,20)

   w.setGeometry(10,10,300,200)
   w.setWindowTitle("PyQt")
   w.show()
   sys.exit(app.exec_())

if __name__ == '__main__':
   window()
```

`QPushButton`小部件将添加到窗口中，并放置在窗口右侧 50 像素、左上方下方 20 像素的位置。

然而，由于以下原因，这种绝对定位并不合适 -

*   即使调整窗口大小，小部件的位置也不会改变。
*   在具有不同分辨率的不同显示设备上，外观可能不统一。
*   布局的修改很困难，因为可能需要重新设计整个表单。

![原始窗口和调整大小的窗口](img/af1fe64036cf67af52f3027111636b23.png)

PyQt API 提供布局类，以便更优雅地管理容器内小部件的定位。布局管理器相对于绝对定位的优点是 -

*   窗口内的小部件会自动调整大小。
*   确保不同分辨率的显示设备上的外观一致。
*   无需重新设计即可动态添加或删除小部件。

Qt 工具包定义了可与 Qt Designer 实用程序一起使用的各种布局。

![显示类](img/9da1727e49469cd39eaa6e6836efbae5.png)

这是我们将在本章中一一讨论的类列表。

| 先生。 | 类别和描述 |
| --- | --- |
| 1 | [`QBox布局`](/pyqt5/pyqt5_qboxlayout_class.htm) `QBoxLayout` 类垂直或水平排列小部件。它的派生类是`QVBoxLayout`（用于垂直排列小部件）和`QHBoxLayout`（用于水平排列小部件）。 |
| 2 | [`QGrid布局`](/pyqt5/pyqt5_qgridlayout_class.htm) `GridLayout` 类对象呈现按行和列排列的单元格网格。该类包含 `addWidget()` 方法。可以通过指定单元格的行数和列数来添加任何小部件。 |
| 3 | [`QForm布局`](/pyqt5/pyqt5_qformlayout_class.htm) `QFormLayout` 是创建两列表单的便捷方法，其中每行包含一个与标签关联的输入字段。按照惯例，左列包含标签，右列包含输入字段。 |