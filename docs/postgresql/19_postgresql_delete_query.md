# PostgreSQL - 删除查询

* * *

PostgreSQL **DELETE**查询用于从表中删除现有记录。您可以将 WHERE 子句与 DELETE 查询结合使用来删除所选行。否则，所有记录都会被删除。

## 句法

带 WHERE 子句的 DELETE 查询的基本语法如下 -

```
DELETE FROM table_name
WHERE [condition];

```

您可以使用 AND 或 OR 运算符组合 N 个条件。

## 例子

考虑表[COMPANY](/postgresql/company.sql)，其记录如下 -

```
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

以下是一个示例，它将删除 ID 为 7 的客户 -

```
testdb=# DELETE FROM COMPANY WHERE ID = 2;

```

现在，COMPANY 表将具有以下记录 -

```
 id | name  | age | address     | salary
----+-------+-----+-------------+--------
  1 | Paul  |  32 | California  |  20000
  3 | Teddy |  23 | Norway      |  20000
  4 | Mark  |  25 | Rich-Mond   |  65000
  5 | David |  27 | Texas       |  85000
  6 | Kim   |  22 | South-Hall  |  45000
  7 | James |  24 | Houston     |  10000
(6 rows)

```

如果要删除 COMPANY 表中的所有记录，则不需要将 WHERE 子句与 DELETE 查询一起使用，如下所示 -

```
testdb=# DELETE FROM COMPANY;

```

现在，COMPANY 表没有任何记录，因为所有记录已被 DELETE 语句删除。