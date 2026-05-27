# SQLite 删除查询

SQLite `DELETE` 查询用于从表中删除现有记录。您可以将 `WHERE` 子句与 `DELETE` 查询一起使用来删除所选行，否则所有记录将被删除。

## 句法

以下是带有 `WHERE` 子句的 `DELETE` 查询的基本语法。

```
DELETE FROM table_name
WHERE [condition];
```

您可以使用 `AND` 或 `OR` 运算符组合 N 个条件。

## 例子

考虑具有以下记录的 `COMPANY` 表。

```
ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
1           Paul        32          California  20000.0
2           Allen       25          Texas       15000.0
3           Teddy       23          Norway      20000.0
4           Mark        25          Rich-Mond   65000.0
5           David       27          Texas       85000.0
6           Kim         22          South-Hall  45000.0
7           James       24          Houston     10000.0
```

以下是一个示例，它将删除 `ID` 为 7 的客户。

```
sqlite> DELETE FROM COMPANY WHERE ID = 7;
```

现在 `COMPANY` 表将有以下记录。

```
ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
1           Paul        32          California  20000.0
2           Allen       25          Texas       15000.0
3           Teddy       23          Norway      20000.0
4           Mark        25          Rich-Mond   65000.0
5           David       27          Texas       85000.0
6           Kim         22          South-Hall  45000.0
```

如果要删除 `COMPANY` 表中的所有记录，则不需要在 `DELETE` 查询中使用 `WHERE` 子句，如下所示：

```
sqlite> DELETE FROM COMPANY;
```

现在，`COMPANY` 表没有任何记录，因为所有记录已被 `DELETE` 语句删除。