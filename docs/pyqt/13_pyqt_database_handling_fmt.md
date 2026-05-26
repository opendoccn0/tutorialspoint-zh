# PyQt - 数据库处理

PyQt API 包含一个精心设计的类系统，用于与许多基于 SQL 的数据库进行通信。它的 `QSqlDatabase` 通过 `Connection` 对象提供访问。以下是当前可用的 SQL 驱动程序的列表：

| 序号 | 驱动程序类型和描述 |
| :--- | :--- |
| 1 | `QDB2` IBM DB2 |
| 2 | `QIBASE` Borland InterBase 驱动程序 |
| 3 | `QMYSQL` MySQL驱动程序 |
| 4 | `QOCI` Oracle 调用接口驱动程序 |
| 5 | `QODBC` ODBC 驱动程序（包括 Microsoft SQL Server） |
| 6 | `QPSQL` PostgreSQL 驱动程序 |
| 7 | `QSQLITE` SQLite 版本 3 或更高版本 |
| 8 | `QSQLITE2` SQLite 版本 2 |

## 数据库连接示例

使用静态方法建立与 SQLite 数据库的连接：

```python
db = QtSql.QSqlDatabase.addDatabase('QSQLITE')
db.setDatabaseName('sports.db')
```

## QSqlDatabase 方法

`QSqlDatabase` 类的其他方法如下：

| 序号 | 方法与说明 |
| :--- | :--- |
| 1 | `setDatabaseName()` 设置寻求连接的数据库的名称 |
| 2 | `setHostName()` 设置安装数据库的主机的名称 |
| 3 | `setUserName()` 指定连接的用户名 |
| 4 | `setPassword()` 设置连接对象的密码（如果有） |
| 5 | `commit()` 提交交易，如果成功则返回 `true` |
| 6 | `rollback()` 回滚数据库事务 |
| 7 | `close()` 关闭连接 |

## QSqlQuery 类

`QSqlQuery` 类具有执行和操作 SQL 命令的功能。可以执行 DDL 和 DML 类型的 SQL 查询。该类中最重要的方法是 `exec_()`，它将包含要执行的 SQL 语句的字符串作为参数。

```python
query = QtSql.QSqlQuery()
query.exec_("create table sportsmen(id int primary key, "
   "firstname varchar(20), lastname varchar(20))")
```

以下脚本创建一个 SQLite 数据库 `sports.db`，其中包含一个填充有 5 条记录的运动员表。

```python
from PyQt4 import QtSql, QtGui

def createDB():
   db = QtSql.QSqlDatabase.addDatabase('QSQLITE')
   db.setDatabaseName('sports.db')

   if not db.open():
      QtGui.QMessageBox.critical(None, QtGui.qApp.tr("Cannot open database"),
         QtGui.qApp.tr("Unable to establish a database connection.\n"
            "This example needs SQLite support. Please read "
            "the Qt SQL driver documentation for information "
            "how to build it.\n\n" "Click Cancel to exit."),
         QtGui.QMessageBox.Cancel)
      return False

   query = QtSql.QSqlQuery()

   query.exec_("create table sportsmen(id int primary key, "
         "firstname varchar(20), lastname varchar(20))")

   query.exec_("insert into sportsmen values(101, 'Roger', 'Federer')")
   query.exec_("insert into sportsmen values(102, 'Christiano', 'Ronaldo')")
   query.exec_("insert into sportsmen values(103, 'Ussain', 'Bolt')")
   query.exec_("insert into sportsmen values(104, 'Sachin', 'Tendulkar')")
   query.exec_("insert into sportsmen values(105, 'Saina', 'Nehwal')")
   return True

if __name__ == '__main__':
   import sys
   app = QtGui.QApplication(sys.argv)
   createDB()
```

## QSqlTableModel 类

PyQt 中的 `QSqlTableModel` 类是一个高级接口，它提供可编辑的数据模型，用于在单个表中读取和写入记录。该模型用于填充 `QTableView` 对象。它向用户呈现一个可滚动且可编辑的视图，可以放置在任何顶级窗口上。

`QSqlTableModel` 对象按以下方式声明：

```python
model = QtSql.QSqlTableModel()
```

其编辑策略可以设置为以下任意一项：

| 策略常量 | 说明 |
| :--- | :--- |
| `QSqlTableModel.OnFieldChange` | 所有更改将立即应用 |
| `QSqlTableModel.OnRowChange` | 当用户选择不同的行时将应用更改 |
| `QSqlTableModel.OnManualSubmit` | 所有更改都将被缓存，直到调用 `submitAll()` 或 `revertAll()` |

## 完整示例

在以下示例中，使用运动员表作为模型，策略设置为：

```python
model.setTable('sportsmen')
model.setEditStrategy(QtSql.QSqlTableModel.OnFieldChange)
model.select()
```

`QTableView` 类是 PyQt 中模型/视图框架的一部分。`QTableView` 对象的创建如下：

```python
view = QtGui.QTableView()
view.setModel(model)
view.setWindowTitle(title)
return view
```

这个 `QTableView` 对象和两个 `QPushButton` 小部件被添加到顶级 `QDialog` 窗口中。添加按钮的 `clicked()` 信号连接到 `addrow()`，后者在模型表上执行 `insertRow()`。

```python
button.clicked.connect(addrow)
def addrow():
   print model.rowCount()
   ret = model.insertRows(model.rowCount(), 1)
   print ret
```

与删除按钮关联的槽执行 `lambda` 函数，删除用户选择的行。

```python
btn1.clicked.connect(lambda: model.removeRow(view1.currentIndex().row()))
```

完整代码如下：

```python
import sys
from PyQt4 import QtCore, QtGui, QtSql
import sportsconnection

def initializeModel(model):
   model.setTable('sportsmen')
   model.setEditStrategy(QtSql.QSqlTableModel.OnFieldChange)
   model.select()
   model.setHeaderData(0, QtCore.Qt.Horizontal, "ID")
   model.setHeaderData(1, QtCore.Qt.Horizontal, "First name")
   model.setHeaderData(2, QtCore.Qt.Horizontal, "Last name")

def createView(title, model):
   view = QtGui.QTableView()
   view.setModel(model)
   view.setWindowTitle(title)
   return view

def addrow():
   print model.rowCount()
   ret = model.insertRows(model.rowCount(), 1)
   print ret

def findrow(i):
   delrow = i.row()

if __name__ == '__main__':
   app = QtGui.QApplication(sys.argv)
   db = QtSql.QSqlDatabase.addDatabase('QSQLITE')
   db.setDatabaseName('sports.db')
   model = QtSql.QSqlTableModel()
   delrow = -1
   initializeModel(model)

   view1 = createView("Table Model (View 1)", model)
   view1.clicked.connect(findrow)

   dlg = QtGui.QDialog()
   layout = QtGui.QVBoxLayout()
   layout.addWidget(view1)

   button = QtGui.QPushButton("Add a row")
   button.clicked.connect(addrow)
   layout.addWidget(button)

   btn1 = QtGui.QPushButton("del a row")
   btn1.clicked.connect(lambda: model.removeRow(view1.currentIndex().row()))
   layout.addWidget(btn1)

   dlg.setLayout(layout)
   dlg.setWindowTitle("Database Demo")
   dlg.show()
   sys.exit(app.exec_())
```

上面的代码产生以下输出：

![数据库处理输出](img/e2dcb8fb4b706ba865a3026c13e70f18.png)