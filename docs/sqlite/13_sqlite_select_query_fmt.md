# SQLite - 选择查询

SQLite `SELECT`语句用于从 SQLite 数据库表中获取数据，该表以结果表的形式返回数据。这些结果表也称为`结果集`。

## 句法

以下是 SQLite `SELECT`语句的基本语法。

```sql
SELECT column1, column2, columnN FROM table_name;
```

这里，`column1`、`column2`...是表的字段，您要获取其值。如果您想获取该字段中的所有可用字段，则可以使用以下语法 -

```sql
SELECT * FROM table_name;
```

## 例子

考虑具有以下记录的 COMPANY 表 -

```sql
ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
1           Paul        32          California  20000.0
2           Allen       25          Texas       15000.0
3           Teddy       23          Norway      20000.0
4           Mark        25          Rich-Mond   65000.0
5           David       27          Texas       85000.0
6           Kim         22          South-Hall  45000.0
7           James       24          Houston     10000.0
```

以下是使用 `SELECT`语句获取并显示所有这些记录的示例。这里，前三个命令用于设置正确格式的输出。

```shell
sqlite>.header on
sqlite>.mode column
sqlite> SELECT * FROM COMPANY;
```

最后，您将得到以下结果。

```sql
ID          NAME        AGE         ADDRESS     SALARY
----------  ----------  ----------  ----------  ----------
1           Paul        32          California  20000.0
2           Allen       25          Texas       15000.0
3           Teddy       23          Norway      20000.0
4           Mark        25          Rich-Mond   65000.0
5           David       27          Texas       85000.0
6           Kim         22          South-Hall  45000.0
7           James       24          Houston     10000.0
```

如果您只想获取 COMPANY 表的选定字段，请使用以下查询 -

```shell
sqlite> SELECT ID, NAME, SALARY FROM COMPANY;
```

上述查询将产生以下结果。

```sql
ID          NAME        SALARY
----------  ----------  ----------
1           Paul        20000.0
2           Allen       15000.0
3           Teddy       20000.0
4           Mark        65000.0
5           David       85000.0
6           Kim         45000.0
7           James       10000.0
```

## 设置输出列宽度

有时，您会遇到与`.mode 列`被截断输出相关的问题，这是由于要显示的列的默认宽度而发生的。您可以做的是，您可以使用`.width num, num....`命令设置列可显示的列宽度，如下所示 -

```shell
sqlite>.width 10, 20, 10
sqlite>SELECT * FROM COMPANY;
```

上面的`.width`命令将第一列宽度设置为 10，第二列宽度设置为 20，第三列宽度设置为 10。最后，上面的 `SELECT`语句将给出以下结果。

```sql
ID          NAME                  AGE         ADDRESS     SALARY
----------  --------------------  ----------  ----------  ----------
1           Paul                  32          California  20000.0
2           Allen                 25          Texas       15000.0
3           Teddy                 23          Norway      20000.0
4           Mark                  25          Rich-Mond   65000.0
5           David                 27          Texas       85000.0
6           Kim                   22          South-Hall  45000.0
7           James                 24          Houston     10000.0
```

## 架构信息

由于所有`点命令`都可以在 SQLite 提示符下使用，因此在使用 SQLite 编程时，您将使用以下带有`sqlite_master`表的 `SELECT`语句来列出数据库中创建的所有表。

```shell
sqlite> SELECT tbl_name FROM sqlite_master WHERE type = 'table';
```

假设您的 `testDB.db`中只有 COMPANY 表，这将产生以下结果。

```sql
tbl_name
COMPANY
```

您可以列出有关 COMPANY 表的完整信息，如下所示 -

```shell
sqlite> SELECT sql FROM sqlite_master WHERE type = 'table' AND tbl_name = 'COMPANY';
```

假设您的 `testDB.db`中只有 COMPANY 表，这将产生以下结果。

```sql
CREATE TABLE COMPANY(
   ID INT PRIMARY KEY     NOT NULL,
   NAME           TEXT    NOT NULL,
   AGE            INT     NOT NULL,
   ADDRESS        CHAR(50),
   SALARY         REAL
)
```