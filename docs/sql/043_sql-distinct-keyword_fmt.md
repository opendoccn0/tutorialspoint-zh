# SQL - DISTINCT 关键字

## SQL DISTINCT 关键字

SQL `DISTINCT` 关键字与 `SELECT` 语句结合使用以从表中获取唯一记录。

当需要避免任何特定列/表中出现重复值时，我们将 `DISTINCT` 关键字与 `SELECT` 语句一起使用。当我们使用 `DISTINCT` 关键字时，`SELECT` 语句仅返回表中可用的唯一记录。

> SQL `DISTINCT` 关键字可以与 `SELECT` 语句关联，以从单个或多个列/表中获取唯一记录。

### 句法

SQL `DISTINCT` 关键字的基本语法如下：

```sql
SELECT DISTINCT column1, column2,.....columnN 
FROM table_name;
```

其中，`column1`、`column2` 等是我们要从中检索唯一或不同值的列；`table_name` 表示包含数据的表的名称。

## 单列上的 DISTINCT 关键字

我们可以在单个列上使用 `DISTINCT` 关键字来检索该列中的所有唯一值，即删除重复项。这通常用于获取特定列中不同值的摘要或消除冗余数据。

### 例子

假设我们使用 `CREATE TABLE` 语句在 MySQL 数据库中创建了一个名为 `CUSTOMERS` 的表，如下所示：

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

以下查询使用 `INSERT` 语句将值插入到该表中：

```sql
INSERT INTO CUSTOMERS VALUES
(1, 'Ramesh', 32, 'Ahmedabad', 2000.00),
(2, 'Khilan', 25, 'Delhi', 1500.00),
(3, 'Kaushik', 23, 'Kota', 2000.00),
(4, 'Chaitali', 25, 'Mumbai', 6500.00),
(5, 'Hardik', 27, 'Bhopal', 8500.00),
(6, 'Komal', 22, 'Hyderabad', 4500.00),
(7, 'Muffy', 24, 'Indore', 10000.00);
```

得到的表格如下所示：

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| --- | --- | --- | --- | --- |
| 1 | 拉梅什 | 32 | 艾哈迈达巴德 | 2000.00 |
| 2 | 基兰 | 25 | 德里 | 1500.00 |
| 3 | 考希克 | 23 | 科塔 | 2000.00 |
| 4 | 柴塔利 | 25 | 孟买 | 6500.00 |
| 5 | 哈迪克 | 27 | 博帕尔 | 8500.00 |
| 6 | 科马尔 | 22 | 海得拉巴 | 4500.00 |
| 7 | 莫菲 | 24 | 印多尔 | 10000.00 |

首先，让我们使用 `SELECT` 查询从 `CUSTOMERS` 表中检索 `SALARY` 值：

```sql
SELECT SALARY FROM CUSTOMERS ORDER BY SALARY;
```

这将产生以下结果。在这里，您可以观察到工资值 `2000` 出现了两次：

| 薪水 |
| --- |
| 1500.00 |
| 2000.00 |
| 2000.00 |
| 4500.00 |
| 6500.00 |
| 8500.00 |
| 10000.00 |

现在，让我们在上面的 `SELECT` 查询中使用 `DISTINCT` 关键字，然后查看结果：

```sql
SELECT DISTINCT SALARY FROM CUSTOMERS ORDER BY SALARY;
```

### 输出

这将产生以下结果，我们没有任何重复的条目：

| 薪水 |
| --- |
| 1500.00 |
| 2000.00 |
| 4500.00 |
| 6500.00 |
| 8500.00 |
| 10000.00 |

## 多列上的 DISTINCT 关键字

我们还可以在多个列上使用 `DISTINCT` 关键字来检索这些列中所有唯一的值组合。这通常用于获取多列中不同值的摘要，或消除冗余数据。

### 例子

在以下查询中，我们使用 `DISTINCT` 关键字检索客户年龄和薪水的所有唯一组合的列表：

```sql
SELECT DISTINCT AGE, SALARY FROM CUSTOMERS ORDER BY AGE;
```

### 输出

尽管 `AGE` 列在两条记录中具有值“25”，但“25”与其特定“薪水”的每个组合都是唯一的，因此这两行都包含在结果集中：

| 年龄 | 薪水 |
| --- | --- |
| 22 | 4500.00 |
| 23 | 2000.00 |
| 24 | 10000.00 |
| 25 | 1500.00 |
| 25 | 6500.00 |
| 27 | 8500.00 |
| 32 | 2000.00 |

## 带 COUNT() 函数的 DISTINCT 关键字

`COUNT()` 函数用于获取 `SELECT` 查询返回的记录数。我们需要向该函数传递一个表达式，以便 `SELECT` 查询返回满足指定表达式的记录数。

如果我们将 `DISTINCT` 关键字作为表达式传递给 `COUNT()` 函数，它将返回表的列中唯一值的数量。

### 句法

以下是将 `DISTINCT` 关键字与 `COUNT()` 函数一起使用的语法：

```sql
SELECT COUNT(DISTINCT column_name) 
FROM table_name WHERE condition;
```

其中，`column_name` 是我们要计算唯一值的列的名称；`table_name` 是包含数据的表的名称。

### 例子

在以下查询中，我们检索客户的不同年龄的计数：

```sql
SELECT COUNT(DISTINCT AGE) as UniqueAge FROM CUSTOMERS;
```

### 输出

以下是产生的结果：

| 独特时代 |
| --- |
| 6 |

## 具有 NULL 值的 DISTINCT 关键字

在 SQL 中，当列中存在 NULL 值时，`DISTINCT` 将它们视为唯一值并将它们包含在结果集中。

### 例子

首先让我们更新 `CUSTOMERS` 表的两条记录并将其工资值修改为 `NULL`：

```sql
UPDATE CUSTOMERS SET SALARY = NULL WHERE ID IN(6,4);
```

由此产生的 `CUSTOMERS` 表将是：

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| --- | --- | --- | --- | --- |
| 1 | 拉梅什 | 32 | 艾哈迈达巴德 | 2000.00 |
| 2 | 基兰 | 25 | 德里 | 1500.00 |
| 3 | 考希克 | 23 | 科塔 | 2000.00 |
| 4 | 柴塔利 | 25 | 孟买 | 无效的 |
| 5 | 哈迪克 | 27 | 博帕尔 | 8500.00 |
| 6 | 科马尔 | 22 | 海得拉巴 | 无效的 |
| 7 | 莫菲 | 24 | 印多尔 | 10000.00 |

现在，我们使用以下查询检索客户的不同工资：

```sql
SELECT DISTINCT SALARY FROM CUSTOMERS ORDER BY SALARY;
```

### 输出

以下是上述查询的输出：

| 薪水 |
| --- |
| 无效的 |
| 1500.00 |
| 2000.00 |
| 8500.00 |
| 10000.00 |