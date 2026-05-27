# SQLite - ORDER BY 子句

* * *

SQLite `ORDER BY`子句用于根据一列或多列以升序或降序对数据进行排序。

## 句法

以下是 `ORDER BY` 子句的基本语法。

```sql
SELECT column-list 
FROM table_name 
[WHERE condition] 
[ORDER BY column1, column2, .. columnN] [ASC | DESC];
```

您可以在 `ORDER BY` 子句中使用多个列。确保无论您使用什么列进行排序，该列都应该在列列表中可用。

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

以下是一个示例，它将按 `SALARY` 降序对结果进行排序。

```sql
sqlite> SELECT * FROM COMPANY ORDER BY SALARY ASC;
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

以下是一个示例，它将按 `NAME` 和 `SALARY` 降序对结果进行排序。

```sql
sqlite> SELECT * FROM COMPANY ORDER BY NAME, SALARY ASC;
```

这将产生以下结果。

```
ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
2           Allen       25          Texas       15000.0
5           David       27          Texas       85000.0
7           James       24          Houston     10000.0
6           Kim         22          South-Hall  45000.0
4           Mark        25          Rich-Mond   65000.0
1           Paul        32          California  20000.0
3           Teddy       23          Norway      20000.0
```

以下是一个示例，它将按 `NAME` 降序对结果进行排序。

```sql
sqlite> SELECT * FROM COMPANY ORDER BY NAME DESC;
```

这将产生以下结果。

```
ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
3           Teddy       23          Norway      20000.0
1           Paul        32          California  20000.0
4           Mark        25          Rich-Mond   65000.0
6           Kim         22          South-Hall  45000.0
7           James       24          Houston     10000.0
5           David       27          Texas       85000.0
2           Allen       25          Texas       15000.0
```