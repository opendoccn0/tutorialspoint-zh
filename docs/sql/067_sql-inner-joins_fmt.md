# SQL-内连接

SQL `Join`子句用于根据公共字段/列组合数据库中的多个相关表。

连接有两种主要类型：内连接和外连接。其他连接，如左连接、右连接、全连接等，只是这两种主要连接的子类型。在本教程中，我们将仅了解内连接。

## SQL 内连接

SQL内连接是一种联接类型，它通过检索两个表（在公共列中）具有匹配值的记录来组合多个表。

它将第一个表的每一行与第二个表的每一行进行比较，以找到满足连接谓词的所有行对。当满足连接谓词时，两个表中的列值将合并到一个新表中。

![内部联接](img/693f9ddf1d655927d11975d4093a3a02.png)

> 内连接也称为等连接。这是默认的连接；即，即使使用`Join`关键字而不是`InnerJoin`，表也会使用公共列的匹配记录进行连接。

### 解释

让我们看一个示例场景以更好地理解。

假设我们将一家公司的员工信息分为两个表，即`EmpDetails`和`MaritalStatus`。在哪里，
- `EmpDetails`表保存员工ID、姓名和薪水等详细信息。
- `MaritalStatus`表包含员工ID、年龄和婚姻状况的详细信息。

![内部联接](img/f58641d95081bdc8ad9f819e6fa85975.png)

当我们基于连接谓词`EmpDetails.EmpID = MaritalStatus.EmpID`对这两个表执行`Inner Join`操作时，结果记录包含以下信息：匹配记录的`ID`、`NAME`、`SALARY`、`AGE`和`MARITAL_STATUS`。

### 句法

以下是SQL内连接的基本语法 -

```sql
SELECT column_name(s)
FROM table1
INNER JOIN table2
ON table1.column_name = table2.column_name;
```

### 例子

假设我们创建了一个名为`CUSTOMERS`的表，其中包含客户的个人详细信息，包括姓名、年龄、地址和工资等，使用以下查询 -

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

现在使用`INSERT`语句将值插入到该表中，如下所示 -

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
| :-- | :--- | :--- | :--- | :--- |
| 1 | 拉梅什 | 32 | 艾哈迈达巴德 | 2000.00 |
| 2 | 基兰 | 25 | 德里 | 1500.00 |
| 3 | 考希克 | 23 | 科塔 | 2000.00 |
| 4 | 柴塔利 | 25 | 孟买 | 6500.00 |
| 5 | 哈迪克 | 27 | 博帕尔 | 8500.00 |
| 6 | 科马尔 | 22 | 海得拉巴 | 4500.00 |
| 7 | 莫菲 | 24 | 印多尔 | 10000.00 |

让我们创建另一个表`ORDERS`，其中包含订单的详细信息以及订单的日期。

```sql
CREATE TABLE ORDERS (
   OID INT NOT NULL,
   DATE VARCHAR (20) NOT NULL,
   CUSTOMER_ID INT NOT NULL,
   AMOUNT DECIMAL (18, 2)
);
```

使用`INSERT`语句，将值插入到该表中，如下所示 -

```sql
INSERT INTO ORDERS VALUES
(102, '2009-10-08 00:00:00', 3, 3000.00),
(100, '2009-10-08 00:00:00', 3, 1500.00),
(101, '2009-11-20 00:00:00', 2, 1560.00),
(103, '2008-05-20 00:00:00', 4, 2060.00);
```

该表显示如下 -

| OID | 日期 | 客户ID | 数量 |
| :-- | :--- | :----- | :--- |
| 102 | 2009-10-08 00:00:00 | 3 | 3000.00 |
| 100 | 2009-10-08 00:00:00 | 3 | 1500.00 |
| 101 | 2009-11-20 00:00:00 | 2 | 1560.00 |
| 103 | 2008-05-20 00:00:00 | 4 | 2060.00 |

现在让我们使用内连接查询组合这两个表，如下所示 -

```sql
SELECT ID, NAME, AMOUNT, DATE
FROM CUSTOMERS
INNER JOIN ORDERS
ON CUSTOMERS.ID = ORDERS.CUSTOMER_ID;
```

### 输出

该查询的结果如下 -

| ID | 姓名 | 数量 | 日期 |
| :-- | :--- | :--- | :--- |
| 3 | 考希克 | 3000.00 | 2009-10-08 00:00:00 |
| 3 | 考希克 | 1500.00 | 2009-10-08 00:00:00 |
| 2 | 基兰 | 1560.00 | 2009-11-20 00:00:00 |
| 4 | 柴塔利 | 2060.00 | 2008-05-20 00:00:00 |

## 使用内连接连接多个表

到目前为止，我们只学习了如何使用`Inner Join`连接两个表。但是，我们还可以使用内连接，通过指定条件（要联接这些表的条件）来联接尽可能多的表。

### 句法

以下是使用`Inner Join`连接两个以上表的语法 -

```sql
SELECT column1, column2, column3...
FROM table1
INNER JOIN table2
ON condition_1
INNER JOIN table3
ON condition_2
....
....
INNER JOIN tableN
ON condition_N;
```

请注意，即使在这种情况下，在一个条件下也只能将两个表连接在一起。此过程按顺序完成，直到合并所有表。

### 例子

让我们利用之前的表`CUSTOMERS`和`ORDERS`以及新表`EMPLOYEE`。我们将使用下面的查询创建`EMPLOYEE`表 -

```sql
CREATE TABLE EMPLOYEE (
   EID INT NOT NULL,
   EMPLOYEE_NAME VARCHAR (30) NOT NULL,
   SALES_MADE DECIMAL (20)
);
```

现在，我们可以使用`INSERT`语句将值插入到这个空表中，如下所示 -

```sql
INSERT INTO EMPLOYEE VALUES
(102, 'SARIKA', 4500),
(100, 'ALEKHYA', 3623),
(101, 'REVATHI', 1291),
(103, 'VIVEK', 3426);
```

`EMPLOYEE`表的详细信息如下所示。

| EID | 员工姓名 | 已销售 |
| :-- | :------- | :----- |
| 102 | 萨里卡 | 4500 |
| 100 | 阿莱克亚 | 3623 |
| 101 | 瑞瓦蒂 | 1291 |
| 103 | 威威克 | 3426 |

使用以下查询，我们可以组合三个表`CUSTOMERS`、`ORDERS`和`EMPLOYEE`。

```sql
SELECT OID, DATE, AMOUNT, EMPLOYEE_NAME FROM CUSTOMERS
INNER JOIN ORDERS
ON CUSTOMERS.ID = ORDERS.CUSTOMER_ID
INNER JOIN EMPLOYEE
ON ORDERS.OID = EMPLOYEE.EID;
```

### 输出

上面内连接查询的结果如下所示：

| OID | 日期 | 数量 | 员工姓名 |
| :-- | :--- | :--- | :------- |
| 102 | 2009-10-08 00:00:00 | 3000.00 | 萨里卡 |
| 100 | 2009-10-08 00:00:00 | 1500.00 | 阿莱克亚 |
| 101 | 2009-11-20 00:00:00 | 1560.00 | 瑞瓦蒂 |
| 103 | 2008-05-20 00:00:00 | 2060.00 | 威威克 |

## 带有 WHERE 子句的内连接

SQL中的子句的目的是在使用SQL查询检索数据时应用约束。SQL使用各种子句来约束数据；例如`WHERE`子句、`GROUP BY`子句、`ORDER BY`子句、`UNION`子句等。

`WHERE`子句用于过滤表中的数据。该子句指定一个条件，仅检索满足该条件的记录。

`Inner Join`使用`WHERE`子句对要检索的数据应用更多约束。例如，在检索某个组织的员工记录时，如果我们只想查看月收入超过25000的员工的数据，则需要指定`WHERE`条件（`SALARY > 25000`）来只检索这些员工记录。

### 句法

与`WHERE`子句一起使用时的`Inner Join`语法如下 -

```sql
SELECT column_name(s)
FROM table1
INNER JOIN table2
ON table1.column_name = table2.column_name
WHERE condition;
```

### 例子

在此示例中，我们使用内连接查询连接表`CUSTOMERS`和`ORDERS`，并使用`WHERE`子句对结果应用一些约束。

在这里，我们从`CUSTOMERS`表中检索`ID`和`NAME`，从`ORDERS`表中检索`DATE`和`AMOUNT`，其中支付的金额高于2000。

```sql
SELECT ID, NAME, DATE, AMOUNT FROM CUSTOMERS
INNER JOIN ORDERS
ON CUSTOMERS.ID = ORDERS.CUSTOMER_ID
WHERE ORDERS.AMOUNT > 2000.00;
```

### 输出

应用带有内连接的`WHERE`子句后的结果表包含`AMOUNT`值大于2000.00的行 -

| ID | 姓名 | 日期 | 数量 |
| :-- | :--- | :--- | :--- |
| 3 | 考希克 | 2009-10-08 00:00:00 | 3000.00 |
| 4 | 柴塔利 | 2008-05-20 00:00:00 | 2060.00 |