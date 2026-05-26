# PostgreSQL - `ALTER TABLE` 命令

---

PostgreSQL `ALTER TABLE` 命令用于添加、删除或修改现有表中的列。

您还可以使用 `ALTER TABLE` 命令在现有表上添加和删除各种约束。

## 句法

在现有表中添加新列的 `ALTER TABLE` 基本语法如下：

```sql
ALTER TABLE table_name ADD column_name datatype;
```

`ALTER TABLE` 到现有表中 `DROP COLUMN` 的基本语法如下：

```sql
ALTER TABLE table_name DROP COLUMN column_name;
```

`ALTER TABLE` 更改表中列的 `数据类型` 的基本语法如下：

```sql
ALTER TABLE table_name ALTER COLUMN column_name TYPE datatype;
```

`ALTER TABLE` 向表中的列添加 `NOT NULL` 约束的基本语法如下：

```sql
ALTER TABLE table_name MODIFY column_name datatype NOT NULL;
```

`ALTER TABLE` 向表添加唯一约束的基本语法如下：

```sql
ALTER TABLE table_name
ADD CONSTRAINT MyUniqueConstraint UNIQUE(column1, column2...);
```

`ALTER TABLE` 向表添加检查约束的基本语法如下：

```sql
ALTER TABLE table_name
ADD CONSTRAINT MyUniqueConstraint CHECK (CONDITION);
```

`ALTER TABLE` 向表添加主键约束的基本语法如下：

```sql
ALTER TABLE table_name
ADD CONSTRAINT MyPrimaryKey PRIMARY KEY (column1, column2...);
```

`ALTER TABLE` 从表中删除约束的基本语法如下：

```sql
ALTER TABLE table_name
DROP CONSTRAINT MyUniqueConstraint;
```

如果您使用 MySQL，代码如下：

```sql
ALTER TABLE table_name
DROP INDEX MyUniqueConstraint;
```

`ALTER TABLE` 从表中删除 `PRIMARY KEY` 约束的基本语法如下：

```sql
ALTER TABLE table_name
DROP CONSTRAINT MyPrimaryKey;
```

如果您使用 MySQL，代码如下：

```sql
ALTER TABLE table_name
DROP PRIMARY KEY;
```

## 例子

考虑我们的 [`COMPANY`](/postgresql/company.sql) 表有以下记录：

```sql
 id | name  | age | address   | salary
----+-------+-----+-----------+--------
  1 | Paul  |  32 | California|  20000
  2 | Allen |  25 | Texas     |  15000
  3 | Teddy |  23 | Norway    |  20000
  4 | Mark  |  25 | Rich-Mond |  65000
  5 | David |  27 | Texas     |  85000
  6 | Kim   |  22 | South-Hall|  45000
  7 | James |  24 | Houston   |  10000
```

以下是在现有表中添加新列的示例：

```sql
testdb=# ALTER TABLE COMPANY ADD GENDER char(1);
```

现在，`COMPANY` 表已更改，以下是 `SELECT` 语句的输出：

```sql
 id | name  | age | address     | salary | gender
----+-------+-----+-------------+--------+--------
  1 | Paul  |  32 | California  |  20000 |
  2 | Allen |  25 | Texas       |  15000 |
  3 | Teddy |  23 | Norway      |  20000 |
  4 | Mark  |  25 | Rich-Mond   |  65000 |
  5 | David |  27 | Texas       |  85000 |
  6 | Kim   |  22 | South-Hall  |  45000 |
  7 | James |  24 | Houston     |  10000
(7 rows)
```

以下是从现有表中删除性别列的示例：

```sql
testdb=# ALTER TABLE COMPANY DROP GENDER;
```

现在，`COMPANY` 表已更改，以下是 `SELECT` 语句的输出：

```sql
 id | name  | age | address   | salary
----+-------+-----+-----------+--------
  1 | Paul  |  32 | California|  20000
  2 | Allen |  25 | Texas     |  15000
  3 | Teddy |  23 | Norway    |  20000
  4 | Mark  |  25 | Rich-Mond |  65000
  5 | David |  27 | Texas     |  85000
  6 | Kim   |  22 | South-Hall|  45000
  7 | James |  24 | Houston   |  10000
```