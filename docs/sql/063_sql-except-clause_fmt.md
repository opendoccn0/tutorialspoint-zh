# SQL - 除外

* * *

## SQL EXCEPT 运算符

SQL 中的`EXCEPT`运算符用于检索左操作数（查询）中的所有唯一记录，但右操作数（查询）的结果集中存在的记录除外。

换句话说，该运算符将左侧查询的不同值与右侧查询的结果集进行比较。如果在右侧查询的结果集中找到左侧查询的值，则该值将从最终结果中排除。

为了更好地理解，请考虑两个包含记录的表，如下图所示 -

![除了](img/ee22076be2ad299c393e91d98210117b.png)

如果我们对上述两个表执行 `EXCEPT` 运算符来检索名称，它将仅显示第一个表中与第二个表中的记录不共同的不同记录。

这里，“Dev”在两个表中都很常见。因此，`EXECPT` 运算符将消除它并仅检索“Sara”和“Jay”作为输出。

> MySQL 数据库不支持 `EXCEPT` 运算符。相反，我们可以使用 `DISTINCT` 关键字和 `LEFT JOIN` 子句来从左表中检索不同的值。

### 句法

以下是 Microsoft SQL Server 中 `EXCEPT` 运算符的 SQL 语法 -

```sql
SELECT column1, column2,..., columnN
FROM table1, table2,..., tableN
[Conditions] //optional
EXCEPT
SELECT column1, column2,..., columnN
FROM table1, table2,..., tableN
[Conditions] //optional
```

两个 `SELECT` 语句中的列数和顺序应该相同。

### 例子

首先，让我们使用以下查询创建一个名为`STUDENTS`的表 -

```sql
CREATE TABLE STUDENTS(
   ID INT NOT NULL, 
   NAME VARCHAR(20) NOT NULL, 
   SUBJECT VARCHAR(20) NOT NULL, 
   AGE INT NOT NULL, 
   HOBBY VARCHAR(20) NOT NULL, 
   PRIMARY KEY(ID)
);
```

让我们使用以下查询将一些值插入表中 -

```sql
INSERT INTO STUDENTS VALUES
(1, 'Naina', 'Maths', 24, 'Cricket'),
(2, 'Varun', 'Physics', 26, 'Football'),
(3, 'Dev', 'Maths', 23, 'Cricket'),
(4, 'Priya', 'Physics', 25, 'Cricket'),
(5, 'Aditya', 'Chemistry', 21, 'Cricket'),
(6, 'Kalyan', 'Maths', 30, 'Football'),
(7, 'Aditya', 'Chemistry', 21, 'Cricket'),
(8, 'Kalyan', 'Chemistry', 32, 'Cricket');
```

生成的表格如下所示 -

| ID | 姓名 | 主题 | 年龄 | 爱好 |
| 1 | 奈娜 | 数学 | 24 | 蟋蟀 |
| 2 | 瓦伦 | 物理 | 26 | 足球 |
| 3 | 开发者 | 数学 | 23 | 蟋蟀 |
| 4 | 普里亚 | 物理 | 25 | 蟋蟀 |
| 5 | 阿迪亚 | 化学 | 21 | 蟋蟀 |
| 6 | 卡延 | 数学 | 30 | 足球 |
| 7 | 阿迪亚 | 化学 | 21 | 蟋蟀 |
| 8 | 卡延 | 化学 | 32 | 蟋蟀 |

现在，让我们使用以下查询创建另一个名为`STUDENTS_HOBBY`的表 -

```sql
CREATE TABLE STUDENTS_HOBBY(
   ID INT NOT NULL, 
   NAME VARCHAR(20) NOT NULL, 
   HOBBY VARCHAR(20) NOT NULL, 
   AGE INT NOT NULL, 
   PRIMARY KEY(ID)
);
```

创建表后，让我们使用下面的查询向表中插入一些值 -

```sql
INSERT INTO STUDENTS_HOBBY VALUES
(1, 'Vijay', 'Cricket', 18),
(2, 'Varun', 'Football', 26),
(3, 'Surya', 'Cricket', 19),
(4, 'Karthik', 'Cricket', 25),
(5, 'Sunny', 'Football', 26),
(6, 'Dev', 'Cricket', 23);
```

创建的表如下 -

| ID | 姓名 | 爱好 | 年龄 |
| 1 | 维杰 | 蟋蟀 | 18 |
| 2 | 瓦伦 | 足球 | 26 |
| 3 | 苏里亚 | 蟋蟀 | 19 |
| 4 | 卡蒂克 | 蟋蟀 | 25 |
| 5 | 阳光明媚 | 足球 | 26 |
| 6 | 开发者 | 蟋蟀 | 23 |

现在，让我们对上面两个表执行 `EXCEPT` 操作 -

```sql
SELECT NAME, HOBBY, AGE FROM STUDENTS
EXCEPT 	
SELECT NAME, HOBBY, AGE FROM STUDENTS_HOBBY;
```

### 输出

上述查询的输出如下所示 -

| 姓名 | 爱好 | 年龄 |
| 阿迪亚 | 蟋蟀 | 21 |
| 卡延 | 蟋蟀 | 32 |
| 卡延 | 足球 | 30 |
| 奈娜 | 蟋蟀 | 24 |
| 普里亚 | 蟋蟀 | 25 |

## 除了 BETWEEN 运算符

我们可以在 SQL 中使用 `EXCEPT` 运算符和 `BETWEEN` 运算符来排除指定范围内的记录。

### 例子

在下面的 SQL 查询中，我们从 `STUDENTS` 表中检索年龄在 20 到 30 岁之间的学生记录，排除 `STUDENTS_HOBBY` 表中年龄也在 20 到 30 岁之间的学生 -

```sql
SELECT NAME, HOBBY, AGE
FROM STUDENTS
WHERE AGE BETWEEN 20 AND 30
EXCEPT 
SELECT NAME, HOBBY, AGE 
FROM STUDENTS_HOBBY
WHERE AGE BETWEEN 20 AND 30
```

### 输出

当我们执行程序查询时，获得的输出如下 -

| 姓名 | 爱好 | 年龄 |
| 阿迪亚 | 蟋蟀 | 21 |
| 卡延 | 足球 | 30 |
| 奈娜 | 蟋蟀 | 24 |
| 普里亚 | 蟋蟀 | 25 |

## IN 运算符除外

`IN` 运算符用于根据指定值列表过滤结果集。我们还可以在 SQL 中使用 `EXCEPT` 运算符和 `IN` 运算符来排除与指定列表中的值匹配的记录。

### 例子

在这里，我们从 `STUDENTS` 表中检索以板球为爱好的学生的记录，从 `STUDENTS_HOBBY` 表中排除那些也以板球为爱好的学生 -

```sql
SELECT NAME, HOBBY, AGE FROM STUDENTS
WHERE HOBBY IN('Cricket')
EXCEPT
SELECT NAME, HOBBY, AGE FROM STUDENTS_HOBBY
WHERE HOBBY IN('Cricket')
```

### 输出

以下是上述查询的输出 -

| 姓名 | 爱好 | 年龄 |
| 阿迪亚 | 蟋蟀 | 21 |
| 卡延 | 蟋蟀 | 32 |
| 奈娜 | 蟋蟀 | 24 |
| 普里亚 | 蟋蟀 | 25 |

## 除非使用 LIKE 运算符

`LIKE` 运算符用于对字符串执行模式匹配。`EXCEPT` 运算符还可以与 SQL 中的 `LIKE` 运算符一起使用，以排除与指定模式匹配的行。

### 例子

在这里，我们从 `STUDENTS` 表中检索记录，其中 `HOBBY` 列中的值以“F”开头，同时从 `STUDENTS_HOBBY` 表中排除类似的行 -

```sql
SELECT ID, NAME, HOBBY, AGE FROM STUDENTS
WHERE HOBBY LIKE 'F%'
EXCEPT
SELECT ID, NAME, HOBBY, AGE FROM STUDENTS_HOBBY
WHERE HOBBY LIKE 'F%';
```

### 输出

上述查询的输出如下所示 -

| ID | 姓名 | 爱好 | 年龄 |
| 6 | 卡延 | 足球 | 30 |