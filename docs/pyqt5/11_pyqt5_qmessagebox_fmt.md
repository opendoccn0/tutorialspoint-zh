# PyQt5 - QMessageBox

---

**QMessageBox**是一种常用的模式对话框，用于显示一些信息性消息，并可选择要求用户通过单击其上的任何一个标准按钮进行响应。每个标准按钮都有一个预定义的标题、一个角色并返回一个预定义的十六进制数字。

下表给出了与 `QMessageBox` 类相关的重要方法和枚举 -

| 序号 | 方法与说明 |
| :--- | :--- |
| 1 | `setIcon()` 显示与消息严重性相对应的预定义图标 <br> - `QMessageBox.Question` <br> - `QMessageBox.Information` <br> - `QMessageBox.Warning` <br> - `QMessageBox.Critical` |
| 2 | `setText()` 设置要显示的主要消息的文本 |
| 3 | `setInformativeText()` 显示附加信息 |
| 4 | `setDetailedText()` 对话框显示“详细信息”按钮。单击该文本后会出现该文本 |
| 5 | `setWindowTitle()` 显示对话框的自定义标题 |
| 6 | `setStandardButtons()` 要显示的标准按钮列表。每个按钮都与一个预定义的十六进制数字关联：<br> - `QMessageBox.Ok` 0x00000400 <br> - `QMessageBox.Open` 0x00002000 <br> - `QMessageBox.Save` 0x00000800 <br> - `QMessageBox.Cancel` 0x00400000 <br> - `QMessageBox.Close` 0x00200000 <br> - `QMessageBox.Yes` 0x00004000 <br> - `QMessageBox.No` 0x00010000 <br> - `QMessageBox.Abort` 0x00040000 <br> - `QMessageBox.Retry` 0x00080000 <br> - `QMessageBox.Ignore` 0x00100000 |
| 7 | `setDefaultButton()` 将按钮设置为默认值。如果按下 Enter 键，它会发出单击信号 |
| 8 | `setEscapeButton()` 如果按下 Escape 键，则将按钮设置为单击 |

## 例子

在下面的示例中，单击顶层窗口上的按钮信号，连接的函数将显示消息框对话框。

```python
msg = QMessageBox()
msg.setIcon(QMessageBox.Information)
msg.setText("This is a message box")
msg.setInformativeText("This is additional information")
msg.setWindowTitle("MessageBox demo")
msg.setDetailedText("The details are as follows:")
```

`setStandardButtons()` 函数显示所需的按钮。

```python
msg.setStandardButtons(QMessageBox.Ok | QMessageBox.Cancel)
```

`buttonClicked()` 信号连接到一个槽函数，该函数标识信号源的标题。

```python
msg.buttonClicked.connect(msgbtn)
```

该示例的完整代码如下 -

```python
import sys
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *

def window():
   app = QApplication(sys.argv)
   w = QWidget()
   b = QPushButton(w)
   b.setText("Show message!")

   b.move(100,50)
   b.clicked.connect(showdialog)
   w.setWindowTitle("PyQt MessageBox demo")
   w.show()
   sys.exit(app.exec_())

def showdialog():
   msg = QMessageBox()
   msg.setIcon(QMessageBox.Information)
   msg.setText("This is a message box")
   msg.setInformativeText("This is additional information")
   msg.setWindowTitle("MessageBox demo")
   msg.setDetailedText("The details are as follows:")
   msg.setStandardButtons(QMessageBox.Ok | QMessageBox.Cancel)
   msg.buttonClicked.connect(msgbtn)
   retval = msg.exec_()

def msgbtn(i):
   print ("Button pressed is:",i.text())

if __name__ == '__main__':
   window()
```

上面的代码产生以下输出。单击主窗口按钮时会弹出消息框 -

![QMessageBox输出](img/a99d196ab1ba660373ae13ecaeced4c4.png)

如果单击 MessageBox 上的“确定”或“取消”按钮，控制台上会生成以下输出 -

```
Button pressed is: OK
Button pressed is: Cancel
```