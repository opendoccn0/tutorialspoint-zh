# Sqoop - 列出数据库

* * *

本章介绍如何使用 Sqoop 列出数据库。Sqoop list-databases 工具解析并针对数据库服务器执行“SHOW DATABASES”查询。此后，它列出服务器上现有的数据库。

## 句法

以下语法用于 Sqoop list-databases 命令。

```
$ sqoop list-databases (generic-args) (list-databases-args) 
$ sqoop-list-databases (generic-args) (list-databases-args)

```

## 示例查询

以下命令用于列出MySQL数据库服务器中的所有数据库。

```
$ sqoop list-databases \
--connect jdbc:mysql://localhost/ \
--username root

```

如果命令执行成功，则会显示 MySQL 数据库服务器中的数据库列表，如下所示。

```
...
13/05/31 16:45:58 INFO manager.MySQLManager: Preparing to use a MySQL streaming resultset.

mysql
test
userdb
db

```