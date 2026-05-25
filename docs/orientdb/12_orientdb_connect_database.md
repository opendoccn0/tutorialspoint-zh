# OrientDB - 连接数据库

* * *

本章介绍如何从 OrientDB 命令行连接到特定数据库。它打开一个数据库。

以下语句是 Connect 命令的基本语法。

```
CONNECT <database-url> <user> <password>

```

以下是有关上述语法中的选项的详细信息。

**<database-url>** - 定义数据库的 URL。URL 包含两部分，第一部分是<mode>，第二部分是<path>。

**<mode>** - 定义模式，即本地模式或远程模式。

**<path>** - 定义数据库的路径。

**<user>** - 定义要连接到数据库的用户。

**<password>** - 定义连接数据库的密码。

## 例子

我们已经在前面的章节中创建了一个名为“demo”的数据库。在此示例中，我们将使用用户 admin 进行连接。

您可以使用以下命令连接到演示数据库。

```
orientdb> CONNECT PLOCAL:/opt/orientdb/databases/demo admin admin

```

如果连接成功，您将得到以下输出 -

```
Connecting to database [plocal:/opt/orientdb/databases/demo] with user 'admin'…OK 
Orientdb {db = demo}>

```