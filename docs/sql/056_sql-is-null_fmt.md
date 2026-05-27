# SQL - 为空

我们假设一个表的某些字段中有 NULL 值。这些字段表明其中不存在任何值。SQL 允许用户创建新记录或修改现有记录，而无需指定字段值。如果未提供任何值，则该字段将存储为 NULL 值。

在 SQL 中，无法使用 =、< 或 <> 等比较运算符检查 NULL 值。相反，我们使用 IS NULL 和 IS NOT NULL（NULL 值的否定）运算符。

## SQL IS NULL 运算符

SQL `IS NULL` 运算符用于检查列中的值是否为 NULL。如果列值为 NULL，则返回 true；否则为假。

NULL 是表示缺失或未知数据的值，`IS NULL` 运算符允许我们过滤特定列中包含 NULL 值的记录。

### 句法

以下是 `IS NULL` 运算符的语法 -

```sql
SELECT column_name1, column_name2, column_name3, ... , column_nameN
FROM table_name
WHERE column_nameN IS NULL;
```

### 例子

首先，让我们使用以下查询创建一个名为 `CUSTOMERS` 的表 -

```sql
CREATE TABLE CUSTOMERS(
 ID INT NOT NULL, 
 NAME VARCHAR(20), 
 AGE INT, 
 ADDRESS CHAR(25), 
 SALARY DECIMAL(18, 2), 
 PRIMARY KEY(ID)
);
```

现在，使用 `INSERT` 语句将值插入到该表中，如下所示 -

```sql
INSERT INTO CUSTOMERS VALUES 
(1, 'Ramesh', 32, 'Ahmedabad', NULL ),
(2, 'Khilan', 25, NULL, 1500.00 ),
(3, 'Kaushik', NULL, 'Kota', 2000.00 ),
(4, 'Chaitali', 25, 'Mumbai', NULL ),
(5, 'Hardik', 27, 'Bhopal', 8500.00 ),
(6, 'Komal', NULL, 'Hyderabad', 4500.00 ),
(7, 'Muffy', 24, NULL, 10000.00 );
```

该表将创建如下 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| --- | --- | --- | --- | --- |
| 1 | 拉梅什 | 32 | 艾哈迈达巴德 | 无效的 |
| 2 | 基兰 | 25 | 无效的 | 1500.00 |
| 3 | 考希克 | 无效的 | 科塔 | 2000.00 |
| 4 | 柴塔利 | 25 | 孟买 | 无效的 |
| 5 | 哈迪克 | 27 | 博帕尔 | 8500.00 |
| 6 | 科马尔 | 无效的 | 海得拉巴 | 4500.00 |
| 7 | 莫菲 | 24 | 无效的 | 10000.00 |

## IS NULL 与 SELECT 语句

我们可以将 `IS NULL` 运算符与 `SELECT` 语句一起使用来过滤具有 NULL 值的记录。

### 例子

在以下查询中，我们从 `CUSTOMERS` 表中检索 `ADDRESS` 为空的所有记录 -

```sql
SELECT * FROM CUSTOMERS WHERE ADDRESS IS NULL;
```

### 输出

执行上述查询时，它将生成如下所示的输出 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| --- | --- | --- | --- | --- |
| 2 | 基兰 | 25 | 无效的 | 1500.00 |
| 7 | 莫菲 | 24 | 无效的 | 10000.00 |

## IS NULL 与 COUNT() 函数

我们还可以使用 `IS NULL` 运算符和 SQL 中的 `COUNT()` 函数来计算特定列中具有 NULL 值的记录数。

### 句法

以下是 `IS NULL` 运算符与 `COUNT()` 函数的语法 -

```sql
SELECT COUNT(column_name)
FROM table_name
WHERE condition IS NULL;
```

### 例子

以下查询返回 `CUSTOMERS` 表的 `SALARY` 列中具有空白字段 (NULL) 的记录数 -

```sql
SELECT COUNT(*) FROM CUSTOMERS WHERE SALARY IS NULL;
```

### 输出

产生的输出如下所示 -

| 数数（*） |
| --- |
| 2 |

## IS NULL 与 UPDATE 语句

我们可以在 SQL 中使用带有“`IS NULL`”运算符的 `UPDATE` 语句来更新特定列中具有 NULL 值的记录。

### 句法

以下是 SQL 中 `IS NULL` 运算符与 `UPDATE` 语句的语法 -

```sql
UPDATE table_name
SET column1 = value1, column2 = value2, ...
WHERE columnname1, columnname2, ... IS NULL;
```

### 例子

在以下查询中，我们将 `AGE` 列的空白 (NULL) 记录更新为值 48 -

```sql
UPDATE CUSTOMERS SET AGE = 48 WHERE AGE IS NULL;
```

### 输出

当我们执行上面的程序时，得到的输出如下 -

```sql
Query OK, 2 rows affected (0.01 sec)
Rows matched: 2  Changed: 2  Warnings: 0
```

### 确认

要检查表是否已更新，请执行下面的 `SELECT` 查询 -

```sql
SELECT * FROM CUSTOMERS;
```

该表显示如下 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| --- | --- | --- | --- | --- |
| 1 | 拉梅什 | 32 | 艾哈迈达巴德 | 无效的 |
| 2 | 基兰 | 25 | 无效的 | 1500.00 |
| 3 | 考希克 | 48 | 科塔 | 2000.00 |
| 4 | 柴塔利 | 25 | 孟买 | 无效的 |
| 5 | 哈迪克 | 27 | 博帕尔 | 8500.00 |
| 6 | 科马尔 | 48 | 海得拉巴 | 4500.00 |
| 7 | 莫菲 | 24 | 无效的 | 10000.00 |

## IS NULL 与 DELETE 语句

我们还可以使用带有 `IS NULL` 运算符的 `DELETE` 语句来删除特定列中具有 NULL 值的记录。

### 句法

以下是 SQL 中 `IS NULL` 运算符与 `DELETE` 语句的语法 -

```sql
DELETE FROM table_name
WHERE columnname1, columnname2, ... IS NULL;
```

### 例子

在以下查询中，我们将删除 `CUSTOMERS` 表的 `SALARY` 列中存在的空白 (NULL) 记录 -

```sql
DELETE FROM CUSTOMERS WHERE SALARY IS NULL;
```

### 输出

我们得到以下结果 -

```sql
Query OK, 2 rows affected (0.01 sec)
```

### 确认

执行下面给出的 `SELECT` 查询来检查表是否已更改 -

```sql
SELECT * FROM CUSTOMERS;
```

如果我们编译并运行该程序，结果如下 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| --- | --- | --- | --- | --- |
| 2 | 基兰 | 25 | 无效的 | 1500.00 |
| 3 | 考希克 | 无效的 | 科塔 | 2000.00 |
| 5 | 哈迪克 | 27 | 博帕尔 | 8500.00 |
| 6 | 科马尔 | 无效的 | 海得拉巴 | 4500.00 |
| 7 | 莫菲 | 24 | 无效的 | 10000.00 |