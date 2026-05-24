# HCatalog - 显示表格

* * *

您经常想要列出数据库中的所有表或列出表中的所有列。显然，每个数据库都有自己的语法来列出表和列。

**Show Tables**语句显示所有表的名称。默认情况下，它列出当前数据库中的表，或使用**IN**子句列出指定数据库中的表。

本章介绍如何在 HCatalog 中列出当前数据库中的所有表。

## 显示表格声明

SHOW TABLES 的语法如下 -

```
SHOW TABLES [IN database_name] ['identifier_with_wildcards'];

```

以下查询显示表列表 -

```
./hcat –e "Show tables;"

```

成功执行查询后，您将看到以下响应 -

```
OK
emp
employee
Time taken: 5.3 seconds

```