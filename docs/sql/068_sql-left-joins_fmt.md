# SQL-左连接

连接用于根据两个或多个表之间的逻辑关系检索记录。该关系是使用连接条件定义的。正如我们在前面的章节中讨论的，有两种类型的连接 -

*   [内部联接](/sql/sql-inner-joins.htm)
*   外连接

左连接是一种外连接，它检索第一个表中的所有记录并将它们与第二个表中的记录进行匹配。首先我们先来了解一下什么是外连接。

## 什么是外连接？

外连接用于将多个数据库表连接成一个组合结果集，其中包括所有记录，即使它们不满足连接条件。对于不满足连接条件的这些记录，将显示 NULL 值。

仅当左表（或第一个表）的记录多于右表（或第二个表）的记录时，才会发生这种情况，反之亦然。

外连接分为三种类型，即 -

*   **左（外）连接：** 检索第一个表中的所有记录，匹配第二个表中的记录以及不匹配行中的 NULL 值。
*   **[右（外）连接](/sql/sql-right-joins.htm)：** 检索第二个表中的所有记录，匹配第一个表中的记录以及不匹配行中的 NULL 值。
*   **[Full (Outer) Join](/sql/sql-full-joins.htm)：** 从两个表中检索记录并用 NULL 填充不匹配的值。

下图说明了两个表（即 `EmpDetails` 和 `MaritalStatus`）之间的各种外部联接。这里，根据连接谓词 `EmpDetails.EmpID = MaritalStatus.EmpID` 推测连接操作。

![右连接](img/99d0f556207b14f21edebe56b6dcb804.png)

## SQL 左连接

SQL中的`Left Join`或`Left Outer Join`组合两个或多个表，其中第一个表完整返回；但是，仅从后续表中检索匹配的记录。如果后续表中匹配零 (0) 条记录，则联接仍将在结果中返回一行，但右表中的每一列中都包含 NULL。

![左连接](img/5518e8e20f8995d979c0fcb3d696c28c.png)

> 如果第一个表中的行数小于第二个表中的行数，则第二个表中与第一个表中没有任何对应项的行将从结果中丢弃。

### 句法

以下是 SQL 中`Left Join`的基本语法 -

```sql
SELECT column_name(s)
FROM table1
LEFT JOIN table2
ON table1.column_name = table2.column_name;
```

### 例子

为了更好地理解这个查询，让我们在现有数据库中创建一些表，并使用左连接或左外连接连接它们。

假设我们使用以下查询创建了一个名为 `CUSTOMERS` 的表，其中包含客户的个人详细信息，包括姓名、年龄、地址和工资。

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

现在使用 `INSERT` 语句将值插入到该表中，如下所示 -

```sql
INSERT INTO CUSTOMERS VALUES
(1, 'Ramesh', 32, 'Ahmedabad', 2000.00 ),
(2, 'Khilan', 25, 'Delhi', 1500.00 ),
(3, 'Kaushik', 23, 'Kota', 2000.00 ),
(4, 'Chaitali', 25, 'Mumbai', 6500.00 ),
(5, 'Hardik', 27, 'Bhopal', 8500.00 ),
(6, 'Komal', 22, 'Hyderabad', 4500.00 ),
(7, 'Muffy', 24, 'Indore', 10000.00 );
```

该表将创建为 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
|----|------|------|------|------|
| 1 | 拉梅什 | 32 | 艾哈迈达巴德 | 2000.00 |
| 2 | 基兰 | 25 | 德里 | 1500.00 |
| 3 | 考希克 | 23 | 科塔 | 2000.00 |
| 4 | 柴塔利 | 25 | 孟买 | 6500.00 |
| 5 | 哈迪克 | 27 | 博帕尔 | 8500.00 |
| 6 | 科马尔 | 22 | 海得拉巴 | 4500.00 |
| 7 | 莫菲 | 24 | 印多尔 | 10000.00 |

让我们创建另一个表 `ORDERS`，其中包含订单的详细信息以及订单的日期。

```sql
CREATE TABLE ORDERS (
   OID INT NOT NULL,
   DATE VARCHAR (20) NOT NULL,
   CUSTOMER_ID INT NOT NULL,
   AMOUNT DECIMAL (18, 2)
);
```

使用 `INSERT` 语句，将值插入到该表中，如下所示 -

```sql
INSERT INTO ORDERS VALUES 
(102, '2009-10-08 00:00:00', 3, 3000.00),
(100, '2009-10-08 00:00:00', 3, 1500.00),
(101, '2009-11-20 00:00:00', 2, 1560.00),
(103, '2008-05-20 00:00:00', 4, 2060.00);
```

该表显示如下 -

| OID | 日期 | CUSTOMER_ID | AMOUNT |
|-----|------|-------------|--------|
| 102 | 2009-10-08 00:00:00 | 3 | 3000.00 |
| 100 | 2009-10-08 00:00:00 | 3 | 1500.00 |
| 101 | 2009-11-20 00:00:00 | 2 | 1560.00 |
| 103 | 2008-05-20 00:00:00 | 4 | 2060.00 |

**在左连接查询**之后，检索在指定日期下订单和未下订单的客户的详细信息。如果没有找到匹配项，下面的查询将在该记录中返回 NULL。

```sql
SELECT ID, NAME, AMOUNT, DATE
FROM CUSTOMERS
LEFT JOIN ORDERS
ON CUSTOMERS.ID = ORDERS.CUSTOMER_ID;
```

### 输出

结果表如下：

| ID | 姓名 | AMOUNT | DATE |
|----|------|--------|------|
| 1 | 拉梅什 | NULL | NULL |
| 2 | 基兰 | 1560.00 | 2009-11-20 00:00:00 |
| 3 | 考希克 | 1500.00 | 2009-10-08 00:00:00 |
| 3 | 考希克 | 3000.00 | 2009-10-08 00:00:00 |
| 4 | 柴塔利 | 2060.00 | 2008-05-20 00:00:00 |
| 5 | 哈迪克 | NULL | NULL |
| 6 | 科马尔 | NULL | NULL |
| 7 | 莫菲 | NULL | NULL |

正如我们在上表中看到的，只有 Khilan、Kaushik 和 Chaitali 在 `ORDERS` 表中提到的日期进行了购买；因此，记录是匹配的。`CUSTOMERS` 表中的其他客户没有在指定日期进行购买，因此记录返回为 NULL。

## 使用左连接连接多个表

与 `Inner Join` 查询类似，`Left Join` 也会连接多个表，其中第一个表按原样返回，其余表与第一个表中的行匹配。如果记录不匹配，则返回 NULL。

使用 `Left Join` 连接多个表的语法如下 -

```sql
SELECT column1, column2, column3... 
FROM table1
LEFT JOIN table2
ON condition_1
LEFT JOIN table3
ON condition_2
....
....
LEFT JOIN tableN
ON condition_N;
```

### 例子

为了演示多个表的左连接，让我们考虑之前创建的表 `CUSTOMERS` 和 `ORDERS`。除此之外，我们将使用以下查询创建 `EMPLOYEE` 表 -

```sql
CREATE TABLE EMPLOYEE (
   EID INT NOT NULL,
   EMPLOYEE_NAME VARCHAR (30) NOT NULL,
   SALES_MADE DECIMAL (20)
);
```

现在，我们可以使用 `INSERT` 语句将值插入到这个空表中，如下所示 -

```sql
INSERT INTO EMPLOYEE VALUES
(102, 'SARIKA', 4500),
(100, 'ALEKHYA', 3623),
(101, 'REVATHI', 1291),
(103, 'VIVEK', 3426);
```

`EMPLOYEE` 表包含组织中员工的详细信息以及他们的销售额。

| EID | EMPLOYEE_NAME | SALES_MADE |
|-----|---------------|------------|
| 102 | 萨里卡 | 4500 |
| 100 | 阿莱克亚 | 3623 |
| 101 | 瑞瓦蒂 | 1291 |
| 103 | 威威克 | 3426 |

以下查询使用左连接连接 `CUSTOMERS`、`ORDERS` 和 `EMPLOYEE` 表 -

```sql
SELECT CUSTOMERS.ID, CUSTOMERS.NAME, 
ORDERS.DATE, EMPLOYEE.EMPLOYEE_NAME
FROM CUSTOMERS
LEFT JOIN ORDERS
ON CUSTOMERS.ID = ORDERS.CUSTOMER_ID
LEFT JOIN EMPLOYEE
ON ORDERS.OID = EMPLOYEE.EID;
```

通过此查询，我们将显示客户的 ID、姓名以及下订单的日期以及销售该商品的员工的姓名。

### 输出

结果表如下 -

| ID | 姓名 | DATE | EMPLOYEE_NAME |
|----|------|------|---------------|
| 1 | 拉梅什 | NULL | NULL |
| 2 | 基兰 | 2009-11-20 00:00:00 | 瑞瓦蒂 |
| 3 | 考希克 | 2009-10-08 00:00:00 | 阿莱克亚 |
| 3 | 考希克 | 2009-10-08 00:00:00 | 萨里卡 |
| 4 | 柴塔利 | 2008-05-20 00:00:00 | 威威克 |
| 5 | 哈迪克 | NULL | NULL |
| 6 | 科马尔 | NULL | NULL |
| 7 | 莫菲 | NULL | NULL |

从上表可以看出，客户 Kaushik 下了三笔订单，其中两笔由员工 Alekhya 销售，一份由 Sarika 销售。Khilan 和 Chaitali 各下了一份订单，分别由 Revathi 和 Vivek 出售。还将显示这些订单的下达日期。如果未在特定日期下订单，则返回 NULL。

## 带 WHERE 子句的左连接

除了 `ON` 子句之外，还可以对实现 `Left Join` 后获得的结果集应用 `WHERE` 子句。这样做将进一步过滤数据。

### 句法

与 `WHERE` 子句一起使用时`Left Join`的语法如下 -

```sql
SELECT column_name(s)
FROM table1
LEFT JOIN table2
ON table1.column_name = table2.column_name
WHERE condition;
```

### 例子

可以使用 `WHERE` 子句过滤组合数据库表中的记录。考虑前面两个表 `CUSTOMERS` 和 `ORDERS`；并使用 `WHERE` 子句应用一些约束，使用左连接查询连接它们。

```sql
SELECT ID, NAME, DATE, AMOUNT FROM CUSTOMERS
LEFT JOIN ORDERS
ON CUSTOMERS.ID = ORDERS.CUSTOMER_ID
WHERE ORDERS.AMOUNT > 2000.00;
```

### 输出

应用带有左连接的 where 子句后的结果表包含金额值大于 2000.00 的行 -

| ID | 姓名 | DATE | AMOUNT |
|----|------|------|--------|
| 3 | 考希克 | 2009-10-08 00:00:00 | 3000.00 |
| 4 | 柴塔利 | 2008-05-20 00:00:00 | 2060.00 |