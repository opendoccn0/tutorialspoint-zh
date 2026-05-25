# OrientDB - 断开数据库连接

* * *

本章介绍如何从 OrientDB 命令行断开与特定数据库的连接。它关闭当前打开的数据库。

以下语句是 Disconnect 命令的基本语法。

```
DISCONNECT

```

**注意**- 您只能在连接到特定数据库后才能使用此命令，并且它只会关闭当前正在运行的数据库。

## 例子

在此示例中，我们将使用我们在上一章中创建的名为“demo”的相同数据库。我们将断开与演示数据库的连接。

您可以使用以下命令来断开数据库连接。

```
orientdb {db = demo}> DISCONNECT

```

如果成功断开连接，您将得到以下输出 -

```
Disconnecting to database [plocal:/opt/orientdb/databases/demo] with user 'admin'…OK 
orientdb>

```