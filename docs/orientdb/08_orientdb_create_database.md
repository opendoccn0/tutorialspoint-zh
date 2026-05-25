# OrientDB - 创建数据库

* * *

OrientDB 数据库的 SQL 参考提供了多个用于创建、更改和删除数据库的命令。

以下语句是创建数据库命令的基本语法。

```
CREATE DATABASE <database-url> [<user> <password> <storage-type> [<db-type>]]

```

以下是有关上述语法中的选项的详细信息。

**<database-url>** - 定义数据库的 URL。URL 包含两部分，一是<mode>，二是<path>。

**<mode>** - 定义模式，即本地模式或远程模式。

**<path>** - 定义数据库的路径。

**<user>** - 定义要连接到数据库的用户。

**<password>** - 定义连接数据库的密码。

**<storage-type>** - 定义存储类型。您可以在 PLOCAL 和 MEMORY 之间进行选择。

## 例子

您可以使用以下命令创建名为 demo 的本地数据库。

```
Orientdb> CREATE DATABASE PLOCAL:/opt/orientdb/databses/demo

```

如果数据库创建成功，您将得到以下输出。

```
Database created successfully. 
Current database is: plocal: /opt/orientdb/databases/demo

orientdb {db = demo}>

```