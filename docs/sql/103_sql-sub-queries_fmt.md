# SQL - 子查询

## SQL 子查询

SQL `子查询`是另一个查询中的 `SELECT` 查询。它也称为内部查询或嵌套查询，包含它的查询是外部查询。

外部查询可以包含 `SELECT`、`INSERT`、`UPDATE` 和 `DELETE` 语句。我们可以将子查询用作列表达式，用作 SQL 子句中的条件，并使用 `=`、`>`、`<`、`>=`、`<=`、`IN`、`BETWEEN` 等运算符。

## 应遵守的规则

以下是编写子查询时应遵循的规则 -
-   子查询必须括在括号内。
-   子查询可以嵌套在另一个子查询中。
-   子查询必须始终包含 `SELECT` 查询和 `FROM` 子句。
-   子查询由普通 `SELECT` 子句可以包含的所有子句组成：`GROUP BY`、`WHERE`、`HAVING`、`DISTINCT`、`TOP/LIMIT` 等。但是，仅在指定 `TOP` 子句时才使用 `ORDER BY` 子句。它不能包含 `COMPUTE` 或 `FOR BROWSE` 子句。
-   子查询可以返回单个值、单行、单列或整个表。它们称为标量子查询。

## 使用 SELECT 语句的子查询

子查询最常与 `SELECT` 语句一起使用。基本语法如下 -
```sql
SELECT column_name [, column_name ] 
FROM table1 [, table2 ] 
WHERE  column_name 
OPERATOR (SELECT column_name [,column_name ] FROM table1 [, table2 ] [WHERE]);
```

### 例子
在以下查询中，我们创建一个名为 `CUSTOMERS` 的表-
```sql
CREATE TABLE CUSTOMERS (
   ID INT NOT NULL,
   NAME VARCHAR(20) NOT NULL,
   AGE INT NOT NULL,
   ADDRESS CHAR (25),
   SALARY DECIMAL (18, 2),
   PRIMARY KEY (ID)
);
```
在这里，我们使用 `INSERT INTO` 语句将记录插入到上面创建的表中 -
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
该表显示为 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| :-- | :--- | :--- | :--- | :--- |
| 1 | 拉梅什 | 32 | 艾哈迈达巴德 | 2000.00 |
| 2 | 基兰 | 25 | 德里 | 1500.00 |
| 3 | 考希克 | 23 | 科塔 | 2000.00 |
| 4 | 柴塔利 | 25 | 孟买 | 6500.00 |
| 5 | 哈迪克 | 27 | 博帕尔 | 8500.00 |
| 6 | 科马尔 | 22 | 海得拉巴 | 4500.00 |
| 7 | 莫菲 | 24 | 印多尔 | 10000.00 |

现在，让我们使用 `SELECT` 语句检查以下子查询。
```sql
SELECT * FROM CUSTOMERS 
WHERE ID IN (SELECT ID FROM CUSTOMERS WHERE SALARY > 4500);
```
这将产生以下结果 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| :-- | :--- | :--- | :--- | :--- |
| 4 | 柴塔利 | 25 | 孟买 | 6500.00 |
| 5 | 哈迪克 | 27 | 博帕尔 | 8500.00 |
| 7 | 莫菲 | 24 | 印多尔 | 10000.00 |

## 使用 INSERT 语句的子查询

我们还可以将子查询与 `INSERT` 语句一起使用。子查询返回的数据被插入到另一个表中。
基本语法如下 -
```sql
INSERT INTO table_name [ (column1 [, column2 ]) ] 
   SELECT [ *|column1 [, column2 ] FROM table1 [, table2 ] 
   [ WHERE VALUE OPERATOR ]
```

### 例子
在下面的示例中，我们创建另一个表 `CUSTOMERS_BKP`，其结构与 `CUSTOMERS` 表类似 -
```sql
CREATE TABLE CUSTOMERS_BKP (
   ID INT NOT NULL,
   NAME VARCHAR(20) NOT NULL,
   AGE INT NOT NULL,
   ADDRESS CHAR (25),
   SALARY DECIMAL (18, 2),
   PRIMARY KEY (ID)
);
```
现在要将 `CUSTOMERS` 表的完整记录复制到 `CUSTOMERS_BKP` 表中，我们可以使用以下查询 -
```sql
INSERT INTO CUSTOMERS_BKP 
SELECT * FROM CUSTOMERS 
WHERE ID IN (SELECT ID FROM CUSTOMERS);
```
上述查询产生以下输出 -
```
Query OK, 7 rows affected (0.01 sec)
Records: 7  Duplicates: 0  Warnings: 0
```

### 确认
使用 `SELECT` 语句，我们可以验证 `CUSTOMERS` 表中的记录是否已插入到 `CUSTOMERS_BKP` 表中 -
```sql
SELECT * FROM CUSTOMERS_BKP;
```
该表将显示为 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| :-- | :--- | :--- | :--- | :--- |
| 1 | 拉梅什 | 32 | 艾哈迈达巴德 | 2000.00 |
| 2 | 基兰 | 25 | 德里 | 1500.00 |
| 3 | 考希克 | 23 | 科塔 | 2000.00 |
| 4 | 柴塔利 | 25 | 孟买 | 6500.00 |
| 5 | 哈迪克 | 27 | 博帕尔 | 8500.00 |
| 6 | 科马尔 | 22 | 海得拉巴 | 4500.00 |
| 7 | 莫菲 | 24 | 印多尔 | 10000.00 |

## 使用 UPDATE 语句的子查询

子查询也可以与 `UPDATE` 语句一起使用。您可以使用子查询更新表中的单个或多个列。
基本语法如下 -
```sql
UPDATE table 
SET column_name = new_value 
[WHERE OPERATOR [VALUE](SELECT COLUMN_NAME FROM TABLE_NAME [WHERE]);
```

### 例子
我们有可用的 `CUSTOMERS_BKP` 表，它是 `CUSTOMERS` 表的备份。以下示例将 `CUSTOMERS` 表中 `AGE` 大于或等于 27 的所有客户的 `SALARY` 更新 0.25 倍。
```sql
UPDATE CUSTOMERS 
SET SALARY = SALARY * 0.25 
WHERE AGE IN (SELECT AGE FROM CUSTOMERS_BKP WHERE AGE >= 27 );
```
以下是上述查询的输出 -
```
Query OK, 2 rows affected (0.01 sec)
Rows matched: 2  Changed: 2  Warnings: 0
```

### 确认
如果您使用如下所示的 `SELECT` 语句验证 `CUSTOMERS` 的内容，这将影响两行。
```sql
SELECT * FROM CUSTOMERS;
```
该表将显示为 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| :-- | :--- | :--- | :--- | :--- |
| 1 | 拉梅什 | 32 | 艾哈迈达巴德 | 500.00 |
| 2 | 基兰 | 25 | 德里 | 1500.00 |
| 3 | 考希克 | 23 | 科塔 | 2000.00 |
| 4 | 柴塔利 | 25 | 孟买 | 6500.00 |
| 5 | 哈迪克 | 27 | 博帕尔 | 2125.00 |
| 6 | 科马尔 | 22 | 海得拉巴 | 4500.00 |
| 7 | 莫菲 | 24 | 印多尔 | 10000.00 |

## 使用 DELETE 语句的子查询

子查询也可以与 `DELETE` 语句一起使用；就像上面提到的任何其他陈述一样。
基本语法如下 -
```sql
DELETE FROM TABLE_NAME
[WHERE OPERATOR [ VALUE ](SELECT COLUMN_NAME FROM TABLE_NAME)[WHERE)];
```

### 例子
我们有一个可用的 `CUSTOMERS_BKP` 表，它是 `CUSTOMERS` 表的备份。以下示例从 `CUSTOMERS` 表中删除 `AGE` 大于或等于 27 的所有客户的记录。
```sql
DELETE FROM CUSTOMERS 
WHERE AGE IN (SELECT AGE FROM CUSTOMERS_BKP WHERE AGE >= 27 );
```
上述查询生成以下输出 -
```
OK, 2 rows affected (0.01 sec)
```

### 确认
如果您使用 `SELECT` 语句验证 `CUSTOMERS` 表的内容，如下所示。
```sql
SELECT * FROM CUSTOMERS;
```
该表将显示为 -

| ID | 姓名 | 年龄 | 地址 | 薪水 |
| :-- | :--- | :--- | :--- | :--- |
| 2 | 基兰 | 25 | 德里 | 1500.00 |
| 3 | 考希克 | 23 | 科塔 | 2000.00 |
| 4 | 柴塔利 | 25 | 孟买 | 6500.00 |
| 6 | 科马尔 | 22 | 海得拉巴 | 4500.00 |
| 7 | 莫菲 | 24 | 印多尔 | 10000.00 |