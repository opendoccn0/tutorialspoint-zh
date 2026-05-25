# Python MySQL - 插入数据

* * *

**您可以使用INSERT INTO**语句向 MySQL 的现有表添加新行。在此，您需要指定表名、列名和值（与列名的顺序相同）。

### 句法

以下是MySQL的INSERT INTO语句的语法。

```
INSERT INTO TABLE_NAME (column1, column2,column3,...columnN)
VALUES (value1, value2, value3,...valueN);

```

### 例子

以下查询将一条记录插入名为 EMPLOYEE 的表中。

```
INSERT INTO EMPLOYEE(FIRST_NAME, LAST_NAME, AGE, SEX, INCOME) VALUES ('
   Mac', 'Mohan', 20, 'M', 2000
);

```

您可以在插入操作后使用 SELECT 语句验证表的记录：

```
mysql> select * from Employee;
+------------+-----------+------+------+--------+
| FIRST_NAME | LAST_NAME | AGE  | SEX  | INCOME |
+------------+-----------+------+------+--------+
| Mac        | Mohan     | 20   | M    | 2000   | 
+------------+-----------+------+------+--------+
1 row in set (0.00 sec)

```

并不强制指定列名，如果您以与表列相同的顺序传递记录的值，则可以执行不带列名的 SELECT 语句，如下所示 -

```
INSERT INTO EMPLOYEE VALUES ('Mac', 'Mohan', 20, 'M', 2000);

```

## 使用python向MySQL表中插入数据

execute **()**方法（在游标对象上调用）接受查询作为参数并执行给定的查询。要插入数据，需要将 MySQL INSERT 语句作为参数传递给它。

```
cursor.execute("""INSERT INTO EMPLOYEE(FIRST_NAME, LAST_NAME, AGE, SEX, INCOME) 
   VALUES ('Mac', 'Mohan', 20, 'M', 2000)""")

```

使用 python 将数据插入 MySQL 的表中 -

*   导入***mysql.connector***包。

*   ***使用mysql.connector.connect()***方法创建一个连接对象，将用户名、密码、主机（可选默认值：localhost）和数据库（可选）作为参数传递给它。

*   通过在上面创建的连接对象上调用cursor ***()方法来创建游标对象***

*   ***然后，通过将INSERT***语句作为参数传递给**execute()**方法来执行该语句。

### 例子

以下示例执行 SQL INSERT 语句以将记录插入 EMPLOYEE 表 -

```
import mysql.connector

#establishing the connection
conn = mysql.connector.connect(
   user='root', password='password', host='127.0.0.1', database='mydb')

#Creating a cursor object using the cursor() method
cursor = conn.cursor()

# Preparing SQL query to INSERT a record into the database.
sql = """INSERT INTO EMPLOYEE(
   FIRST_NAME, LAST_NAME, AGE, SEX, INCOME)
   VALUES ('Mac', 'Mohan', 20, 'M', 2000)"""

try:
   # Executing the SQL command
   cursor.execute(sql)

   # Commit your changes in the database
   conn.commit()

except:
   # Rolling back in case of error
   conn.rollback()

# Closing the connection
conn.close()

```

### 动态插入值

您还可以使用“%s”代替MySQL 的**INSERT**查询中的值，并将值作为列表传递给它们，如下所示 -

```
cursor.execute("""INSERT INTO EMPLOYEE VALUES ('Mac', 'Mohan', 20, 'M', 2000)""", 
   ('Ramya', 'Ramapriya', 25, 'F', 5000))

```

### 例子

以下示例动态地将记录插入到 Employee 表中。

```
import mysql.connector

#establishing the connection
conn = mysql.connector.connect(
   user='root', password='password', host='127.0.0.1', database='mydb')

#Creating a cursor object using the cursor() method
cursor = conn.cursor()

# Preparing SQL query to INSERT a record into the database.
insert_stmt = (
   "INSERT INTO EMPLOYEE(FIRST_NAME, LAST_NAME, AGE, SEX, INCOME)"
   "VALUES (%s, %s, %s, %s, %s)"
)
data = ('Ramya', 'Ramapriya', 25, 'F', 5000)

try:
   # Executing the SQL command
   cursor.execute(insert_stmt, data)

   # Commit your changes in the database
   conn.commit()

except:
   # Rolling back in case of error
   conn.rollback()

print("Data inserted")

# Closing the connection
conn.close()

```

### 输出

```
Data inserted

```