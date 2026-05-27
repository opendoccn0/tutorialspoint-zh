# SQL - 空函数

* * *

SQL `NULL`函数用于对存储在数据库表中的`NULL`值执行操作。

当数据不存在或所需信息不可用时，`NULL`值充当数据库中的占位符。它是一个不与任何特定数据类型关联的灵活值，可以在各种数据类型的列中使用，包括`string`、`int`、`varchar`等。

以下是`NULL`值的各种特征 -
* `NULL`值不同于零值或包含空格的字段。具有`NULL`值的记录是在记录创建过程中留空或未指定的记录。
* `NULL`值帮助我们消除数据中的歧义。因此，在整个列中保持统一的数据类型。

## SQL NULL 函数

为了处理数据库表中的这些`NULL`值，SQL提供了各种`NULL`函数。它们列出如下 -
* `ISNULL()`
* `COALESCE()`
* `NULLIF()`
* `IFNULL()`

### `ISNULL()` 函数

SQL `ISNULL()`函数根据表达式是否为空返回0和1。如果表达式为`null`，则该函数返回1；否则，返回0。

#### 语法

`ISNULL()`函数的语法如下-

```sql
ISNULL(column_name)
```

#### 示例

首先，让我们创建一个名为`CUSTOMERS`的表，其中包含客户的个人详细信息，包括姓名、年龄、地址和工资等，使用以下查询 -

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

现在，使用`INSERT INTO`语句将记录插入到该表中，如下所示 -

```sql
INSERT INTO CUSTOMERS VALUES 
(1, 'Ramesh', 32, 'Ahmedabad', 2000.00 ),
(2, 'Khilan', 25, 'Delhi', 1500.00 ),
(3, 'Kaushik', 23, 'Kota', NULL ),
(4, 'Chaitali', 25, 'Mumbai', 6500.00 ),
(5, 'Hardik', 27, 'Bhopal', 8500.00 ),
(6, 'Komal', 22, 'Hyderabad', NULL ),
(7, 'Indore', 24, 'Indore', 10000.00 );
```

该表将创建为 -
| ID | 姓名 | 年龄 | 地址 | 薪水 |
| 1 | 拉梅什 | 32 | 艾哈迈达巴德 | 2000.00 |
| 2 | 基兰 | 25 | 德里 | 1500.00 |
| 3 | 考希克 | 23 | 科塔 | NULL |
| 4 | 柴塔利 | 25 | 孟买 | 6500.00 |
| 5 | 哈迪克 | 27 | 博帕尔 | 8500.00 |
| 6 | 科马尔 | 22 | 海得拉巴 | NULL |
| 7 | 印多尔 | 24 | 印多尔 | 10000.00 |

以下是检查`SALARY`是否为`NULL`的查询 -

```sql
SELECT SALARY, ISNULL(SALARY) AS Null_value FROM CUSTOMERS;
```

#### 输出

执行上述查询时，我们得到“SALARY”列和`Null_value`。如果`SALARY`为`NULL`，则它们的空值为1；否则为0。 -
| 薪水 | 空值 |
| 2000.00 | 0 |
| 1500.00 | 0 |
| NULL | 1 |
| 6500.00 | 0 |
| 8500.00 | 0 |
| NULL | 1 |
| 10000.00 | 0 |

### `COALESCE()` 函数

SQL `COALESCE()`函数返回其参数中第一个出现的`NON-NULL`表达式。如果所有表达式均为`NULL`，则`COALESCE()`函数将返回`NULL`。

> 在`COALESCE()`函数中，首先计算整数，然后是整数，后跟字符表达式始终生成整数作为输出。

#### 语法

`COALESCE()`函数的语法如下-

```sql
COALESCE(expression_1, expression_2, expression_n);
```

#### 示例

在下面的查询中，我们返回第一个出现的非空值 -

```sql
SELECT COALESCE (NULL, 'welcome', 'tutorialspoint') AS Result;
```

#### 输出

执行上述查询时，我们得到“welcome”结果，因为它是第一个非空值 -
| 结果 |
| welcome |

#### 示例

在以下查询中，我们对`CUSTOMERS`表的`SALARY`和`AGE`列使用`COALESCE()`函数。从这两列计算的第一个非空值显示在名为“结果”的另一列中。

```sql
SELECT NAME, SALARY, AGE, COALESCE(SALARY, AGE) AS Result FROM CUSTOMERS;
```

#### 输出

当您执行上述查询时，我们得到下表结果 -
| 姓名 | 薪水 | 年龄 | 结果 |
| 拉梅什 | 2000.00 | 32 | 2000.00 |
| 基兰 | 1500.00 | 25 | 1500.00 |
| 考希克 | NULL | 23 | 23 |
| 柴塔利 | 6500.00 | 25 | 6500.00 |
| 哈迪克 | 8500.00 | 27 | 8500.00 |
| 科马尔 | NULL | 22 | 22 |
| 印多尔 | 10000.00 | 24 | 10000.00 |

### `NULLIF()` 函数

SQL `NULLIF()`函数比较两个表达式。如果两个表达式相同，则返回`NULL`。否则，它返回第一个表达式。该函数可以直接与`SELECT`、`WHERE`和`GROUP BY`等子句一起使用。

#### 语法

`NULLIF()`函数的语法如下-

```sql
NULLIF(expression_1, expression_2);
```

#### 示例

以下SQL查询使用`NULLIF()`函数来比较`CUSTOMERS`表的`NAME`和`ADDRESS`列中的值。如果`NAME`值与`ADDRESS`值匹配，则结果为`NULL`；否则，它返回`NAME`值。结果值存储在名为“结果”的另一列中。

```sql
SELECT NAME, ADDRESS, NULLIF(NAME, ADDRESS) AS Result FROM CUSTOMERS;
```

#### 输出

当您执行上述查询时，我们得到下表结果 -
| 姓名 | 地址 | 结果 |
| 拉梅什 | 艾哈迈达巴德 | 拉梅什 |
| 基兰 | 德里 | 基兰 |
| 考希克 | 科塔 | 考希克 |
| 柴塔利 | 孟买 | 柴塔利 |
| 哈迪克 | 博帕尔 | 哈迪克 |
| 科马尔 | 海得拉巴 | 科马尔 |
| 印多尔 | 印多尔 | NULL |

### `IFNULL()` 函数

`IFNULL()`函数将数据库表中的`NULL`值替换为特定值。该函数接受两个参数。如果第一个参数是`NULL`值，则将其替换为第二个参数。否则，第一个参数将按原样返回。

> 此功能在SQL Server数据库中不起作用。

如果两个参数都为`NULL`，则该函数的结果也为`NULL`。

#### 语法

`IFNULL()`函数的语法如下-

```sql
IFNULL(column_name, value_to_replace);
```

#### 示例

以下查询评估`CUSTOMERS`表的`SALARY`列中的值。使用`IFNULL()`函数，我们将此列中的`NULL`值（如果有）替换为值`5500` -

```sql
SELECT NAME, SALARY, IFNULL(SALARY, 5500) AS Result FROM CUSTOMERS;
```

#### 输出

以下是上述查询的输出 -
| 姓名 | 薪水 | 结果 |
| 拉梅什 | 2000.00 | 2000.00 |
| 基兰 | 1500.00 | 1500.00 |
| 考希克 | NULL | 5500.00 |
| 柴塔利 | 6500.00 | 6500.00 |
| 哈迪克 | 8500.00 | 8500.00 |
| 科马尔 | NULL | 5500.00 |
| 印多尔 | 10000.00 | 10000.00 |