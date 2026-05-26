# Python SQLite - 删除表

您可以使用 `DROP TABLE` 语句删除整个表。您只需指定需要删除的表的名称即可。

## 句法

以下是 PostgreSQL 中 `DROP TABLE` 语句的语法：

```
DROP TABLE table_name;
```

## 例子

假设我们使用以下查询创建了两个名为 `CRICKETERS` 和 `EMPLOYEES` 的表：

```
sqlite> CREATE TABLE CRICKETERS (
   First_Name VARCHAR(255), Last_Name VARCHAR(255), Age int, 
   Place_Of_Birth VARCHAR(255), Country VARCHAR(255)
);
sqlite> CREATE TABLE EMPLOYEE(
   FIRST_NAME CHAR(20) NOT NULL, LAST_NAME CHAR(20), AGE INT, 
   SEX CHAR(1), INCOME FLOAT
);
sqlite>
```

现在，如果您使用`.tables`命令验证表列表，您可以在其中看到上面创建的表（列表），如下所示：

```
sqlite> .tables
CRICKETERS EMPLOYEE
sqlite>
```

以下语句从数据库中删除名为 `Employee` 的表：

```
sqlite> DROP table employee;
sqlite>
```

由于您已经删除了 `Employee` 表，因此如果您再次检索表列表，您只能观察到其中的一张表。

```
sqlite> .tables
CRICKETERS
sqlite>
```

如果您尝试再次删除 `Employee` 表，因为您已经删除了它，您将收到一条错误消息“没有这样的表”，如下所示：

```
sqlite> DROP table employee;
Error: no such table: employee
sqlite>
```

要解决此问题，可以将 `IF EXISTS` 子句与 `DELETE` 语句一起使用。如果表存在，则删除该表，否则跳过 `DELETE` 操作。

```
sqlite> DROP table IF EXISTS employee;
sqlite>
```

## 使用 Python 删除表

您可以在需要时删除表，使用 `MYSQL` 的 `DROP` 语句，但是在删除任何现有表时需要非常小心，因为删除表后丢失的数据将无法恢复。

### 例子

要使用 python 从 `SQLite3` 数据库中删除表，请调用游标对象上的`execute()`方法，并将 `drop` 语句作为参数传递给它。

```
import sqlite3
#Connecting to sqlite
conn = sqlite3.connect('example.db')

#Creating a cursor object using the cursor() method
cursor = conn.cursor()

#Doping EMPLOYEE table if already exists
cursor.execute("DROP TABLE emp")
print("Table dropped... ")

#Commit your changes in the database
conn.commit()

#Closing the connection
conn.close()
```

### 输出

```
Table dropped...
```