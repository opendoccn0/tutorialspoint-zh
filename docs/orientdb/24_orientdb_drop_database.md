# OrientDB - 删除数据库

* * *

与RDBMS类似，OrientDB提供删除数据库的功能。**删除数据库**是指完全删除数据库。

以下语句是 Drop database 命令的基本语法。

```
DROP DATABASE [<database-name> <server-username> <server-user-password>]

```

以下是有关上述语法中的选项的详细信息。

**<database-name>** - 要删除的数据库名称。

**<server-username>** - 有权删除数据库的数据库的用户名。

**<server-user-password>** - 特定用户的密码。

## 例子

删除数据库有两种方法，一种是删除当前打开的数据库，第二种是通过提供特定名称来删除特定数据库。

在此示例中，我们将使用我们在前面的章节中创建的名为“demo”的相同数据库。您可以使用以下命令删除数据库**演示**。

```
orientdb {db = demo}> DROP DATABASE

```

如果该命令成功执行，您将得到以下输出。

```
Database 'demo' deleted successfully

```

**或者**

您可以使用另一个命令来删除数据库，如下所示。

```
orientdb> DROP DATABASE PLOCAL:/opt/orientdb/databases/demo admin admin 

```

如果该命令成功执行，您将得到以下输出。

```
Database 'demo' deleted successfully 

```