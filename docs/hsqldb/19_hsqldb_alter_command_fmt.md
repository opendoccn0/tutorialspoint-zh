# HSQLDB - 更改命令

每当需要更改表或字段的名称、更改字段的顺序、更改字段的数据类型或任何表结构时，都可以使用 `ALTER` 命令实现相同的目的。

## 例子

让我们考虑一个使用不同场景解释 `ALTER` 命令的示例。

使用以下查询创建一个名为 `testalter_tbl` 的表，其中包含字段 `id` 和 `name`。

```
//below given query is to create a table testalter_tbl table.
create table testalter_tbl(id INT, name VARCHAR(10));

//below given query is to verify the table structure testalter_tbl.
Select * From INFORMATION_SCHEMA.SYSTEM_COLUMNS as C Where C.TABLE_SCHEM =
   'PUBLIC' AND C.TABLE_NAME = 'TESTALTER_TBL';
```

执行上述查询后，您将收到以下输出。

```
+------------+-------------+------------+-----------+-----------+------------+
|TABLE_SCHEM |  TABLE_NAME | COLUMN_NAME| DATA_TYPE | TYPE_NAME | COLUMN_SIZE|
+------------+-------------+------------+-----------+-----------+------------+
|   PUBLIC   |TESTALTER_TBL|     ID     |     4     |   INTEGER |     4      |
|   PUBLIC   |TESTALTER_TBL|    NAME    |     12    |   VARCHAR |     10     |
+------------+-------------+------------+-----------+-----------+------------+
```

## 删除或添加列

每当您想要从 HSQLDB 表中 `DROP` 现有列时，您可以将 `DROP` 子句与 `ALTER` 命令一起使用。

使用以下查询从表 `testalter_tbl` 中删除列 `name`。

```
ALTER TABLE testalter_tbl DROP name;
```

成功执行上述查询后，您可以使用以下命令了解 `name` 字段是否从表 `testalter_tbl` 中删除。

```
Select * From INFORMATION_SCHEMA.SYSTEM_COLUMNS as C Where C.TABLE_SCHEM =
   'PUBLIC' AND C.TABLE_NAME = 'TESTALTER_TBL';
```

执行上述命令后，您将收到以下输出。

```
+------------+-------------+------------+-----------+-----------+------------+
|TABLE_SCHEM |  TABLE_NAME | COLUMN_NAME| DATA_TYPE | TYPE_NAME | COLUMN_SIZE|
+------------+-------------+------------+-----------+-----------+------------+
|  PUBLIC    |TESTALTER_TBL|      ID    |      4    |   INTEGER |     4      |
+------------+-------------+------------+-----------+-----------+------------+
```

每当您想要将任何列添加到 HSQLDB 表中时，都可以将 `ADD` 子句与 `ALTER` 命令一起使用。

使用以下查询将名为 `NAME` 的列添加到表 `testalter_tbl` 中。

```
ALTER TABLE testalter_tbl ADD name VARCHAR(10);
```

成功执行上述查询后，您可以使用以下命令了解 `name` 字段是否已添加到表 `testalter_tbl` 中。

```
Select * From INFORMATION_SCHEMA.SYSTEM_COLUMNS as C Where C.TABLE_SCHEM =
   'PUBLIC' AND C.TABLE_NAME = 'TESTALTER_TBL';
```

执行上述查询后，您将收到以下输出。

```
+------------+-------------+------------+-----------+-----------+------------+
|TABLE_SCHEM |  TABLE_NAME | COLUMN_NAME| DATA_TYPE | TYPE_NAME | COLUMN_SIZE|
+------------+-------------+------------+-----------+-----------+------------+
|  PUBLIC    |TESTALTER_TBL|      ID    |     4     |   INTEGER |     4      |
|  PUBLIC    |TESTALTER_TBL|     NAME   |     12    |   VARCHAR |     10     |
+------------+-------------+------------+-----------+-----------+------------+
```

## 更改列定义或名称

每当需要更改列定义时，请将 `MODIFY` 或 `CHANGE` 子句与 `ALTER` 命令一起使用。

让我们考虑一个解释如何使用 `CHANGE` 子句的示例。表 `testalter_tbl` 包含两个字段 - `id` 和 `name` - 分别具有数据类型 `int` 和 `varchar`。现在让我们尝试将 `id` 的数据类型从 `INT` 更改为 `BIGINT`。以下是进行更改的查询。

```
ALTER TABLE testalter_tbl CHANGE id id BIGINT;
```

成功执行上述查询后，可以使用以下命令验证表结构。

```
Select * From INFORMATION_SCHEMA.SYSTEM_COLUMNS as C Where C.TABLE_SCHEM =
   'PUBLIC' AND C.TABLE_NAME = 'TESTALTER_TBL';
```

执行上述命令后，您将收到以下输出。

```
+------------+-------------+------------+-----------+-----------+------------+
|TABLE_SCHEM |  TABLE_NAME | COLUMN_NAME| DATA_TYPE | TYPE_NAME | COLUMN_SIZE|
+------------+-------------+------------+-----------+-----------+------------+
|  PUBLIC    |TESTALTER_TBL|      ID    |     4     |   BIGINT  |     4      |
|  PUBLIC    |TESTALTER_TBL|     NAME   |     12    |   VARCHAR |     10     |
+------------+-------------+------------+-----------+-----------+------------+
```

现在让我们尝试将 `testalter_tbl` 表中 `NAME` 列的大小从 10 增加到 20。以下是使用 `MODIFY` 子句和 `ALTER` 命令来实现此目的的查询。

```
ALTER TABLE testalter_tbl MODIFY name VARCHAR(20);
```

成功执行上述查询后，可以使用以下命令验证表结构。

```
Select * From INFORMATION_SCHEMA.SYSTEM_COLUMNS as C Where C.TABLE_SCHEM =
   'PUBLIC' AND C.TABLE_NAME = 'TESTALTER_TBL';
```

执行上述命令后，您将收到以下输出。

```
+------------+-------------+------------+-----------+-----------+------------+
|TABLE_SCHEM |  TABLE_NAME | COLUMN_NAME| DATA_TYPE | TYPE_NAME | COLUMN_SIZE|
+------------+-------------+------------+-----------+-----------+------------+
|  PUBLIC    |TESTALTER_TBL|    ID      |      4    |    BIGINT |     4      |
|  PUBLIC    |TESTALTER_TBL|    NAME    |     12    |   VARCHAR |    20      |
+------------+-------------+------------+-----------+-----------+------------+
```