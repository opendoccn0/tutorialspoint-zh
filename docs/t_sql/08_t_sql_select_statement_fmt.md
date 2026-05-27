# T-SQL - SELECT 语句

---

SQL Server `SELECT`语句用于从数据库表中获取数据，并以结果表的形式返回数据。这些结果表称为**结果集**。

## 句法

以下是 `SELECT` 语句的基本语法 -

```sql
SELECT column1, column2, columnN FROM table_name;
```

其中，`column1`、`column2`...是要获取其值的表的字段。如果您想获取该字段中的所有可用字段，则可以使用以下语法 -

```sql
SELECT * FROM table_name;
```

## 例子

考虑具有以下记录的 `CUSTOMERS` 表 -

```sql
ID  NAME       AGE       ADDRESS             SALARY 
1   Ramesh     32        Ahmedabad           2000.00 
2   Khilan     25        Delhi               1500.00 
3   kaushik    23        Kota                2000.00 
4   Chaitali   25        Mumbai              6500.00 
5   Hardik     27        Bhopal              8500.00 
6   Komal      22        MP                  4500.00 
7   Muffy      24        Indore              10000.00
```

以下命令是一个示例，它将获取 `CUSTOMERS` 表中可用客户的 `ID`、`NAME` 和 `SALARY` 字段 -

```sql
SELECT ID, NAME, SALARY FROM CUSTOMERS;
```

上述命令将产生以下输出。

```sql
ID  NAME          SALARY 
1   Ramesh        2000.00 
2   Khilan        1500.00 
3   kaushik       2000.00 
4   Chaitali      6500.00 
5   Hardik        8500.00 
6   Komal         4500.00 
7   Muffy         10000.00
```

如果要获取 `CUSTOMERS` 表的所有字段，请使用以下查询 -

```sql
SELECT * FROM CUSTOMERS;
```

以上将产生以下输出。

```sql
ID  NAME       AGE       ADDRESS              SALARY 
1   Ramesh     32        Ahmedabad            2000.00 
2   Khilan     25        Delhi                1500.00 
3   kaushik    23        Kota                 2000.00 
4   Chaitali   25        Mumbai               6500.00 
5   Hardik     27        Bhopal               8500.00 
6   Komal      22        MP                   4500.00 
7   Muffy      24        Indore               10000.00
```