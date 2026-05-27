# SQLite - LIMIT 子句

SQLite `LIMIT`子句用于限制 `SELECT` 语句返回的数据量。

## 句法

以下是带有 `LIMIT` 子句的 `SELECT` 语句的基本语法。

```sql
SELECT column1, column2, columnN 
FROM table_name
LIMIT [no of rows]
```

以下是 `LIMIT` 子句与 `OFFSET` 子句一起使用时的语法。

```sql
SELECT column1, column2, columnN 
FROM table_name
LIMIT [no of rows] OFFSET [row num]
```

SQLite 引擎将返回从下一行开始到给定 `OFFSET` 的行，如下面最后一个示例所示。

## 例子

考虑具有以下记录的 `COMPANY` 表：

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

以下是一个示例，它根据要从表中获取的行数来限制表中的行。

```sql
sqlite> SELECT * FROM COMPANY LIMIT 6;
```

这将产生以下结果。

```sql
ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
1           Paul        32          California  20000.0
2           Allen       25          Texas       15000.0
3           Teddy       23          Norway      20000.0
4           Mark        25          Rich-Mond   65000.0
5           David       27          Texas       85000.0
6           Kim         22          South-Hall  45000.0
```

但是在某些情况下，您可能需要从特定偏移量获取一组记录。下面是一个示例，它从第 `3` 个位置开始选取 `3` 条记录。

```sql
sqlite> SELECT * FROM COMPANY LIMIT 3 OFFSET 2;
```

这将产生以下结果。

```sql
ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
3           Teddy       23          Norway      20000.0
4           Mark        25          Rich-Mond   65000.0
5           David       27          Texas       85000.0
```