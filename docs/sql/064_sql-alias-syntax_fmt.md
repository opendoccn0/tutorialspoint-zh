# SQL - 别名语法

---

您可以通过给数据库中的表或列指定另一个伪名称来临时重命名它们。这个假名称为`Alias`。使用别名是为了在 SQL 语句中寻址特定的表或列，而不更改其在数据库中的原始名称。别名是使用`AS`关键字创建的。

当处理涉及多个具有相似名称的表或列的复杂查询时，别名特别有用。通过为这些表或列分配临时名称，可以使 SQL 查询更具可读性且更易于理解。

## SQL 别名

别名用于在 SQL 查询中使用更短或更有意义的名称来寻址数据库表。表别名的基本语法如下。

```sql
SELECT column1, column2....
FROM table_name AS alias_name;
```

### 例子

假设我们使用 `CREATE TABLE` 语句在 MySQL 数据库中创建了一个名为 `CUSTOMERS` 的表，如下所示 -

```sql
CREATE TABLE CUSTOMERS (
   ID INT NOT NULL,
   NAME VARCHAR (20) NOT NULL,
   AGE INT NOT NULL,
   ADDRESS CHAR (25),
   SALARY DECIMAL (18, 2),       
   PRIMARY KEY (ID)
);
```

以下查询使用 `INSERT` 语句将值插入到该表中 -

```sql
INSERT INTO CUSTOMERS VALUES
(1, 'Ramesh', 32, 'Ahmedabad', 2000.00),
(2, 'Khilan', 25, 'Delhi', 1500.00),
(3, 'Kaushik', 23, 'Kota', 2000.00),
(4, 'Chaitali', 25, 'Mumbai', 6500.00),
(5, 'Hardik', 27, 'Bhopal', 8500.00),
(6, 'Komal', 22, 'Hyderabad', 4500.00),
(7, 'Muffy', 24, 'Indore', 10000.00);
```

获得的 `CUSTOMERS` 表如下 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| --- | --- | --- | --- | --- |
| 1 | 拉梅什 | 32 | 艾哈迈达巴德 | 2000.00 |
| 2 | 基兰 | 25 | 德里 | 1500.00 |
| 3 | 考希克 | 23 | 科塔 | 2000.00 |
| 4 | 柴塔利 | 25 | 孟买 | 6500.00 |
| 5 | 哈迪克 | 27 | 博帕尔 | 8500.00 |
| 6 | 科马尔 | 22 | 海得拉巴 | 4500.00 |
| 7 | 莫菲 | 24 | 印多尔 | 10000.00 |

现在，我们使用 `CREATE TABLE` 语句创建第二个表 `ORDERS`，如下所示 -

```sql
CREATE TABLE ORDERS (
   OID INT NOT NULL,
   DATES DATETIME NOT NULL,
   CUSTOMER_ID INT NOT NULL,
   AMOUNT INT NOT NULL,      
   PRIMARY KEY (OID)
);
```

以下查询使用 `INSERT` 语句将值插入到该表中 -

```sql
INSERT INTO ORDERS VALUES
(102, '2009-10-08 00:00:00', 3, 3000),
(100, '2009-10-08 00:00:00', 3, 1500),
(101, '2009-11-20 00:00:00', 2, 1560),
(103, '2008-05-20 00:00:00', 4, 2060);
```

获得的 `ORDERS` 表如下所示 -

| OID | 日期 | 客户ID | 数量 |
| --- | --- | --- | --- |
| 102 | 2009-10-08 00:00:00 | 3 | 3000.00 |
| 100 | 2009-10-08 00:00:00 | 3 | 1500.00 |
| 101 | 2009-11-20 00:00:00 | 2 | 1560.00 |
| 103 | 2008-05-20 00:00:00 | 4 | 2060.00 |

现在，以下查询显示了表别名的用法。`CUSTOMERS` 表的别名为 `C`，`ORDERS` 表的别名为 `O` -

```sql
SELECT C.ID, C.NAME, C.AGE, O.AMOUNT 
FROM CUSTOMERS AS C, ORDERS AS O
WHERE  C.ID = O.CUSTOMER_ID;
```

### 输出

这将产生以下结果 -

| ID | 姓名 | 年龄 | 数量 |
| --- | --- | --- | --- |
| 3 | 考希克 | 23 | 3000.00 |
| 3 | 考希克 | 23 | 1500.00 |
| 2 | 基兰 | 25 | 1560.00 |
| 4 | 柴塔利 | 25 | 2060.00 |

## 列名别名

我们还可以在 SQL 中使用列名的别名，以便在查询的结果集中为其指定不同的名称。列别名的基本语法如下 -

```sql
SELECT column_name AS alias_name
FROM table_name;
```

### 例子

以下是列别名的用法。这里，`NAME` 列的别名为 `CUSTOMER_NAME` -

```sql
SELECT ID AS CUSTOMER_ID, NAME AS CUSTOMER_NAME
FROM CUSTOMERS;
```

### 输出

这将产生以下结果 -

| 客户ID | 顾客姓名 |
| --- | --- |
| 1 | 拉梅什 |
| 2 | 基兰 |
| 3 | 考希克 |
| 4 | 柴塔利 |
| 5 | 哈迪克 |
| 6 | 科马尔 |
| 7 | 莫菲 |

## 使用自连接别名

SQL 自连接用于将表与其自身连接起来，就好像该表是两个表一样。在这个过程中，我们需要为其中一个临时名称的表使用别名，以避免误解。此重命名是使用别名完成的。

### 句法

以下是使用别名执行自连接的语法 -

```sql
SELECT column_name(s)
FROM my_table a, my_table b
ON a.join_column = b.join_column;
```

### 例子

现在，让我们使用以下自连接查询将 `CUSTOMERS` 表与其自身连接起来。我们的目标是在客户收入的基础上建立客户关系。在这里，我们使用带有列名和表名的别名 -

```sql
SELECT a.ID, b.NAME as EARNS_HIGHER, a.NAME as EARNS_LESS, a.SALARY as LOWER_SALARY
FROM CUSTOMERS a, CUSTOMERS b
WHERE a.SALARY < b.SALARY;
```

### 输出

上述查询的输出如下 -

| ID | EARNS_HIGHER | EARNS_LESS | LOWER_SALARY |
| --- | --- | --- | --- |
| 2 | 拉梅什 | 基兰 | 1500.00 |
| 2 | 考希克 | 基兰 | 1500.00 |
| 6 | 柴塔利 | 科马尔 | 4500.00 |
| 3 | 柴塔利 | 考希克 | 2000.00 |
| 2 | 柴塔利 | 基兰 | 1500.00 |
| 1 | 柴塔利 | 拉梅什 | 2000.00 |
| 6 | 哈迪克 | 科马尔 | 4500.00 |
| 4 | 哈迪克 | 柴塔利 | 6500.00 |
| 3 | 哈迪克 | 考希克 | 2000.00 |
| 2 | 哈迪克 | 基兰 | 1500.00 |
| 1 | 哈迪克 | 拉梅什 | 2000.00 |
| 3 | 科马尔 | 考希克 | 2000.00 |
| 2 | 科马尔 | 基兰 | 1500.00 |
| 1 | 科马尔 | 拉梅什 | 2000.00 |
| 6 | 莫菲 | 科马尔 | 4500.00 |
| 5 | 莫菲 | 哈迪克 | 8500.00 |
| 4 | 莫菲 | 柴塔利 | 6500.00 |
| 3 | 莫菲 | 考希克 | 2000.00 |
| 2 | 莫菲 | 基兰 | 1500.00 |
| 1 | 莫菲 | 拉梅什 | 2000.00 |