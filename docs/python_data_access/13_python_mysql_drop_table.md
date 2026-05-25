# Python MySQL - 删除表

* * *

**您可以使用DROP TABLE**语句删除整个表。您只需指定需要删除的表的名称即可。

### 句法

以下是 MySQL 中 DROP TABLE 语句的语法 -

```
DROP TABLE table_name;

```

### 例子

在删除表之前，使用 SHOW TABLES 语句获取表列表，如下所示 -

```
mysql> SHOW TABLES;
+-----------------+
| Tables_in_mydb  |
+-----------------+
| contact         |
| cricketers_data |
| employee        |
| sample          |
| tutorials       |
+-----------------+
5 rows in set (0.00 sec)

```

以下语句从数据库中完全删除名为sample的表 -

```
mysql> DROP TABLE sample;
Query OK, 0 rows affected (0.29 sec)

```

由于我们已经从MySQL中删除了名为sample的表，因此如果您再次获取表列表，您将在其中找不到表名sample。

```
mysql> SHOW TABLES;
+-----------------+
| Tables_in_mydb  |
+-----------------+
| contact         |
| cricketers_data |
| employee        |
| tutorials       |
+-----------------+
4 rows in set (0.00 sec)

```

## 使用 python 删除表

您可以在需要时删除表，使用MYSQL的DROP语句，但是在删除任何现有表时需要非常小心，因为删除表后丢失的数据将无法恢复。

要使用 python 从 MYSQL 数据库中删除表，请调用游标对象上的**execute()方法，并将 drop 语句作为参数传递给它。**

### 例子

下表从数据库中删除名为 EMPLOYEE 的表。

```
import mysql.connector

#establishing the connection conn = mysql.connector.connect(
   user='root', password='password', host='127.0.0.1', database='mydb'
)

#Creating a cursor object using the cursor() method 
cursor = conn.cursor()

#Retrieving the list of tables print("List of tables in the database: ") 
   cursor.execute("SHOW Tables") print(cursor.fetchall())

#Doping EMPLOYEE table if already exists cursor.execute
   ("DROP TABLE EMPLOYEE") print("Table dropped... ")

#Retrieving the list of tables print(
   "List of tables after dropping the EMPLOYEE table: ") 
   cursor.execute("SHOW Tables") print(cursor.fetchall())

#Closing the connection conn.close()

```

### 输出

```
List of tables in the database:
[('employee',), ('employeedata',), ('sample',), ('tutorials',)]
Table dropped...
List of tables after dropping the EMPLOYEE table:
[('employeedata',), ('sample',), ('tutorials',)]

```

### 仅当表存在时才删除表

如果您尝试删除数据库中不存在的表，则会出现错误：

```
mysql.connector.errors.ProgrammingError: 1051 (42S02): 
   Unknown table 'mydb.employee'

```

您可以通过在删除之前验证表是否存在（将 IF EXISTS 添加到 DELETE 语句）来防止此错误。

```
import mysql.connector

#establishing the connection
conn = mysql.connector.connect(
   user='root', password='password', host='127.0.0.1', database='mydb')

#Creating a cursor object using the cursor() method
cursor = conn.cursor()

#Retrieving the list of tables
print("List of tables in the database: ")
cursor.execute("SHOW Tables")
print(cursor.fetchall())

#Doping EMPLOYEE table if already exists
cursor.execute("DROP TABLE IF EXISTS EMPLOYEE")
print("Table dropped... ")

#Retrieving the list of tables
print("List of tables after dropping the EMPLOYEE table: ")
cursor.execute("SHOW Tables")
print(cursor.fetchall())

#Closing the connection
conn.close()

```

### 输出

```
List of tables in the database:
[('employeedata',), ('sample',), ('tutorials',)]
Table dropped...
List of tables after dropping the EMPLOYEE table:
[('employeedata',), ('sample',),
('tutorials',)]

```