# T-SQL - DISTINCT 子句

MS SQL Server `DISTINCT` 关键字与 `SELECT` 语句结合使用，以消除所有重复记录并仅获取唯一记录。

可能存在这样的情况：表中存在多个重复记录。在获取此类记录时，仅获取唯一记录而不是获取重复记录更有意义。

## 句法

以下是 `DISTINCT` 关键字消除重复记录的基本语法。

```sql
SELECT DISTINCT column1, column2,.....columnN  
FROM table_name 
WHERE [condition]
```

## 例子

考虑具有以下记录的 `CUSTOMERS` 表。

```sql
ID  NAME       AGE       ADDRESS            SALARY 
1   Ramesh     32        Ahmedabad          2000.00 
2   Khilan     25        Delhi              1500.00 
3   kaushik    23        Kota               2000.00 
4   Chaitali   25        Mumbai             6500.00 
5   Hardik     27        Bhopal             8500.00 
6   Komal      22        MP                 4500.00 
7   Muffy      24        Indore             10000.00
```

让我们看看下面的 `SELECT` 查询如何返回重复的工资记录。

```sql
SELECT SALARY FROM CUSTOMERS 
   ORDER BY SALARY
```

上面的命令将产生以下输出，其中工资 `2000` 出现两次，这是原始表中的重复记录。

```sql
SALARY 
1500.00 
2000.00 
2000.00 
4500.00 
6500.00 
8500.00 
10000.00
```

现在让我们在上面的 `SELECT` 查询中使用 `DISTINCT` 关键字并查看结果。

```sql
SELECT DISTINCT SALARY FROM CUSTOMERS 
   ORDER BY SALARY
```

上面的命令产生以下输出，其中没有任何重复的条目。

```sql
SALARY 
1500.00 
2000.00 
4500.00 
6500.00 
8500.00 
10000.00
```