# SQL-交叉连接

## SQL 交叉连接

`SQL 交叉联接`是一种基本类型的内部联接，用于检索两个单独表的笛卡尔积（或叉积）。这意味着，此连接将把第一个表的每一行与第二个表的每一行组合起来（即排列）。

> 笛卡尔积或叉积是两个集合相乘得到的结果。这是通过将两个集合中所有可能的对相乘来完成的。

下面的示例图以简单的方式说明了交叉连接。

![交叉连接](img/aac4ac56a0047f34952c38771a307c60.png)

正如您所看到的，我们考虑了两个表列：发型和发型。每列都包含一些需要匹配的记录。因此，使用交叉联接，我们将“Hair Style”列中的每条记录与“Hair Type”列中的所有记录组合起来。获得的结果表被视为笛卡尔积或连接表。

### 句法

以下是 SQL 中交叉连接查询的基本语法 -

```
SELECT column_name(s)
FROM table1
CROSS JOIN table2;
```

### 例子

假设我们创建了一个名为 `CUSTOMERS` 的表，其中包含客户的个人详细信息，包括姓名、年龄、地址和工资等，使用以下查询 -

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
(2, 'Khilan', 25, 'Delhi', 1500.00 );
```

该表将创建为 -

| `ID` | `NAME` | `AGE` | `ADDRESS` | `SALARY` |
| --- | --- | --- | --- | --- |
| 1 | 拉梅什 | 32 | 艾哈迈达巴德 | 2000.00 |
| 2 | 基兰 | 25 | 德里 | 1500.00 |

让我们创建另一个表 `ORDERS`，其中包含订单的详细信息以及订单的日期。

```
CREATE TABLE ORDERS (
   OID INT NOT NULL,
   DATE VARCHAR (20) NOT NULL,
   CUSTOMER_ID INT NOT NULL,
   AMOUNT DECIMAL (18, 2)
);
```

使用 `INSERT` 语句，将值插入到该表中，如下所示 -

```
INSERT INTO ORDERS VALUES 
(100, '2009-10-08 00:00:00', 3, 1500.00),
(101, '2009-11-20 00:00:00', 2, 1560.00);
```

该表显示如下 -

| `OID` | `DATE` | `CUSTOMER_ID` | `AMOUNT` |
| --- | --- | --- | --- |
| 100 | 2009-10-08 00:00:00 | 3 | 1500.00 |
| 101 | 2009-11-20 00:00:00 | 2 | 1560.00 |

现在，如果我们对上面给出的这两个表执行以下`交叉联接查询`，则交叉联接将 `CUSTOMERS` 表中的每一行与 `ORDERS` 表中的每一行组合起来。

```
SELECT  ID, NAME, AMOUNT, DATE
FROM CUSTOMERS
CROSS JOIN ORDERS;
```

### 输出

结果表如下 -

| `ID` | `NAME` | `AMOUNT` | `DATE` |
| --- | --- | --- | --- |
| 2 | 基兰 | 1500.00 | 2009-10-08 00:00:00 |
| 1 | 拉梅什 | 1560 | 2009-11-20 00:00:00 |
| 2 | 基兰 | 1560 | 2009-11-20 00:00:00 |
| 1 | 拉梅什 | 1500.00 | 2009-10-08 00:00:00 |

## 使用交叉连接连接多个表

我们还可以使用交叉连接来连接两个以上的表。在这种情况下，将显示多路排列，并且结果表预计将包含比单个表更多的记录。

### 句法

以下是在 SQL 中使用交叉联接来联接多个表的语法 -

```
SELECT column_name(s)
FROM table1
CROSS JOIN table2
CROSS JOIN table3
CROSS JOIN table4
....
....
....
CROSS JOIN tableN;
```

### 例子

假设我们使用以下查询创建了另一个名为 `ORDER_RANGE` 的表 -

```
CREATE TABLE ORDER_RANGE (
   SNO INT NOT NULL,
   ORDER_RANGE VARCHAR (20) NOT NULL
);
```

现在，我们可以使用 `INSERT` 语句将值插入到这个空表中，如下所示 -

```
INSERT INTO ORDER_RANGE VALUES
(1, '1-100'),
(2, '100-200'),
(3, '200-300');
```

`ORDER_RANGE` 表创建如下 -

| `SNO` | `ORDER_RANGE` |
| --- | --- |
| 1 | 1-100 |
| 2 | 100-200 |
| 3 | 200-300 |

以下查询使用交叉连接组合了三个表 `CUSTOMERS`、`ORDERS` 和 `ORDER_RANGE` -

```
SELECT ID, NAME, AMOUNT, DATE, ORDER_RANGE
FROM CUSTOMERS
CROSS JOIN ORDERS
CROSS JOIN ORDER_RANGE;
```

### 输出

结果表如下 -

| `ID` | `NAME` | `AMOUNT` | `DATE` | `ORDER_RANGE` |
| --- | --- | --- | --- | --- |
| 2 | 基兰 | 1560 | 2009-11-20 00:00:00 | 1-100 |
| 1 | 拉梅什 | 1560 | 2009-11-20 00:00:00 | 1-100 |
| 2 | 基兰 | 1500.00 | 2009-10-08 00:00:00 | 1-100 |
| 1 | 拉梅什 | 1500.00 | 2009-10-08 00:00:00 | 1-100 |
| 2 | 基兰 | 1560 | 2009-11-20 00:00:00 | 100-200 |
| 1 | 拉梅什 | 1560 | 2009-11-20 00:00:00 | 100-200 |
| 2 | 基兰 | 1500.00 | 2009-10-08 00:00:00 | 100-200 |
| 1 | 拉梅什 | 1500.00 | 2009-10-08 00:00:00 | 100-200 |
| 2 | 基兰 | 1560 | 2009-11-20 00:00:00 | 200-300 |
| 1 | 拉梅什 | 1560 | 2009-11-20 00:00:00 | 200-300 |
| 2 | 基兰 | 1500.00 | 2009-10-08 00:00:00 | 200-300 |
| 1 | 拉梅什 | 1500.00 | 2009-10-08 00:00:00 | 200-300 |