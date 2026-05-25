# SQLite - 表达式

* * *

表达式是一个或多个值、运算符和计算结果为某个值的 SQL 函数的组合。

SQL 表达式类似于公式，它们是用查询语言编写的。您还可以用来查询数据库中的一组特定数据。

### 句法

考虑 SELECT 语句的基本语法如下 -

```
SELECT column1, column2, columnN 
FROM table_name 
WHERE [CONDITION | EXPRESSION];

```

以下是不同类型的 SQLite 表达式。

## SQLite - 布尔表达式

SQLite 布尔表达式基于匹配单个值来获取数据。以下是语法 -

```
SELECT column1, column2, columnN 
FROM table_name 
WHERE SINGLE VALUE MATCHTING EXPRESSION;

```

考虑具有以下记录的 COMPANY 表 -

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

以下是一个简单的示例，展示了 SQLite 布尔表达式的用法 -

```
sqlite> SELECT * FROM COMPANY WHERE SALARY = 10000;

ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
4           James        24          Houston   10000.0

```

## SQLite - 数字表达式

这些表达式用于在任何查询中执行任何数学运算。以下是语法 -

```
SELECT numerical_expression as OPERATION_NAME
[FROM table_name WHERE CONDITION] ;

```

这里， numeric_expression 用于数学表达式或任何公式。以下是一个显示 SQLite 数字表达式用法的简单示例。

```
sqlite> SELECT (15 + 6) AS ADDITION
ADDITION = 21

```

有几个内置函数，例如**avg()、sum()、count()**等，用于针对表或特定表列执行所谓的**聚合数据计算。**

```
sqlite> SELECT COUNT(*) AS "RECORDS" FROM COMPANY; 
RECORDS = 7

```

## SQLite - 日期表达式

日期表达式返回当前系统日期和时间值。这些表达式用于各种数据操作。

```
sqlite> SELECT CURRENT_TIMESTAMP;
CURRENT_TIMESTAMP = 2013-03-17 10:43:35

```