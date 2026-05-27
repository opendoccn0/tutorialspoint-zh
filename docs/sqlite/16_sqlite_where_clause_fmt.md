# SQLite - WHERE 子句

SQLite `WHERE`子句用于指定从一张表或多张表中获取数据时的条件。

如果满足给定条件，则表示 true，则返回表中的特定值。您必须使用`WHERE`子句来过滤记录并仅获取必要的记录。

`WHERE`子句不仅用在`SELECT`语句中，还用在`UPDATE`、`DELETE`语句等中，这将在后续章节中介绍。

## 句法

以下是带有`WHERE`子句的 SQLite `SELECT`语句的基本语法。

```sql
SELECT column1, column2, columnN 
FROM table_name
WHERE [condition]
```

## 例子

[您可以使用比较或逻辑运算符](/sqlite/sqlite_operators.htm)（例如 `>`、`<`、`=`、`LIKE`、`NOT` 等）指定条件。考虑具有以下记录的`COMPANY`表：

```sql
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

以下是一个简单的示例，展示了 SQLite 逻辑运算符的用法。以下`SELECT`语句列出了`AGE`大于或等于 25**并且**`SALARY`大于或等于 65000.00 的所有记录。

```sql
sqlite> SELECT * FROM COMPANY WHERE AGE >= 25 AND SALARY >= 65000;

ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
4           Mark        25          Rich-Mond   65000.0
5           David       27          Texas       85000.0
```

下面的`SELECT`语句列出了`AGE`大于或等于 25**或**`SALARY`大于或等于 65000.00 的所有记录。

```sql
sqlite> SELECT * FROM COMPANY WHERE AGE >= 25 OR SALARY >= 65000;

ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
1           Paul        32          California  20000.0
2           Allen       25          Texas       15000.0
4           Mark        25          Rich-Mond   65000.0
5           David       27          Texas       85000.0
```

下面的`SELECT`语句列出了所有`AGE`不为 NULL 的记录，这意味着所有记录，因为没有一条记录的`AGE`等于 NULL。

```sql
sqlite> SELECT * FROM COMPANY WHERE AGE IS NOT NULL;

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

下面的`SELECT`语句列出了`NAME`以“Ki”开头的所有记录，与“Ki”后面的内容无关。

```sql
sqlite> SELECT * FROM COMPANY WHERE NAME LIKE 'Ki%';

ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
6           Kim         22          South-Hall  45000.0
```

下面的`SELECT`语句列出了`NAME`以“Ki”开头的所有记录，与“Ki”后面的内容无关。

```sql
sqlite> SELECT * FROM COMPANY WHERE NAME GLOB 'Ki*';

ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
6           Kim         22          South-Hall  45000.0
```

以下`SELECT`语句列出了`AGE`值为 25 或 27 的所有记录。

```sql
sqlite> SELECT * FROM COMPANY WHERE AGE IN ( 25, 27 );

ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
2           Allen       25          Texas       15000.0
4           Mark        25          Rich-Mond   65000.0
5           David       27          Texas       85000.0
```

下面的`SELECT`语句列出了`AGE`值既不是 25 也不是 27 的所有记录。

```sql
sqlite> SELECT * FROM COMPANY WHERE AGE NOT IN ( 25, 27 );

ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
1           Paul        32          California  20000.0
3           Teddy       23          Norway      20000.0
6           Kim         22          South-Hall  45000.0
7           James       24          Houston     10000.0
```

以下`SELECT`语句列出了`AGE`值在`BETWEEN 25 AND 27`之间的所有记录。

```sql
sqlite> SELECT * FROM COMPANY WHERE AGE BETWEEN 25 AND 27;

ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
2           Allen       25          Texas       15000.0
4           Mark        25          Rich-Mond   65000.0
5           David       27          Texas       85000.0
```

下面的`SELECT`语句使用 SQL 子查询，其中子查询查找所有具有`SALARY > 65000`的`AGE`字段的记录，后面的`WHERE`子句与`EXISTS`运算符一起使用，列出外部查询中存在`AGE`的所有记录在子查询返回的结果中：

```sql
sqlite> SELECT AGE FROM COMPANY 
   WHERE EXISTS (SELECT AGE FROM COMPANY WHERE SALARY > 65000);

AGE
```

以下`SELECT`语句使用 SQL 子查询，其中子查询查找所有`AGE`字段具有`SALARY > 65000`的记录，并且后面的`WHERE`子句与`>`运算符一起使用，列出外部查询中`AGE`更大的所有记录比子查询返回结果中的年龄。

```sql
sqlite> SELECT * FROM COMPANY 
   WHERE AGE > (SELECT AGE FROM COMPANY WHERE SALARY > 65000);

ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
1           Paul        32          California  20000.0
```