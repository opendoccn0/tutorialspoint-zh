# SQL - EXISTS 运算符

---

## SQL EXISTS 运算符

`EXISTS` 运算符用于验证 MySQL 表中是否存在特定记录。使用此运算符时，我们需要使用子查询指定记录（您必须检查其存在性）。

`EXISTS` 运算符用在 `SELECT` 语句的 `WHERE` 子句中，根据另一个表中是否存在相关记录来过滤记录。

* 它是一个逻辑运算符。
* 它返回一个布尔值 `TRUE` 或 `FALSE`。
* 如果子查询至少返回一条记录，则返回 `TRUE`。
* 如果 `EXISTS` 运算符返回 `TRUE`，则将执行外部查询；否则不会。
* 它可用于 `SELECT`、`UPDATE`、`DELETE` 或 `INSERT` 语句。

> `EXISTS` 运算符比其他运算符（例如 `IN`）更高效，因为它只需要确定子查询是否返回任何行，而不是实际返回数据。

在许多现实生活场景中，使用 `EXISTS` 运算符是过滤数据的有效方法，包括根据相关数据是否存在过滤记录、根据相关记录是否存在聚合数据以及优化查询。

### 句法

SQL `EXISTS` 运算符的基本语法如下 -

```
WHERE EXISTS (subquery);
```

其中，使用的子查询是 `SELECT` 语句。如果子查询在其结果集中至少返回一条记录，则 `EXISTS` 运算符的计算结果为 `TRUE`；否则为假。

## EXISTS 运算符与 SELECT 语句

SQL 中的 `SELECT` 语句用于从数据库中的一个或多个表中检索数据。我们可以将 `EXISTS` 运算符与 `SELECT` 语句一起使用来检查是否存在满足特定条件的行。

### 例子

为了更好地理解它，让我们考虑一下 `CUSTOMERS` 表，其中包含客户的个人详细信息，包括姓名、年龄、地址和工资等，如下所示 -

```
CREATE TABLE CUSTOMERS (
   ID INT NOT NULL,
   NAME VARCHAR (20) NOT NULL,
   AGE INT NOT NULL,
   ADDRESS CHAR (25),
   SALARY DECIMAL (18, 2),       
   PRIMARY KEY (ID)
); 
```

现在，使用 `INSERT` 语句将值插入到该表中，如下所示 -

```
INSERT INTO CUSTOMERS VALUES 
(1, 'Ramesh', 32, 'Ahmedabad', 2000.00 ),
(2, 'Khilan', 25, 'Delhi', 1500.00 ),
(3, 'Kaushik', 23, 'Kota', 2000.00 ),
(4, 'Chaitali', 25, 'Mumbai', 6500.00 ),
(5, 'Hardik', 27, 'Bhopal', 8500.00 ),
(6, 'Komal', 22, 'Hyderabad', 4500.00 ),
(7, 'Muffy', 24, 'Indore', 10000.00 );
```

该表将创建如下 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 拉梅什 | 32 | 艾哈迈达巴德 | 2000.00 |
| 2 | 基兰 | 25 | 德里 | 1500.00 |
| 3 | 考希克 | 23 | 科塔 | 2000.00 |
| 4 | 柴塔利 | 25 | 孟买 | 6500.00 |
| 5 | 哈迪克 | 27 | 博帕尔 | 8500.00 |
| 6 | 科马尔 | 22 | 海得拉巴 | 4500.00 |
| 7 | 莫菲 | 24 | 印多尔 | 10000.00 |

让我们使用以下查询创建另一个表 `CARS`，其中包含客户 ID、汽车名称和价格等详细信息 -

```
create table CARS(
   ID INT NOT NULL, 
   NAME VARCHAR(20) NOT NULL, 
   PRICE INT NOT NULL, 
   PRIMARY KEY(ID)
);
```

使用 `INSERT` 语句，让我们将值插入到该表中 -

```
insert INTO CARS VALUES
(2, 'Maruti Swift', 450000),
(4, 'VOLVO', 2250000),
(7, 'Toyota', 2400000);
```

获得的 `CARS` 表如下 -

| ID | 姓名 | 价格 |
| :--- | :--- | :--- |
| 2 | 马鲁蒂斯威夫特 | 450000 |
| 4 | 沃尔沃 | 2250000 |
| 7 | 丰田 | 2400000 |

现在，我们正在检索汽车价格大于 2,000,000 的客户列表 -

```
SELECT * FROM CUSTOMERS WHERE 
EXISTS (
   SELECT PRICE FROM CARS 
   WHERE CARS.ID = CUSTOMERS.ID AND PRICE > 2000000
);
```

### 输出

产生的结果如下 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| :--- | :--- | :--- | :--- | :--- |
| 4 | 柴塔利 | 25 | 孟买 | 6500.00 |
| 7 | 莫菲 | 24 | 印多尔 | 10000.00 |

## 带 UPDATE 语句的 EXISTS 运算符

我们还可以将 SQL `EXISTS` 运算符与 `UPDATE` 语句一起使用。它帮助我们根据另一个表中是否存在匹配行来更新表中的行。

### 例子

假设如果我们想要更改先前创建的 `CUSTOMERS` 和 `CARS` 表中某些客户的名称，则可以使用 `UPDATE` 语句来完成。在这里，我们使用 `EXISTS` 运算符修改 id 等于 `CARS` 表 id 的所有客户的名称“Kushal”，如下所示 -

```
UPDATE CUSTOMERS SET NAME = 'Kushal' 
WHERE EXISTS (
   SELECT NAME FROM CARS WHERE CUSTOMERS.ID = CARS.ID
);
```

### 输出

我们得到以下结果。我们可以观察到 3 行已被修改 -

```
Query OK, 3 rows affected (0.01 sec)
Rows matched: 3  Changed: 3  Warnings: 0
```

### 确认

我们可以通过使用 `SELECT` 语句检索表的内容来验证更改是否反映在表中。以下是显示 `CUSTOMERS` 表中记录的查询 -

```
SELECT * FROM CUSTOMERS;
```

该表显示如下 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 拉梅什 | 32 | 艾哈迈达巴德 | 2000.00 |
| 2 | 库沙尔 | 25 | 德里 | 1500.00 |
| 3 | 考希克 | 23 | 科塔 | 2000.00 |
| 4 | 库沙尔 | 25 | 孟买 | 6500.00 |
| 5 | 哈迪克 | 27 | 博帕尔 | 8500.00 |
| 6 | 科马尔 | 22 | 海得拉巴 | 4500.00 |
| 7 | 库沙尔 | 24 | 印多尔 | 10000.00 |

正如我们在上表中看到的，“Khilan”、“Chaitali”和“Muffy”的名称已更新为“Kushal”。

## 带 DELETE 语句的 EXISTS 运算符

`EXISTS` 运算符还可以与 `DELETE` 语句一起使用，根据子查询返回的行是否存在来删除行。

### 例子

在这里，我们删除 `CUSTOMERS` 表中 id 等于 `CARS` 表中价格等于“2250000”的 id 的行 -

```
DELETE FROM CUSTOMERS WHERE 
EXISTS (
   SELECT * FROM CARS 
   WHERE CARS.ID = CUSTOMERS.ID AND CARS.PRICE = 2250000
);
```

### 输出

我们得到以下结果。我们可以观察到 1 行已被删除 -

```
Query OK, 1 row affected (0.01 sec)
```

### 确认

我们可以使用以下查询纠正 `CUSTOMERS` 表中所做的更改 -

```
SELECT * FROM CUSTOMERS;
```

该表显示如下 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 拉梅什 | 32 | 艾哈迈达巴德 | 2000.00 |
| 2 | 基兰 | 25 | 德里 | 1500.00 |
| 3 | 考希克 | 23 | 科塔 | 2000.00 |
| 5 | 哈迪克 | 27 | 博帕尔 | 8500.00 |
| 6 | 科马尔 | 22 | 海得拉巴 | 4500.00 |
| 7 | 莫菲 | 24 | 印多尔 | 10000.00 |

从上表中可以看出，由于 `CUSTOMERS` 表中 Chaitali 的 id 为“4”，因此名称为“Chaitali”的行已被删除，该 id 等于价格等于“2250000”的 `CARS` 表的 id 。

## NOT 运算符与 EXISTS 运算符

在 SQL 中，`NOT EXISTS` 运算符用于从一个表中选择另一表中不存在的记录。

### 句法

以下是 SQL 中 `NOT EXISTS` 运算符的基本语法 -

```
WHERE NOT EXISTS (subquery);
```

其中，使用的子查询是 `SELECT` 语句。

### 例子

以下查询给出了未购买任何汽车的客户的姓名 -

```
SELECT * FROM CUSTOMERS WHERE NOT 
EXISTS (
   SELECT * FROM CARS WHERE CUSTOMERS.ID = CARS.ID
);
```

### 输出

通过执行上述查询获得以下输出 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 拉梅什 | 32 | 艾哈迈达巴德 | 2000.00 |
| 3 | 考希克 | 23 | 科塔 | 2000.00 |
| 5 | 哈迪克 | 27 | 博帕尔 | 8500.00 |
| 6 | 科马尔 | 22 | 海得拉巴 | 4500.00 |

## SQL EXISTS 运算符的用法

SQL 中的 `EXISTS` 运算符广泛应用于现实场景中，根据另一个表中是否存在相关数据来过滤记录。一些常见的用例包括 -

* **检查多对多关系中的记录是否存在** - `EXISTS` 运算符可用于检查多对多关系的连接表中是否存在记录，例如，查找购买了某商品的所有客户特定产品。
* **根据相关记录的存在情况过滤记录** - `EXISTS` 运算符可用于根据另一个表中相关记录的存在情况来过滤记录。例如，查找具有关联订单详细信息的所有订单。
* **根据相关记录的存在聚合数据** - `EXISTS` 运算符可用于根据相关记录的存在聚合数据。例如，查找已下订单的客户数量。
* **优化查询** - `EXISTS` 运算符可用于通过仅返回必要的数据来优化查询。例如，在不使用自联接的情况下查找每个客户的第一个订单。

这些只是 `EXISTS` 运算符如何在现实场景中使用的几个示例。具体用例将取决于数据和查询的要求。