# SQLite - AND & OR 运算符

SQLite `AND` & `OR` 运算符用于编译多个条件以缩小 SQLite 语句中所选数据的范围。这两个运算符称为**合取运算符**。

这些运算符提供了一种在同一 SQLite 语句中与不同运算符进行多次比较的方法。

## AND 运算符

`AND` 运算符允许 SQLite 语句的 WHERE 子句中存在多个条件。使用 `AND` 运算符时，当所有条件都为真时，将假定完整条件为真。例如，仅当条件 1 和条件 2 都为真时，`[条件 1] AND [条件 2]` 才为真。

### 句法

以下是 `AND` 运算符与 WHERE 子句的基本语法。

```
SELECT column1, column2, columnN 
FROM table_name
WHERE [condition1] AND [condition2]...AND [conditionN];
```

您可以使用 `AND` 运算符组合**N**个条件。对于 SQLite 语句要执行的操作，无论是事务还是查询，所有由 `AND` 分隔的条件都必须为 TRUE。

### 例子

考虑具有以下记录的 `COMPANY` 表 -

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

以下 `SELECT` 语句列出了 `AGE` 大于或等于 25**并且** `SALARY` 大于或等于 65000.00 的所有记录。

```
sqlite> SELECT * FROM COMPANY WHERE AGE >= 25 AND SALARY >= 65000;

ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
4           Mark        25          Rich-Mond   65000.0
5           David       27          Texas       85000.0
```

## OR 运算符

`OR` 运算符还用于组合 SQLite 语句的 WHERE 子句中的多个条件。使用 `OR` 运算符时，当至少任何一个条件为真时，将假定完整条件为真。例如，如果条件 1 或条件 2 为真，则 `[条件 1] OR [条件 2]` 为真。

### 句法

以下是 `OR` 运算符与 WHERE 子句的基本语法。

```
SELECT column1, column2, columnN 
FROM table_name
WHERE [condition1] OR [condition2]...OR [conditionN]
```

您可以使用 `OR` 运算符组合**N**个条件。对于 SQLite 语句要执行的操作，无论是事务还是查询，只有由 `OR` 分隔的任何一个条件必须为 TRUE。

### 例子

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

下面的 `SELECT` 语句列出了 `AGE` 大于或等于 25**或** `SALARY` 大于或等于 65000.00 的所有记录。

```
sqlite> SELECT * FROM COMPANY WHERE AGE >= 25 OR SALARY >= 65000;

ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
1           Paul        32          California  20000.0
2           Allen       25          Texas       15000.0
4           Mark        25          Rich-Mond   65000.0
5           David       27          Texas       85000.0
```