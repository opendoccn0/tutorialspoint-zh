# AND 和 OR 合取运算符

PostgreSQL `AND`和`OR`运算符用于组合多个条件以缩小 PostgreSQL 语句中所选数据的范围。这两个运算符称为合取运算符。

这些运算符提供了一种在同一 PostgreSQL 语句中与不同运算符进行多次比较的方法。

## AND 运算符

`AND`运算符允许 PostgreSQL 语句的 `WHERE` 子句中存在多个条件。使用 `AND` 运算符时，当所有条件都为真时，将假定完整条件为真。例如，仅当 `[条件1]` 和 `[条件2]` 都为真时，`[条件1] AND [条件2]` 才为真。

### 句法

`AND` 运算符与 `WHERE` 子句的基本语法如下：

```sql
SELECT column1, column2, columnN
FROM table_name
WHERE [condition1] AND [condition2]...AND [conditionN];
```

您可以使用 `AND` 运算符组合 N 个条件。对于 PostgreSQL 语句要执行的操作，无论是事务还是查询，所有由 `AND` 分隔的条件都必须为 `TRUE`。

### 例子

考虑表`COMPANY`（`/postgresql/company.sql`）的记录如下：

```sql
testdb# select * from COMPANY;
 id | name  | age | address   | salary
----+-------+-----+-----------+--------
  1 | Paul  |  32 | California|  20000
  2 | Allen |  25 | Texas     |  15000
  3 | Teddy |  23 | Norway    |  20000
  4 | Mark  |  25 | Rich-Mond |  65000
  5 | David |  27 | Texas     |  85000
  6 | Kim   |  22 | South-Hall|  45000
  7 | James |  24 | Houston   |  10000
(7 rows)
```

以下 `SELECT` 语句列出了 `AGE` 大于或等于 25 **并且** `SALARY` 大于或等于 65000.00 的所有记录：

```sql
testdb=# SELECT * FROM COMPANY WHERE AGE >= 25 AND SALARY >= 65000;
```

上面给出的 PostgreSQL 语句将产生以下结果：

```sql
 id | name  | age | address    | salary
----+-------+-----+------------+--------
  4 | Mark  |  25 | Rich-Mond  |  65000
  5 | David |  27 | Texas      |  85000
(2 rows)
```

## OR 运算符

`OR` 运算符还用于组合 PostgreSQL 语句的 `WHERE` 子句中的多个条件。使用 `OR` 运算符时，当至少任何一个条件为真时，将假定完整条件为真。例如，如果 `[条件1]` 或 `[条件2]` 为真，则 `[条件1] OR [条件2]` 为真。

### 句法

`OR` 运算符与 `WHERE` 子句的基本语法如下：

```sql
SELECT column1, column2, columnN
FROM table_name
WHERE [condition1] OR [condition2]...OR [conditionN]
```

您可以使用 `OR` 运算符组合 N 个条件。对于 PostgreSQL 语句要执行的操作，无论是事务还是查询，只有由 `OR` 分隔的条件中的任何一个必须为 `TRUE`。

### 例子

考虑`COMPANY`表（`/postgresql/company.sql`），有以下记录：

```sql
 # select * from COMPANY;
  id | name  | age | address   | salary
 ----+-------+-----+-----------+--------
   1 | Paul  |  32 | California|  20000
   2 | Allen |  25 | Texas     |  15000
   3 | Teddy |  23 | Norway    |  20000
   4 | Mark  |  25 | Rich-Mond |  65000
   5 | David |  27 | Texas     |  85000
   6 | Kim   |  22 | South-Hall|  45000
   7 | James |  24 | Houston   |  10000
(7 rows)
```

以下 `SELECT` 语句列出了 `AGE` 大于或等于 25 **或** `SALARY` 大于或等于 65000.00 的所有记录：

```sql
testdb=# SELECT * FROM COMPANY WHERE AGE >= 25 OR SALARY >= 65000;
```

上面给出的 PostgreSQL 语句将产生以下结果：

```sql
 id | name  | age | address    | salary
----+-------+-----+------------+--------
  1 | Paul  |  32 | California |  20000
  2 | Allen |  25 | Texas      |  15000
  4 | Mark  |  25 | Rich-Mond  |  65000
  5 | David |  27 | Texas      |  85000
(4 rows)
```