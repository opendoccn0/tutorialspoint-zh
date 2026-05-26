# MS SQL Server - 删除数据库

* * *

要从 MS SQL Server 中删除数据库，请使用 `drop database` 命令。为此可以使用以下两种方法。

## 方法 1 – 使用 T-SQL 脚本

以下是从 MS SQL Server 删除数据库的基本语法。

```
Drop database <your database name>
```

### 例子

要删除数据库名称 `Testdb`，请运行以下查询。

```
Drop database Testdb
```

## 方法 2 – 使用 MS SQL Server Management Studio

连接到 SQL Server 并右键单击要删除的数据库。单击删除命令，将出现以下屏幕。

![删除对象](img/61b2221b10704b1c8e43af8c1a618e9b.png)

单击“确定”从 MS SQL Server 中删除数据库（在本例中，名称为 `Testdb`，如上图所示）。