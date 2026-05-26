# PostgreSQL - DISTINCT 关键字

PostgreSQL `DISTINCT`关键字与`SELECT`语句结合使用，以消除所有重复记录并仅获取唯一记录。

可能存在这样的情况：表中存在多个重复记录。在获取此类记录时，仅获取唯一记录而不是获取重复记录更有意义。

## 句法

用于消除重复记录的`DISTINCT`关键字的基本语法如下：

```sql
SELECT DISTINCT column1, column2,.....columnN
FROM table_name
WHERE [condition]
```

## 例子

考虑表`COMPANY`（位于`/postgresql/company.sql`）的记录如下：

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

让我们再向该表添加两条记录，如下所示：

```sql
INSERT INTO COMPANY (ID,NAME,AGE,ADDRESS,SALARY)
VALUES (8, 'Paul', 32, 'California', 20000.00 );

INSERT INTO COMPANY (ID,NAME,AGE,ADDRESS,SALARY)
VALUES (9, 'Allen', 25, 'Texas', 15000.00 );
```

现在，`COMPANY`表中的记录将是：

```sql
 id | name  | age | address    | salary
----+-------+-----+------------+--------
  1 | Paul  |  32 | California |  20000
  2 | Allen |  25 | Texas      |  15000
  3 | Teddy |  23 | Norway     |  20000
  4 | Mark  |  25 | Rich-Mond  |  65000
  5 | David |  27 | Texas      |  85000
  6 | Kim   |  22 | South-Hall |  45000
  7 | James |  24 | Houston    |  10000
  8 | Paul  |  32 | California |  20000
  9 | Allen |  25 | Texas      |  15000
(9 rows)
```

首先，让我们看看以下`SELECT`查询如何返回重复的工资记录：

```sql
testdb=# SELECT name FROM COMPANY;
```

这将产生以下结果：

```sql
 name
-------
 Paul
 Allen
 Teddy
 Mark
 David
 Kim
 James
 Paul
 Allen
(9 rows)
```

现在，让我们在上面的`SELECT`查询中使用`DISTINCT`关键字并查看结果：

```sql
testdb=# SELECT DISTINCT name FROM COMPANY;
```

这将产生以下结果，我们没有任何重复的条目：

```sql
 name
-------
 Teddy
 Paul
 Mark
 David
 Allen
 Kim
 James
(7 rows)
```