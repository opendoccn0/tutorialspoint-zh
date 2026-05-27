# SQL - 使用序列

**SQL 中的序列**是生成唯一整数值序列的数据库对象。它们经常在数据库中使用，因为许多应用程序要求表中的每一行必须包含唯一的值，并且序列提供了生成它们的简单方法。

序列是许多 SQL 数据库管理系统的一项功能，例如 Oracle、PostgreSQL、SQL Server 和 IBM DB2。

> MySQL 不支持使用 `CREATE SEQUENCE` 语句为表行或列创建序列。相反，我们可以使用 `AUTO_INCREMENT` 属性。

## MySQL 中的序列

在 MySQL 中，我们使用 `AUTO_INCREMENT` 属性为列生成唯一的整数值（序列）。默认情况下，序列从初始值 1 开始，并为每个新行递增 1。

### 句法

以下是 MySQL 中 `AUTO_INCREMENT` 属性的语法 -

```
CREATE TABLE table_name (
	column1 datatype AUTO_INCREMENT,
	column2 datatype,
	column3 datatype,
	...
	columnN datatype
);
```

### 例子

在以下示例中，我们将创建一个名为 `CUSTOMERS` 的表。除此之外，我们还在表的 `ID` 列上定义 `AUTO_INCREMENT`。

```
CREATE TABLE CUSTOMERS (
   ID INT AUTO_INCREMENT,
   NAME VARCHAR (20) NOT NULL,
   AGE INT NOT NULL,
   ADDRESS CHAR (25),
   SALARY DECIMAL (18, 2),
   PRIMARY KEY (ID)
);
```

在这里，我们将一些记录添加到上面创建的表中 -

```
INSERT INTO CUSTOMERS VALUES 
(NULL, 'Ramesh', 32, 'Ahmedabad', 2000.00),
(NULL, 'Khilan', 25, 'Delhi', 1500.00),
(NULL, 'Kaushik', 23, 'Kota', 2000.00),
(NULL, 'Chaitali', 25, 'Mumbai', 6500.00),
(NULL, 'Hardik', 27, 'Bhopal', 8500.00),
(NULL, 'Komal', 22, 'Hyderabad', 4500.00),
(NULL, 'Muffy', 24, 'Indore', 10000.00);
```

该表将创建如下 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| --- | --- | --- | --- | --- |
| 1 | 拉梅什 | 32 | 艾哈迈达巴德 | 2000.00 |
| 2 | 基兰 | 25 | 德里 | 1500.00 |
| 3 | 考希克 | 23 | 科塔 | 2000.00 |
| 4 | 柴塔利 | 25 | 孟买 | 6500.00 |
| 5 | 哈迪克 | 27 | 博帕尔 | 8500.00 |
| 6 | 科马尔 | 22 | 海得拉巴 | 4500.00 |
| 7 | 莫菲 | 24 | 印多尔 | 10000.00 |

正如我们在上表中看到的，`ID` 列中的值是自动递增的。

## 在 MySQL 中以特定值启动序列

默认情况下，MySQL 序列从 1 开始。要以不同的值开始序列，我们将 `AUTO_INCREMENT` 与 `ALTER` 语句结合使用。

### 句法

以下是用不同值启动序列的语法 -

```
ALTER TABLE table_name AUTO_INCREMENT = value;
```

在下面的查询中，我们创建一个名为 `BUYERS` 的表，并在 `ID` 列上定义了 `AUTO_INCREMENT`。

```
CREATE TABLE BUYERS (
   ID INT AUTO_INCREMENT,
   NAME VARCHAR(20) NOT NULL,
   AGE INT NOT NULL,
   ADDRESS CHAR (25),
   SALARY DECIMAL (18, 2),
   PRIMARY KEY (ID)
);
```

在这里，我们使用 `ALTER` 语句使序列从 100 开始，如下所示 -

```
ALTER TABLE BUYERS AUTO_INCREMENT=100;
```

现在，我们使用 `INSERT INTO` 语句将记录添加到 `BUYERS` 表中 -

```
INSERT INTO BUYERS VALUES 
('Ramesh', 32, 'Ahmedabad', 2000.00),
('Khilan', 25, 'Delhi', 1500.00),
('Kaushik', 23, 'Kota', 2000.00),
('Chaitali', 25, 'Mumbai', 6500.00),
('Hardik', 27, 'Bhopal', 8500.00),
('Komal', 22, 'Hyderabad', 4500.00),
('Muffy', 24, 'Indore', 10000.00);
```

该表将创建为 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| --- | --- | --- | --- | --- |
| 100 | 拉梅什 | 32 | 艾哈迈达巴德 | 2000.00 |
| 101 | 基兰 | 25 | 德里 | 1500.00 |
| 102 | 考希克 | 23 | 科塔 | 2000.00 |
| 103 | 柴塔利 | 25 | 孟买 | 6500.00 |
| 104 | 哈迪克 | 27 | 博帕尔 | 8500.00 |
| 105 | 科马尔 | 22 | 海得拉巴 | 4500.00 |
| 106 | 莫菲 | 24 | 印多尔 | 10000.00 |

如上表所示，`ID` 列中的值以 100 而不是 1 开头。

## SQL Server 中的序列

在 SQL Server 中，可以使用 `CREATE SEQUENCE` 语句创建序列。该语句指定序列的名称、起始值、增量以及序列的其他属性。

### 句法

以下是在 SQL 中创建序列的语法 -

```
CREATE SEQUENCE Sequence_Name
START WITH Initial_Value
INCREMENT BY Increment_Value
MINVALUE Minimum_Value
MAXVALUE Maximum_Value
CYCLE|NOCYCLE;
```

这里，

*   `Sequence_Name` - 这指定序列的名称。
*   `Initial_Value` - 这指定序列应开始的起始值。
*   `Increment_Value` - 这指定序列将自行递增的值。这可以是正值，也可以是负值。
*   `Maximum_Value` - 这指定序列的最小值。
*   `Maximum_Value` - 这指定序列的最大值。
*   `Cycle` - 当序列达到其 `Maximum_Value` 时，它会从头开始。
*   `Nocycle` - 如果序列超过 `Maximum_Value`，将引发异常。

### 例子

首先，让我们使用以下查询创建一个名为 `CUSTOMERS` 的表 -

```
CREATE TABLE CUSTOMERS (
   ID INT,
   NAME VARCHAR (20) NOT NULL,
   AGE INT NOT NULL,
   ADDRESS CHAR (25),
   SALARY DECIMAL (18, 2),
);
```

我们使用 `INSERT INTO` 语句在上面创建的表中插入一些记录，如下面的查询所示 -

```
INSERT INTO CUSTOMERS VALUES 
(NULL, 'Ramesh', 32, 'Ahmedabad', 2000.00),
(NULL, 'Khilan', 25, 'Delhi', 1500.00),
(NULL, 'Kaushik', 23, 'Kota', 2000.00),
(NULL, 'Chaitali', 25, 'Mumbai', 6500.00),
(NULL, 'Hardik', 27, 'Bhopal', 8500.00),
(NULL, 'Komal', 22, 'Hyderabad', 4500.00),
(NULL, 'Muffy', 24, 'Indore', 10000.00 );
```

该表已在 SQL 数据库中成功创建。

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| --- | --- | --- | --- | --- |
| 无效的 | 拉梅什 | 32 | 艾哈迈达巴德 | 2000.00 |
| 无效的 | 基兰 | 25 | 德里 | 1500.00 |
| 无效的 | 考希克 | 23 | 科塔 | 2000.00 |
| 无效的 | 柴塔利 | 25 | 孟买 | 6500.00 |
| 无效的 | 哈迪克 | 27 | 博帕尔 | 8500.00 |
| 无效的 | 科马尔 | 22 | 海得拉巴 | 4500.00 |
| 无效的 | 莫菲 | 24 | 印多尔 | 10000.00 |

现在，使用以下查询创建一个序列 -

```
CREATE SEQUENCE My_Sequence AS INT
START WITH 1
INCREMENT BY 1
MINVALUE 1
MAXVALUE 7
CYCLE;
```

在上面的查询中，序列名为 `My_Sequence`，它从值 1 开始，每次生成值时加 1。该序列的最大值为 7，当达到最大值时循环回到起始值。

创建序列后，它可用于生成唯一的整数值。现在，让我们使用以下查询更新 `CUSTOMERS` 表的 `ID` 列中的数据-

```
UPDATE CUSTOMERS SET ID = NEXT VALUE FOR my_Sequence;
```

### 输出

当您执行上述查询时，获得的输出如下 -

```
(7 rows affected)
```

### 确认

让我们使用以下查询验证表的 `ID` 列中的序列是否已更新 -

```
SELECT * FROM CUSTOMERS;
```

该表将显示为 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| --- | --- | --- | --- | --- |
| 1 | 拉梅什 | 32 | 艾哈迈达巴德 | 2000.00 |
| 2 | 基兰 | 25 | 德里 | 1500.00 |
| 3 | 考希克 | 23 | 科塔 | 2000.00 |
| 4 | 柴塔利 | 25 | 孟买 | 6500.00 |
| 5 | 哈迪克 | 27 | 博帕尔 | 8500.00 |
| 6 | 科马尔 | 22 | 海得拉巴 | 4500.00 |
| 7 | 莫菲 | 24 | 印多尔 | 10000.00 |