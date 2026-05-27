# SQLite - 删除表

* * *

SQLite `DROP TABLE` 语句用于删除表定义以及该表的所有关联数据、索引、触发器、约束和权限规范。

使用此命令时必须小心，因为一旦删除表，表中的所有可用信息也将永远丢失。

## 句法

以下是 `DROP TABLE` 语句的基本语法。您可以选择指定数据库名称和表名称，如下所示 -

```sql
DROP TABLE database_name.table_name;
```

## 例子

让我们首先验证 `COMPANY` 表，然后将其从数据库中删除。

```sql
sqlite>.tables
COMPANY       test.COMPANY
```

这意味着 `COMPANY` 表在数据库中可用，所以让我们按如下方式删除它 -

```sql
sqlite>DROP TABLE COMPANY;
sqlite>
```

现在，如果您尝试 `.tables` 命令，那么您将不再找到 `COMPANY` 表。

```sql
sqlite>.tables
sqlite>
```

它没有显示任何内容，这意味着数据库中的表已成功删除。