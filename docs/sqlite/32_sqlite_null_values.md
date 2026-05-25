# SQLite - NULL 值

* * *

SQLite **NULL**是用于表示缺失值的术语。表中的 NULL 值是字段中显示为空白的值。

具有 NULL 值的字段是没有值的字段。了解 NULL 值与零值或包含空格的字段不同非常重要。

## 句法

以下是创建表时使用**NULL**的基本语法。

```
SQLite> CREATE TABLE COMPANY(
   ID INT PRIMARY KEY     NOT NULL,
   NAME           TEXT    NOT NULL,
   AGE            INT     NOT NULL,
   ADDRESS        CHAR(50),
   SALARY         REAL
);

```

这里，**NOT NULL**表示该列应始终接受给定数据类型的显式值。有两列我们没有使用 NOT NULL，这意味着这些列可以为 NULL。

具有 NULL 值的字段是在记录创建期间留空的字段。

## 例子

NULL 值在选择数据时可能会导致问题，因为将未知值与任何其他值进行比较时，结果始终未知且不包含在最终结果中。考虑下表，[公司](/sqlite/company.sql)具有以下记录 -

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

让我们使用 UPDATE 语句将一些可为空的值设置为 NULL，如下所示 -

```
sqlite> UPDATE COMPANY SET ADDRESS = NULL, SALARY = NULL where ID IN(6,7);

```

现在，COMPANY 表将具有以下记录。

```
ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
1           Paul        32          California  20000.0
2           Allen       25          Texas       15000.0
3           Teddy       23          Norway      20000.0
4           Mark        25          Rich-Mond   65000.0
5           David       27          Texas       85000.0
6           Kim         22
7           James       24

```

接下来，让我们看看如何使用**IS NOT NULL**运算符来列出所有 SALARY 不为 NULL 的记录。

```
sqlite> SELECT  ID, NAME, AGE, ADDRESS, SALARY
        FROM COMPANY
        WHERE SALARY IS NOT NULL;

```

上面的 SQLite 语句将产生以下结果 -

```
ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
1           Paul        32          California  20000.0
2           Allen       25          Texas       15000.0
3           Teddy       23          Norway      20000.0
4           Mark        25          Rich-Mond   65000.0
5           David       27          Texas       85000.0

```

**以下是IS NULL**运算符的用法，它将列出所有 SALARY 为 NULL 的记录。

```
sqlite> SELECT  ID, NAME, AGE, ADDRESS, SALARY
        FROM COMPANY
        WHERE SALARY IS NULL;

```

上面的 SQLite 语句将产生以下结果。

```
ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
6           Kim         22
7           James       24

```