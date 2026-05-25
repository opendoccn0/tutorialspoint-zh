# SQLite - 创建数据库

* * *

在SQLite中，**sqlite3**命令用于创建新的SQLite数据库。您不需要具有任何特殊权限即可创建数据库。

### 句法

以下是 sqlite3 命令创建数据库的基本语法： -

```
$sqlite3 DatabaseName.db

```

始终，数据库名称在 RDBMS 中应该是唯一的。

### 例子

如果你想创建一个新的数据库 <testDB.db>，那么 SQLITE3 语句将如下 -

```
$sqlite3 testDB.db
SQLite version 3.7.15.2 2013-01-09 11:53:05
Enter ".help" for instructions
Enter SQL statements terminated with a ";"
sqlite>

```

上面的命令将在当前目录中创建一个文件**testDB.db 。**该文件将被 SQLite 引擎用作数据库。如果您在创建数据库时注意到，成功创建数据库文件后， sqlite3 命令将提供**sqlite>提示符。**

**创建数据库后，您可以使用以下 SQLite .databases**命令在数据库列表中验证它。

```
sqlite>.databases
seq  name             file
---  ---------------  ----------------------
0    main             /home/sqlite/testDB.db

```

您将使用 SQLite **.quit**命令退出 sqlite 提示符，如下所示 -

```
sqlite>.quit
$

```

## .dump 命令

您可以使用**.dump** dot 命令在命令提示符下使用以下 SQLite 命令将完整数据库导出到文本文件中。

```
$sqlite3 testDB.db .dump > testDB.sql

```

**上面的命令会将testDB.db**数据库的全部内容转换为 SQLite 语句，并将其转储到 ASCII 文本文件**testDB.sql**中。您可以通过简单的方式从生成的 testDB.sql 执行恢复，如下所示 -

```
$sqlite3 testDB.db < testDB.sql

```

此时您的数据库是空的，因此当数据库中的表和数据很少时，您可以尝试上述两个过程。现在，让我们继续下一章。