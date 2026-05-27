# SQL-相交

在数学集合论中，两个集合的交集是两个集合共有的值的集合。

在实时场景中，数据库中会存在大量包含信息的表。用户可能会发现从各个表中收集通用信息具有挑战性。因此我们使用 `INTERSECT` 运算符来实现这一点。它有助于从各种表中检索通用数据。

## SQL INTERSECT 运算符

`SQL` 中的`INTERSECT`运算符用于检索两个或多个表的结果集中相同/共有的记录。

让我们以下表为例，以便更好地理解 -

![相交](img/545066916d85eaeca18d383a40acd0fb.png)

如果我们使用`INTERSECT`运算符对上述两个表执行交集操作，它将返回公共记录`Dev`和`Aarohi`。

> `MySQL` 数据库不支持 `INTERSECT` 运算符。相反，我们可以使用 `DISTINCT` 运算符和 `INNER JOIN` 子句从两个或多个表中检索公共记录。

### 句法

以下是 `Microsoft SQL Server` 中 `INTERSECT` 运算符的 SQL 语法 -

```
SELECT column1, column2,..., columnN
FROM table1, table2,..., tableN
INTERSECT
SELECT column1, column2,..., columnN
FROM table1, table2,..., tableN
```

> `INTERSECT` 操作有一些强制规则，例如两个 `SELECT` 语句中的列数、数据类型和其他列必须相同，`INTERSECT` 运算符才能正常工作。

### 例子

首先，让我们使用以下查询创建一个名为`STUDENTS`的表 -

```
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

```
INSERT INTO STUDENTS VALUES
(1, 'Naina', 'Maths', 24, 'Cricket'),
(2, 'Varun', 'Physics', 26, 'Football'),
(3, 'Dev', 'Maths', 23, 'Cricket'),
(4, 'Priya', 'Physics', 25, 'Cricket'),
(5, 'Aditya', 'Chemistry', 21, 'Cricket'),
(6, 'Kalyan', 'Maths', 30, 'Football');
```

生成的表格如下所示 -

| ID | 姓名 | 主题 | 年龄 | 爱好 |
| --- | --- | --- | --- | --- |
| 1 | 奈娜 | 数学 | 24 | 蟋蟀 |
| 2 | 瓦伦 | 物理 | 26 | 足球 |
| 3 | 开发者 | 数学 | 23 | 蟋蟀 |
| 4 | 普里亚 | 物理 | 25 | 蟋蟀 |
| 5 | 阿迪亚 | 化学 | 21 | 蟋蟀 |
| 6 | 卡延 | 数学 | 30 | 足球 |

现在，让我们使用以下查询创建另一个名为`STUDENTS_HOBBY`的表 -

```
CREATE TABLE STUDENTS_HOBBY(
   ID INT NOT NULL, 
   NAME VARCHAR(20) NOT NULL, 
   HOBBY VARCHAR(20) NOT NULL, 
   AGE INT NOT NULL, 
   PRIMARY KEY(ID)
);
```

创建表后，让我们使用下面的查询向表中插入一些值 -

```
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
| --- | --- | --- | --- |
| 1 | 维杰 | 蟋蟀 | 18 |
| 2 | 瓦伦 | 足球 | 26 |
| 3 | 苏里亚 | 蟋蟀 | 19 |
| 4 | 卡蒂克 | 蟋蟀 | 25 |
| 5 | 阳光明媚 | 足球 | 26 |
| 6 | 开发者 | 蟋蟀 | 23 |

现在，我们使用以下查询从两个表中检索公共记录 -

```
SELECT NAME, AGE, HOBBY FROM STUDENTS_HOBBY
INTERSECT 
SELECT NAME, AGE, HOBBY FROM STUDENTS;
```

### 输出

当我们执行上述查询时，获得的输出如下 -

| 姓名 | 年龄 | 爱好 |
| --- | --- | --- |
| 开发者 | 23 | 蟋蟀 |
| 瓦伦 | 26 | 足球 |

## 与 BETWEEN 运算符相交

我们可以在 SQL 中使用 `INTERSECT` 运算符和 `BETWEEN` 运算符来查找落在指定范围内的记录。

### 例子

现在，让我们从`STUDENTS`和`STUDENTS_HOBBY`表中检索 25 岁到 30 岁之间学生的姓名、年龄和爱好，仅返回指定年龄范围内的公共行 -

```
SELECT NAME, AGE, HOBBY FROM STUDENTS_HOBBY
WHERE AGE BETWEEN 25 AND 30
INTERSECT
SELECT NAME, AGE, HOBBY FROM STUDENTS
WHERE AGE BETWEEN 20 AND 30;
```

### 输出

上述查询的输出如下所示 -

| 姓名 | 年龄 | 爱好 |
| --- | --- | --- |
| 瓦伦 | 26 | 足球 |

## 与 IN 运算符相交

我们还可以在 SQL 中使用 `INTERSECT` 运算符和 `IN` 运算符来查找指定值列表中存在的公共记录。`IN` 运算符用于根据指定值列表过滤结果集。

### 例子

以下 SQL 查询返回`STUDENTS`和`STUDENTS_HOBBY`表中以“板球”为爱好的学生的姓名、年龄和爱好 -

```
SELECT NAME, AGE, HOBBY FROM STUDENTS_HOBBY
WHERE HOBBY IN('Cricket')
INTERSECT
SELECT NAME, AGE, HOBBY FROM STUDENTS
WHERE HOBBY IN('Cricket');
```

### 输出

当我们执行上述查询时，获得的输出如下 -

| 姓名 | 年龄 | 爱好 |
| --- | --- | --- |
| 开发者 | 23 | 蟋蟀 |

## 与 LIKE 运算符相交

`LIKE` 运算符用于对字符串执行模式匹配。`INTERSECT` 运算符还可以与 SQL 中的 `LIKE` 运算符一起使用，以查找与指定模式匹配的公共行。

### 例子

下面的查询使用 `LIKE` 运算符中的通配符 `'%'` 从两个表的公用名称中检索以 'V' 开头的名称 -

```
SELECT NAME, AGE, HOBBY FROM STUDENTS_HOBBY
WHERE NAME LIKE 'v%'
INTERSECT
SELECT NAME, AGE, HOBBY FROM STUDENTS
WHERE NAME LIKE 'v%';
```

### 输出

上述查询的输出如下所示 -

| 姓名 | 年龄 | 爱好 |
| --- | --- | --- |
| 瓦伦 | 26 | 足球 |