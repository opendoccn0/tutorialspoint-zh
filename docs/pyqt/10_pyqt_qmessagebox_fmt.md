# PyQt-QMessageBox

**QMessageBox**是一种常用的模式对话框，用于显示一些信息性消息，并可选择要求用户通过单击其上的任何一个标准按钮进行响应。每个标准按钮都有一个预定义的标题、一个角色并返回一个预定义的十六进制数字。

下表给出了与 `QMessageBox` 类相关的重要方法和枚举 -

| 序号 | 方法与说明 |
| :--- | :--- |
| 1 | `setIcon()` 显示与消息严重性相对应的预定义图标 ![问题](img/92a28aa6dc3c2c6f0a60d9a6c538051c.png)问题 ![信息](img/80175a8351cd25d0958087d2697e08c1.png)信息 ![警告](img/740e9c3fdb2bc376eba399bdd0a742ec.png)警告 ![批判的](img/4f3a1b29e9703cd68af78c759f6cf22f.png)批判的 |
| 2 | `setText()` 设置要显示的主要消息的文本 |
| 3 | `setInformativeText()` 显示附加信息 |
| 4 | `setDetailedText()` 对话框显示“详细信息”按钮。单击该文本后会出现该文本 |
| 5 | `setWindowTitle()` 显示对话框的自定义标题 |
| 6 | `setStandardButtons()` 要显示的标准按钮列表。每个按钮都与 `QMessageBox.Ok` 0x00000400 `QMessageBox.Open` 0x00002000 `QMessageBox.Save` 0x00000800 `QMessageBox.Cancel` 0x00400000 `QMessageBox.Close` 0x00200000 `QMessageBox.Yes` 0x00004000 `QMessageBox.No` 0x00010000 `QMessageBox.Abort` 0x00040000 `QMessageBox.Retry` 0x00080000 `QMessageBox.Ignore` 0x00100000 |
| 7 | `setDefaultButton()` 将按钮设置为默认值。如果按下 Enter 键，它会发出单击信号 |
| 8 | `setEscapeButton()` 如果按下退出键，则将按钮设置为单击 |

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
from PyQt4.QtGui import *
from PyQt4.QtCore import *

def window():
   app = QApplication(sys.argv)
   w = QWidget()
   b = QPushButton(w)
   b.setText("Show message!")
   b.move(50,50)
   b.clicked.connect(showdialog)
   w.setWindowTitle("PyQt Dialog demo")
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
   print "value of pressed message box button:", retval

def msgbtn(i):
   print "Button pressed is:",i.text()

if __name__ == '__main__': 
   window()
```

上面的代码产生以下输出 -

![QMessageBox输出1](img/1efa392616e494b3684617088d7d4d79.png) ![QMessageBox输出2](img/ab4bc7c79c9506c50fa6782dd394d74d.png)