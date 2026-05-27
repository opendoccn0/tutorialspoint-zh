# SQL唯一索引

## 概述

SQL `唯一索引` 确保表的索引列中没有两行具有相同的值（不允许重复值）。

可以使用 SQL 中的 `CREATE UNIQUE INDEX` 语句在表的一列或多列上创建唯一索引。

以下是在表上创建唯一索引之前需要注意的要点 -
*   如果仅在单个列上创建唯一索引，则该列中的行将是唯一的。
*   如果单个列的多行中包含 `NULL`，我们无法在该列上创建唯一索引。
*   如果在多个列上创建唯一索引，则这些列中的行组合将是唯一的。
*   如果列的组合在多行中包含 `NULL` ，我们就无法在多列上创建唯一索引。

### 语法

以下是在 SQL 中创建唯一索引的语法 -

```sql
CREATE UNIQUE INDEX index_name
ON table_name (column1, column2, ..., columnN);
```

这里，
*   `index_name` 是您要创建的索引的名称。
*   `table_name` 是要在其上创建索引的表的名称。
*   `(column1, column2, ..., columnN)` 是在其上创建唯一索引的一个或多个列的名称。

### 示例

首先，让我们使用以下查询创建一个名为 `CUSTOMERS` 的表 -

```sql
CREATE TABLE CUSTOMERS (
   ID INT NOT NULL,
   NAME VARCHAR(15) NOT NULL,
   AGE INT NOT NULL,
   ADDRESS VARCHAR(25),
   SALARY DECIMAL(10, 4),
   PRIMARY KEY(ID)
);
```

使用以下查询将一些值插入到上面创建的表中 -

```sql
INSERT INTO CUSTOMERS VALUES 
(1, 'Ramesh', '32', 'Ahmedabad', 2000),
(2, 'Khilan', '25', 'Delhi', 1500),
(3, 'kaushik', '23', 'Kota', 2000),
(4, 'Chaitali', '26', 'Mumbai', 6500),
(5, 'Hardik','27', 'Bhopal', 8500),
(6, 'Komal', '22', 'Hyderabad', 9000),
(7, 'Muffy', '24', 'Indore', 5500);
```

创建表后，让我们使用以下查询为 `CUSTOMERS` 表中名为 `SALARY` 的列创建唯一索引 -

```sql
CREATE UNIQUE INDEX UNIQUE_ID ON CUSTOMERS (SALARY);
```

但是，当我们执行上述查询时，获得的输出如下 -

```
ERROR 1062 (23000): Duplicate entry '2000.00' for key 'customers.UNIQUE_ID'
```

由于无法在 `SALARY` 列上创建唯一索引（由于重复值），让我们使用以下查询在同一表的 `NAME` 列上创建唯一索引 -

```sql
CREATE UNIQUE INDEX UNIQUE_ID ON CUSTOMERS (NAME);
```

### 输出

当我们执行上述查询时，获得的输出如下 -

```
Query OK, 0 rows affected (0.03 sec)
Records: 0  Duplicates: 0  Warnings: 0
```

### 确认

让我们使用以下查询验证是否已创建列 `NAME` 的唯一索引 -

```sql
SHOW INDEX FROM CUSTOMERS;
```

当您观察下面的输出时，您可以在索引列表中找到列 `NAME` 以及 `ID`（主键）。

| 桌子 | 非唯一 | 键名 | 索引中的序列 | 列名 |
| --- | --- | --- | --- | --- |
| 顾客 | 0 | 基本的 | 1 | ID |
| 顾客 | 0 | 唯一身份 | 1 | 姓名 |

## 使用重复值更新

如果我们尝试用重复值更新具有唯一索引的列，数据库引擎会生成错误。

### 示例

假设之前创建了 `CUSTOMERS` 表，并使用以下查询在名为 `ADDRESS` 的列上创建唯一索引-

```sql
CREATE UNIQUE INDEX ADD_UNIQUE_INDEX ON CUSTOMERS(ADDRESS);
```

现在，让我们使用以下查询用重复的（已存在的数据）值更新名为 `ADDRESS` 的列中的值 -

```sql
UPDATE CUSTOMERS SET ADDRESS = 'Mumbai' WHERE ADDRESS = 'Delhi';
```

### 输出

执行上述查询时，输出显示如下 -

```
ERROR 1062 (23000): Duplicate entry 'Mumbai' for key 'customers.ADD_UNIQUE_INDEX'
```

## 在多个字段上创建唯一索引

我们还可以使用 `CREATE UNIQUE INDEX` 语句在表的多个字段或列上创建唯一索引。为此，您只需将列名（您需要在其上创建索引）传递给查询。

### 示例

让我们考虑一下之前创建的 `CUSTOMERS` 表，而不是创建新表。我们将使用以下查询在 `NAME` 和 `AGE` 列上创建唯一索引 -

```sql
CREATE UNIQUE INDEX MUL_UNIQUE_INDEX ON CUSTOMERS(NAME, AGE);
```

### 输出

当我们执行上述查询时，获得的输出如下 -

```
Query OK, 0 rows affected (0.04 sec)
Records: 0  Duplicates: 0  Warnings: 0.
```

### 确认

现在，让我们列出使用以下查询在 `CUSTOMERS` 表上创建的所有索引 -

```sql
SHOW INDEX FROM CUSTOMERS;
```

正如您所观察到的，您可以在索引列表中找到列名 `NAME` 和 `AGE` 以及 `ID`（主键）。

| 桌子 | 非唯一 | 键名 | 索引中的序列 | 列名 |
| --- | --- | --- | --- | --- |
| 顾客 | 0 | 基本的 | 1 | ID |
| 顾客 | 0 | MUL_UNIQUE_INDEX | 1 | 姓名 |
| 顾客 | 0 | MUL_UNIQUE_INDEX | 2 | 年龄 |