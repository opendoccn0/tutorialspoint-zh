# SQLite - INDEXED BY 子句

“`INDEXED BY` 索引名称”子句指定必须使用指定索引才能查找上表中的值。

如果 `index-name` 不存在或不能用于查询，则 `SQLite` 语句的准备将失败。

“`NOT INDEXED`”子句指定访问上表时不应使用任何索引，包括由 `UNIQUE` 和 `PRIMARY KEY` 约束创建的隐含索引。

但是，即使指定“`NOT INDEXED`”，`INTEGER PRIMARY KEY` 仍可用于查找条目。

## 句法

以下是 `INDEXED BY` 子句的语法，它可以与 `DELETE`、`UPDATE` 或 `SELECT` 语句一起使用。

```
SELECT|DELETE|UPDATE column1, column2...
INDEXED BY (index_name)
table_name
WHERE (CONDITION);
```

## 例子

考虑表 `COMPANY`（/sqlite/company.sql）我们将创建一个索引并使用它来执行 `INDEXED BY` 操作。

```
sqlite> CREATE INDEX salary_index ON COMPANY(salary);
sqlite>
```

现在从表 `COMPANY` 中选择数据，您可以使用 `INDEXED BY` 子句，如下所示 -

```
sqlite> SELECT * FROM COMPANY INDEXED BY salary_index WHERE salary > 5000;
```

这将产生以下结果。

```
ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
7           James       24          Houston     10000.0
2           Allen       25          Texas       15000.0
1           Paul        32          California  20000.0
3           Teddy       23          Norway      20000.0
6           Kim         22          South-Hall  45000.0
4           Mark        25          Rich-Mond   65000.0
5           David       27          Texas       85000.0
```