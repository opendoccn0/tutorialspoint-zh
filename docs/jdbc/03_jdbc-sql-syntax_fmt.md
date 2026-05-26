# JDBC - SQL 语法

**结构化查询语言**（SQL）是一种标准化语言，允许您对数据库执行操作，例如创建条目、读取内容、更新内容和删除条目。

几乎所有您可能使用的数据库都支持 SQL，它允许您独立于底层数据库编写数据库代码。

本章概述了 SQL，这是理解 JDBC 概念的先决条件。学完本章后，您将能够从数据库中创建、**创建**、**读取**、**更新**和**删除**（通常称为`CRUD操作`）数据。

要详细了解 SQL，您可以阅读我们的[MySQL 敏感词教程](/mysql/index.htm "MySQL 敏感词教程")。

## 创建数据库

`CREATE DATABASE` 语句用于创建新数据库。语法是 -

```
SQL> CREATE DATABASE DATABASE_NAME;
```

### 例子

以下 SQL 语句创建一个名为 `EMP` 的数据库 -

```
SQL> CREATE DATABASE EMP;
```

## 删除数据库

`DROP DATABASE` 语句用于删除现有数据库。语法是 -

```
SQL> DROP DATABASE DATABASE_NAME;
```

**注意** - 要创建或删除数据库，您应该拥有数据库服务器的管理员权限。请注意，删除数据库会丢失数据库中存储的所有数据。

## 创建表

`CREATE TABLE` 语句用于创建新表。语法是 -

```
SQL> CREATE TABLE table_name
(
   column_name column_data_type,
   column_name column_data_type,
   column_name column_data_type
   ...
);
```

### 例子

以下 SQL 语句创建一个名为 `Employees` 的表，其中包含四列 -

```
SQL> CREATE TABLE Employees
(
   id INT NOT NULL,
   age INT NOT NULL,
   first VARCHAR(255),
   last VARCHAR(255),
   PRIMARY KEY ( id )
);
```

## 删除表

`DROP TABLE` 语句用于删除现有表。语法是 -

```
SQL> DROP TABLE table_name;
```

### 例子

以下 SQL 语句删除名为 `Employees` 的表 -

```
SQL> DROP TABLE Employees;
```

## 插入数据

`INSERT` 的语法类似于以下内容，其中 `column1`、`column2` 等表示要出现在相应列中的新数据 -

```
SQL> INSERT INTO table_name VALUES (column1, column2, ...);
```

### 例子

以下 SQL `INSERT` 语句在之前创建的员工数据库中插入一个新行 -

```
SQL> INSERT INTO Employees VALUES (100, 18, 'Zara', 'Ali');
```

## 选择数据

`SELECT` 语句用于从数据库中检索数据。`SELECT` 的语法是 -

```
SQL> SELECT column_name, column_name, ...
     FROM table_name
     WHERE conditions;
```

`WHERE` 子句可以使用比较运算符，例如 `=`、`!=`、`<`、`>`、`<=` 和 `>=`，以及 `BETWEEN` 和 `LIKE` 运算符。

### 例子

以下 SQL 语句从员工表中选择年龄、第一列和最后一列，其中 `id` 列为 `100` -

```
SQL> SELECT first, last, age 
     FROM Employees 
     WHERE id = 100;
```

以下 SQL 语句从员工表中选择年龄、第一列和最后一列，其中*第一*列包含*Zara* -

```
SQL> SELECT first, last, age 
     FROM Employees 
     WHERE first LIKE '%Zara%';
```

## 更新数据

`UPDATE` 语句用于更新数据。`UPDATE` 的语法是 -

```
SQL> UPDATE table_name
     SET column_name = value, column_name = value, ...
     WHERE conditions;
```

`WHERE` 子句可以使用比较运算符，例如 `=`、`!=`、`<`、`>`、`<=` 和 `>=`，以及 `BETWEEN` 和 `LIKE` 运算符。

### 例子

以下 SQL `UPDATE` 语句更改 `id` 为 `100` 的员工的年龄列 -

```
SQL> UPDATE Employees SET age=20 WHERE id=100;
```

## 删除数据

`DELETE` 语句用于从表中删除数据。`DELETE` 的语法是 -

```
SQL> DELETE FROM table_name WHERE conditions;
```

`WHERE` 子句可以使用比较运算符，例如 `=`、`!=`、`<`、`>`、`<=` 和 `>=`，以及 `BETWEEN` 和 `LIKE` 运算符。

### 例子

以下 SQL `DELETE` 语句删除 `id` 为 `100` 的员工的记录 -

```
SQL> DELETE FROM Employees WHERE id=100;
```