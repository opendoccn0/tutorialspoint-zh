# SQLite - 创建表

SQLite `CREATE TABLE` 语句用于在任何给定数据库中创建新表。创建基本表涉及命名表并定义其列以及每列的数据类型。

## 句法

以下是 `CREATE TABLE` 语句的基本语法。

```
CREATE TABLE database_name.table_name(
   column1 datatype PRIMARY KEY(one or more columns),
   column2 datatype,
   column3 datatype,
   .....
   columnN datatype
);
```

`CREATE TABLE` 是告诉数据库系统创建一个新表的关键字。表的唯一名称或标识符位于 `CREATE TABLE` 语句之后。或者，您可以指定 `database_name` 和 `table_name`。

## 例子

以下是创建一个 `COMPANY` 表的示例，其中 `ID` 作为主键，`NOT NULL` 是约束，表明在该表中创建记录时这些字段不能为 `NULL`。

```
sqlite> CREATE TABLE COMPANY(
   ID INT PRIMARY KEY     NOT NULL,
   NAME           TEXT    NOT NULL,
   AGE            INT     NOT NULL,
   ADDRESS        CHAR(50),
   SALARY         REAL
);
```

让我们再创建一个表，我们将在后续章节的练习中使用它。

```
sqlite> CREATE TABLE DEPARTMENT(
   ID INT PRIMARY KEY      NOT NULL,
   DEPT           CHAR(50) NOT NULL,
   EMP_ID         INT      NOT NULL
);
```

您可以使用 SQLite 命令 `.tables` 验证表是否已成功创建，该命令将用于列出附加数据库中的所有表。

```
sqlite>.tables
COMPANY     DEPARTMENT
```

在这里，您可以看到 `COMPANY` 表两次，因为它显示主数据库的 `COMPANY` 表和为 `testDB.db` 创建的“test”别名的 `test.COMPANY` 表。您可以使用以下 SQLite `.schema` 命令获取有关表的完整信息。

```
sqlite>.schema COMPANY
CREATE TABLE COMPANY(
   ID INT PRIMARY KEY     NOT NULL,
   NAME           TEXT    NOT NULL,
   AGE            INT     NOT NULL,
   ADDRESS        CHAR(50),
   SALARY         REAL
);
```