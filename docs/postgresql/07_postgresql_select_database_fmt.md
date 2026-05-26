# PostgreSQL - 选择数据库

本章介绍访问数据库的各种方法。假设我们已经在上一章中创建了一个数据库。您可以使用以下方法之一选择数据库：

*   数据库SQL提示
*   操作系统命令提示符

## 数据库SQL提示

假设您已经启动了 PostgreSQL 客户端并且出现了以下 SQL 提示符：

```postgresql
postgres=#
```

您可以使用`\l`（即反斜杠 el 命令）检查可用数据库列表，如下所示：

```postgresql
postgres-# \l
                             List of databases
   Name    |  Owner   | Encoding | Collate | Ctype |   Access privileges   
-----------+----------+----------+---------+-------+-----------------------
 postgres  | postgres | UTF8     | C       | C     | 
 template0 | postgres | UTF8     | C       | C     | =c/postgres          +
           |          |          |         |       | postgres=CTc/postgres
 template1 | postgres | UTF8     | C       | C     | =c/postgres          +
           |          |          |         |       | postgres=CTc/postgres
 testdb    | postgres | UTF8     | C       | C     | 
(4 rows)

postgres-#
```

现在，键入以下命令来连接/选择所需的数据库；在这里，我们将连接到`testdb`数据库。

```postgresql
postgres=# \c testdb;
psql (9.2.4)
Type "help" for help.
You are now connected to database "testdb" as user "postgres".
testdb=#
```

## 操作系统命令提示符

您可以在登录数据库时从命令提示符本身选择数据库。以下是一个简单的例子：

```bash
psql -h localhost -p 5432 -U postgress testdb
Password for user postgress: ****
psql (9.2.4)
Type "help" for help.
You are now connected to database "testdb" as user "postgres".
testdb=#
```

您现在已登录到 PostgreSQL `testdb` 并准备好在 `testdb` 中执行命令。要退出数据库，可以使用命令`\q`。