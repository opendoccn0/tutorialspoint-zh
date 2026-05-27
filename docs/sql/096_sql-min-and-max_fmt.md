# SQL - MIN() - MAX() 函数

SQL 中的 `MIN()` 和 `MAX()` 函数是聚合函数。它们用于比较一组值，并分别检索最大值和最小值。
> 聚合函数是一种数学计算，它将一系列值作为输入并生成单个值表达式，表示所提供数据的重要性。

`MAX()` 和 `MIN()` 聚合函数一般有两种使用方式：
*   作为函数，它们与 `SELECT` 语句的 `GROUP BY` 子句一起使用。
*   作为表达式，它们与 `SELECT` 语句的子查询和 `HAVING` 子句一起使用。

## SQL MAX() 函数

`MAX()` 函数比较列中的值并返回其中的最大值。

### 句法

以下是 SQL `MAX()` 函数的语法 -
```
MAX(column_name);
```

### 例子

在以下示例中，我们对名为 `CUSTOMERS` 的表运行 `MAX()` 函数的查询。目标是从此表中检索最大工资值。首先，让我们使用以下查询创建 `CUSTOMERS` 表 -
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
(1, 'Ramesh', 32, 'Ahmedabad', 2000.00),
(2, 'Khilan', 25, 'Delhi', 1500.00),
(3, 'Kaushik', 23, 'Kota', 2000.00),
(4, 'Chaitali', 25, 'Mumbai', 6500.00),
(5, 'Hardik', 27, 'Bhopal', 8500.00),
(6, 'Komal', 22, 'Hyderabad', 4500.00),
(7, 'Muffy', 24, 'Indore', 10000.00);
```

`CUSTOMERS` 表将创建为 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
|---|---|---|---|---|
| 1 | 拉梅什 | 32 | 艾哈迈达巴德 | 2000.00 |
| 2 | 基兰 | 25 | 德里 | 1500.00 |
| 3 | 考希克 | 23 | 科塔 | 2000.00 |
| 4 | 柴塔利 | 25 | 孟买 | 6500.00 |
| 5 | 哈迪克 | 27 | 博帕尔 | 8500.00 |
| 6 | 科马尔 | 22 | 海得拉巴 | 4500.00 |
| 7 | 莫菲 | 24 | 印多尔 | 10000.00 |

在这里，我们比较客户的工资并使用以下查询检索最高工资 -
```
SELECT MAX(SALARY) FROM CUSTOMERS;
```

执行上述查询时，结果显示为 -

| 最高(工资) |
|---|
| 10000.0000 |

### HAVING 与 MAX() 函数

在以下查询中，我们使用 `MAX()` 函数和 `HAVING` 子句来获取 `CUSTOMERS` 的 `ID`、`NAME` 和 `SALARY`。
```
SELECT ID, NAME, SALARY 
FROM CUSTOMERS 
GROUP BY NAME, ID 
HAVING MAX(SALARY) < 8000;
```

执行上述查询时，我们得到最高工资低于 8000 的员工的详细信息 -

| ID | 姓名 | 薪水 |
|---|---|---|
| 1 | 拉梅什 | 2000.00 |
| 2 | 基兰 | 1500.00 |
| 3 | 考希克 | 2000.00 |
| 4 | 柴塔利 | 6500.00 |
| 6 | 科马尔 | 4500.00 |

### 子查询中的 MAX() 函数

在下面的示例中，我们在子查询中使用 `MAX()` 函数从 `CUSTOMERS` 表中检索最高薪水的记录。
```
SELECT * FROM CUSTOMERS 
WHERE SALARY = (SELECT MAX(SALARY) FROM CUSTOMERS);
```

当我们执行上面的查询时，我们将得到以下结果 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
|---|---|---|---|---|
| 7 | 莫菲 | 24 | 印多尔 | 10000.00 |

### 带有字符串的 MAX() 函数

此查询使用 `MAX()` 函数检索 `CUSTOMERS` 表中客户姓名的最大值（按字母顺序） -
```
SELECT MAX(NAME) AS max_name FROM CUSTOMERS;
```

以下是上述查询的结果 -

| 最大名称 |
|---|
| 拉梅什 |

### MAX() 函数的别名

在下面的示例中，我们使用 `MAX()` 函数从 `CUSTOMERS` 表中检索包含最大年龄的记录。我们将结果显示为别名为“`max_age`”的新列。
```
SELECT MAX(age) AS 'max_age' FROM CUSTOMERS;
```

以下是上述查询的输出 -

| 最大年龄 |
|---|
| 32 |

## SQL MIN() 函数

`MIN()` 函数比较列中的值并返回其中的最小值。

### 句法

以下是 SQL `MIN()` 函数的语法 -
```
MIN(column_name);
```

### 例子

在此示例中，我们比较 `CUSTOMERS` 表的 `SALARY` 列中的值并使用以下查询显示最低工资 -
```
SELECT MIN(SALARY) FROM CUSTOMERS;
```

执行上述查询时，结果显示为 -

| 最低（工资） |
|---|
| 1500.0000 |

### HAVING 与 MIN() 函数

在下面的查询中，我们使用 `MIN()` 函数和 `HAVING` 子句来获取 `CUSTOMERS` 的 `ID`、`NAME` 和 `SALARY`。
```
SELECT ID, NAME, SALARY 
FROM CUSTOMERS 
GROUP BY NAME, ID 
HAVING MIN(SALARY) > 5000;
```

执行上述查询时，我们会获取最低工资超过 5000 的员工的最高工资详细信息，如下表所示 -

| ID | 姓名 | 最高薪水 |
|---|---|---|
| 4 | 柴塔利 | 6500.0000 |
| 5 | 哈迪克 | 8500.0000 |
| 7 | 莫菲 | 10000.0000 |

### 子查询中的 MIN() 函数

在下面的示例中，我们在子查询中使用 `MIN()` 函数从 `CUSTOMERS` 表中检索最低工资的记录。
```
SELECT * FROM CUSTOMERS 
WHERE SALARY = (SELECT MIN(SALARY) FROM CUSTOMERS);
```

当我们执行上面的查询时，我们将得到以下结果 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
|---|---|---|---|---|
| 2 | 基兰 | 25 | 德里 | 1500.00 |

### 带有字符串的 MIN() 函数

以下是使用 `MIN()` 函数检索 `CUSTOMERS` 表中客户姓名中的最小值（按字母顺序）的查询 -
```
SELECT MIN(NAME) AS min_first_name FROM CUSTOMERS;
```

以下是上述查询的结果 -

| 最小名字 |
|---|
| 柴塔利 |

### MIN() 函数的别名

以下是使用 `MIN()` 函数从 `CUSTOMERS` 表中获取最小年龄的 SQL 查询 -
```
SELECT MIN(age) AS 'min_age' FROM CUSTOMERS;
```

当我们执行上面的查询时，年龄字段中的最小值显示如下。

| 最小年龄 |
|---|
| 22 |