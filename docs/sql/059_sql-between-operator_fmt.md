# SQL - BETWEEN 运算符

* * *

## SQL BETWEEN 运算符

`BETWEEN`运算符是 SQL 中的逻辑运算符，用于检索指定范围内的数据。检索到的值可以是整数、字符或日期。

您可以使用`BETWEEN`运算符来替换“大于等于 AND 小于等于”条件的组合。

让我们通过使用下面的示例表更好地理解它 -

![之间](img/b05ed0ecbff2815c0002b4c2d3d49135.png)

假设我们要列出上表中年龄在 20 岁到 30 岁之间的姓名。因此，我们将得到“Varma(21)”、“Nikhil(25)”和“Bhargav(29)”作为结果。

### 句法

以下是 SQL 中`BETWEEN`运算符的语法 -

```sql
SELECT column_name1, column_name2, column_name3,....column_nameN
FROM table_name
WHERE column_name BETWEEN value1 AND value2;
```

这里，

* `value1`是范围的起始值。
* `value2`是范围的结束值（含）。

### 例子

首先，让我们使用以下查询创建一个名为`CUSTOMERS`的表 -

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

创建表后，让我们使用以下`INSERT`查询将一些值插入表中 -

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

创建的表如下 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| 1 | 拉梅什 | 32 | 艾哈迈达巴德 | 2000.00 |
| 2 | 基兰 | 25 | 德里 | 1500.00 |
| 3 | 考希克 | 23 | 科塔 | 2000.00 |
| 4 | 柴塔利 | 25 | 孟买 | 6500.00 |
| 5 | 哈迪克 | 27 | 博帕尔 | 8500.00 |
| 6 | 科马尔 | 22 | 海得拉巴 | 4500.00 |
| 7 | 莫菲 | 24 | 印多尔 | 10000.00 |

现在，我们使用`BETWEEN`运算符来检索年龄（数字数据）在 20 到 25 之间的客户的详细信息 -

```sql
SELECT * FROM CUSTOMERS WHERE AGE BETWEEN 20 AND 25;  
```

### 输出

当我们执行上述查询时，获得的输出如下 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| 2 | 基兰 | 25 | 德里 | 1500.00 |
| 3 | 考希克 | 23 | 科塔 | 2000.00 |
| 4 | 柴塔利 | 25 | 孟买 | 6500.00 |
| 6 | 科马尔 | 22 | 海得拉巴 | 4500.00 |
| 7 | 莫菲 | 24 | 印多尔 | 10000.00 |

### 例子

在这里，我们将`BETWEEN`运算符与`字符`一起使用。让我们使用以下查询检索名称以字母“A”和“L”之间开头的客户的详细信息 -

```sql
SELECT * FROM CUSTOMERS WHERE NAME BETWEEN 'A' AND 'L';  
```

### 输出

以下是上述查询的输出 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| 2 | 基兰 | 25 | 德里 | 1500.00 |
| 3 | 考希克 | 23 | 科塔 | 2000.00 |
| 4 | 柴塔利 | 25 | 孟买 | 6500.00 |
| 5 | 哈迪克 | 27 | 博帕尔 | 8500.00 |
| 6 | 科马尔 | 22 | 海得拉巴 | 4500.00 |

## `BETWEEN` 运算符与 `IN` 运算符

在 SQL 中，我们可以将`BETWEEN`运算符与`IN`运算符结合起来，以选择指定范围内且与`IN`子句列表中指定的值匹配的值。

### 例子

在下面的查询中，我们检索工资在 4000 到 10000 之间的所有客户的详细信息。此外，我们仅使用 SQL 中的`IN`运算符检索居住在海得拉巴和博帕尔的客户 -

```sql
SELECT * FROM CUSTOMERS
WHERE SALARY BETWEEN 4000 AND 10000
  AND ADDRESS IN ('Hyderabad', 'Bhopal');
```

### 输出

执行上述查询时，输出显示如下 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| 5 | 哈迪克 | 27 | 博帕尔 | 8500.00 |
| 6 | 科马尔 | 22 | 海得拉巴 | 4500.00 |

## `BETWEEN` 运算符与 `UPDATE` 语句

我们还可以将`BETWEEN`运算符与`UPDATE`语句一起使用来更新指定范围内的值。`UPDATE`语句用于修改数据库表中的现有数据。

### 例子

让我们使用以下查询更新年龄在 25 到 30 岁之间的客户的工资 -

```sql
UPDATE CUSTOMERS SET SALARY = 10000 WHERE AGE BETWEEN 25 AND 30;
```

### 输出

上述查询的输出如下所示 -

```
Query OK, 3 rows affected (0.02 sec)
Rows matched: 3  Changed: 3  Warnings: 0
```

### 确认

让我们使用以下查询验证工资是否更新 -

```sql
SELECT * FROM CUSTOMERS;  
```

上述查询的表格如下所示 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| 1 | 拉梅什 | 32 | 艾哈迈达巴德 | 2000.00 |
| 2 | 基兰 | 25 | 德里 | 10000.00 |
| 3 | 考希克 | 23 | 科塔 | 2000.00 |
| 4 | 柴塔利 | 25 | 孟买 | 10000.00 |
| 5 | 哈迪克 | 27 | 博帕尔 | 10000.00 |
| 6 | 科马尔 | 22 | 海得拉巴 | 4500.00 |
| 7 | 莫菲 | 24 | 印多尔 | 10000.00 |

## `BETWEEN` 运算符与 `DELETE` 语句

我们还可以将`BETWEEN`运算符与`DELETE`语句一起使用来删除指定范围内的行。

### 例子

现在，让我们使用`DELETE`语句删除年龄在 20 到 24 岁之间的客户 -

```sql
DELETE FROM CUSTOMERS WHERE AGE BETWEEN 20 AND 24;  
```

### 输出

如果我们编译并运行上面的查询，结果将如下所示 -

```
Query OK, 3 rows affected (0.02 sec)
```

### 确认

让我们使用以下查询验证具有指定年龄值的记录是否被删除 -

```sql
SELECT * FROM CUSTOMERS;
```

上述查询生成的表格如下 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| 1 | 拉梅什 | 32 | 艾哈迈达巴德 | 2000.00 |
| 2 | 基兰 | 25 | 德里 | 1500.00 |
| 4 | 柴塔利 | 25 | 孟买 | 6500.00 |
| 5 | 哈迪克 | 27 | 博帕尔 | 8500.00 |

## 不在运算符之间

SQL 中的`NOT BETWEEN`运算符与`BETWEEN`运算符的工作原理完全相反。这用于检索不在指定范围内的数据。

让我们通过使用下面的示例表更好地理解 -

![之间](img/dea8e8e8e4fc85654168ec52b69a5378.png)

假设我们要列出上表中年龄不在 20 到 30 岁之间的学生。因此，我们将得到“Prudhvi(45) 和 Ganesh(33)”作为结果。

### 句法

以下是 SQL 中`NOT BETWEEN`运算符的语法 -

```sql
SELECT column_name1, column_name2, column_name3,......column_nameN
FROM table_name
WHERE column_name NOT BETWEEN value1 AND value2;
```

### 例子

考虑之前创建的`CUSTOMERS`表，让我们使用以下查询检索年龄不大于或等于 25 且小于或等于 30（数字数据）的客户的详细信息 -

```sql
SELECT * FROM CUSTOMERS WHERE AGE NOT BETWEEN 25 AND 30;
```

### 输出

当我们执行上述查询时，获得的输出如下 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| 1 | 拉梅什 | 32 | 艾哈迈达巴德 | 2000.00 |
| 3 | 考希克 | 23 | 科塔 | 2000.00 |
| 6 | 科马尔 | 22 | 海得拉巴 | 4500.00 |
| 7 | 莫菲 | 24 | 印多尔 | 10000.00 |

## `NOT BETWEEN` 与 `IN` 运算符之间

我们可以将`NOT BETWEEN`运算符与`IN`运算符结合使用来选择范围之外且与指定值列表不匹配的值。

### 例子

在下面的查询中，我们选择工资不在 1000 到 5000 之间的客户。此外；我们不会使用 SQL 中的`IN`运算符检索居住在博帕尔的客户 -

```sql
SELECT * FROM CUSTOMERS 
WHERE SALARY NOT BETWEEN 1000 AND 5000 
  AND ADDRESS NOT IN ('Bhopal');
```

### 输出

执行上述查询时，输出显示如下 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| 4 | 柴塔利 | 25 | 孟买 | 6500.00 |
| 7 | 莫菲 | 24 | 印多尔 | 10000.00 |