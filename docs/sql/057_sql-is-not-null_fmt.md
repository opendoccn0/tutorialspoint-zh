# SQL - 不为空

NULL 值表示缺失或未知值。它看起来是空白的，不包含任何数据。了解 NULL 值与零值或包含空格的字段不同非常重要。为了检查空值，我们可以使用两个基本运算符。

*   一片空白
*   不为空

## SQL `IS NOT NULL` 运算符

SQL `IS NOT NULL` 运算符用于通过验证特定列是否具有非空值来过滤数据。该运算符可与 `SELECT`、`UPDATE` 和 `DELETE` 等 SQL 语句一起使用。

通过使用 `IS NOT NULL` 运算符，我们只能获取特定列中包含有效数据的记录。

### 句法

以下是 SQL `IS NOT NULL` 运算符的语法 -

```sql
SELECT column_names
FROM table_name
WHERE column_name IS NOT NULL;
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

### 例子

在以下查询中，我们将返回 `CUSTOMERS` 表中 `ADDRESS` 不为空的所有记录 -

```sql
SELECT * FROM CUSTOMERS WHERE ADDRESS IS NOT NULL;
```

### 输出

执行上述查询时，它将生成如下所示的输出 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| --- | --- | --- | --- | --- |
| 1 | 拉梅什 | 32 | 艾哈迈达巴德 | 无效的 |
| 3 | 考希克 | 无效的 | 科塔 | 2000.00 |
| 4 | 柴塔利 | 25 | 孟买 | 无效的 |
| 5 | 哈迪克 | 27 | 博帕尔 | 8500.00 |
| 6 | 科马尔 | 无效的 | 海得拉巴 | 4500.00 |

## `IS NOT NULL` 与 `COUNT()` 函数

我们可以使用 `IS NOT NULL` 运算符和 SQL `COUNT()` 函数来仅计算特定列中的非空值。

### 句法

以下是 `IS NOT NULL` 运算符与 `COUNT()` 函数的语法 -

```sql
SELECT COUNT(column_name)
FROM table_name
WHERE condition IS NOT NULL;
```

### 例子

以下查询返回 `CUSTOMERS` 表中 `SALARY` 列不为空的所有行的计数 -

```sql
SELECT COUNT(*) FROM CUSTOMERS WHERE SALARY IS NOT NULL;
```

### 输出

产生的输出如下所示 -

| 数数（*） |
| --- |
| 5 |

## `IS NOT NULL` 与 `DELETE` 语句

在 SQL 中，我们可以使用带有 `IS NOT NULL` 运算符的 `DELETE` 语句删除特定列中不包含 NULL 值的所有行。

### 句法

以下是 SQL 中 `IS NOT NULL` 运算符与 `DELETE` 语句的语法 -

```sql
DELETE FROM table_name
WHERE columnname1, columnname2, ... IS NOT NULL;
```

### 例子

在以下查询中，我们删除 `CUSTOMERS` 表的 `SALARY` 列中不为空的记录 -

```sql
DELETE FROM CUSTOMERS WHERE SALARY IS NOT NULL;
```

### 输出

我们得到以下结果 -

```
Query OK, 5 rows affected (0.02 sec)
```

### 确认

执行下面给出的 `SELECT` 查询来检查表是否已更改 -

```sql
SELECT * FROM CUSTOMERS;
```

如果我们编译并运行该程序，结果如下 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| --- | --- | --- | --- | --- |
| 1 | 拉梅什 | 32 | 艾哈迈达巴德 | 无效的 |
| 4 | 柴塔利 | 25 | 孟买 | 无效的 |

## `IS NOT NULL` 与 `UPDATE` 语句

我们可以在 SQL 中使用带有 `IS NOT NULL` 运算符的 `UPDATE` 语句来更新特定列中具有非空记录的记录。

### 句法

以下是 SQL 中 `IS NOT NULL` 运算符与 `UPDATE` 语句的语法 -

```sql
UPDATE table_name
SET column1 = value1, column2 = value2, ...
WHERE columnname1, columnname2, ... IS NOT NULL;
```

### 例子

截断 `CUSTOMERS` 表并将所有 7 条记录重新插入其中。以下查询将 `SALARY` 列中的所有值增加 5000，其中薪水值不为空 -

```sql
UPDATE CUSTOMERS SET SALARY = SALARY+5000 WHERE SALARY IS NOT NULL;
```

### 输出

当我们执行上面的程序时，得到的输出如下 -

```
Query OK, 5 rows affected (0.01 sec)
Rows matched: 5  Changed: 5  Warnings: 0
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
| 2 | 基兰 | 25 | 无效的 | 6500.00 |
| 3 | 考希克 | 无效的 | 科塔 | 7000.00 |
| 4 | 柴塔利 | 25 | 孟买 | 无效的 |
| 5 | 哈迪克 | 27 | 博帕尔 | 13500.00 |
| 6 | 科马尔 | 无效的 | 海得拉巴 | 9500.00 |
| 7 | 莫菲 | 24 | 无效的 | 15000.00 |