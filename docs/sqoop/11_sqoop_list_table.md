# Sqoop - 列表表

* * *

本章介绍如何使用Sqoop列出MySQL数据库服务器中特定数据库的表。Sqoop list-tables 工具针对特定数据库解析并执行“S​​HOW TABLES”查询。此后，它列出数据库中现有的表。

## 句法

以下语法用于 Sqoop list-tables 命令。

```
$ sqoop list-tables (generic-args) (list-tables-args) 
$ sqoop-list-tables (generic-args) (list-tables-args)

```

## 示例查询

以下命令用于列出MySQL数据库服务器的**userdb**数据库中的所有表。

```
$ sqoop list-tables \
--connect jdbc:mysql://localhost/userdb \
--username root

```

**如果命令执行成功，则会显示userdb**数据库中的表列表，如下所示。

```
...
13/05/31 16:45:58 INFO manager.MySQLManager: Preparing to use a MySQL streaming resultset.

emp
emp_add
emp_contact

```