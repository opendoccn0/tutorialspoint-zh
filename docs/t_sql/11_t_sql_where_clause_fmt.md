# T-SQL - WHERE 子句

MS SQL Server `WHERE`子句用于在从单个表获取数据或连接多个表时指定条件。

如果满足给定条件，则仅从表中返回特定值。您必须使用 `WHERE` 子句来过滤记录并仅获取必要的记录。

`WHERE` 子句不仅用在 `SELECT` 语句中，还用在 `UPDATE`、`DELETE` 语句等中，我们将在后续章节中讨论。

## 句法

以下是带有 `WHERE` 子句的 `SELECT` 语句的基本语法 -

```sql
SELECT column1, column2, columnN  
FROM table_name 
WHERE [condition]
```

您可以使用比较或逻辑运算符（如 `>`、`<`、`=`、`LIKE`、`NOT` 等）指定条件。下面的示例将阐明这个概念。

## 例子

考虑具有以下记录的 `CUSTOMERS` 表 -

```
ID  NAME       AGE       ADDRESS            SALARY 
1   Ramesh     32        Ahmedabad          2000.00 
2   Khilan     25        Delhi              1500.00 
3   kaushik    23        Kota               2000.00 
4   Chaitali   25        Mumbai             6500.00 
5   Hardik     27        Bhopal             8500.00 
6   Komal      22        MP                 4500.00 
7   Muffy      24        Indore             10000.00
```

以下命令是从 `CUSTOMERS` 表中获取工资大于 2000 的 `ID`、`NAME` 和 `SALARY` 字段的示例。

```sql
SELECT ID, NAME, SALARY  
FROM CUSTOMERS 
WHERE SALARY > 2000;
```

上述命令将产生以下输出。

```
ID  NAME       SALARY 
4   Chaitali   6500.00 
5   Hardik     8500.00 
6   Komal      4500.00 
7   Muffy      10000.00
```

以下命令是一个示例，它将从 `CUSTOMERS` 表中获取名为“Hardik”的客户的 `ID`、`NAME` 和 `SALARY` 字段。重要的是要注意，所有字符串都应在单引号 (`'`) 内给出，而数值应在不带任何引号的情况下给出，如上例所示 -

```sql
SELECT ID, NAME, SALARY  
FROM CUSTOMERS 
WHERE NAME = 'Hardik';
```

上述命令将产生以下输出。

```
ID  NAME     SALARY 
5   Hardik   8500.00
```