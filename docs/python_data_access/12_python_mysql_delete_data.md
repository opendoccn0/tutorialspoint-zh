# Python MySQL - 删除数据

* * *

要从 MySQL 表中删除记录，需要使用**DELETE FROM**语句。要删除特定记录，您需要配合使用 WHERE 子句。

### 句法

以下是 MYSQL 中 DELETE 查询的语法 -

```
DELETE FROM table_name [WHERE Clause]

```

### 例子

假设我们在 MySQL 中创建了一个名为 EMPLOYEES 的表：

```
mysql> CREATE TABLE EMPLOYEE(
   FIRST_NAME CHAR(20) NOT NULL,
   LAST_NAME CHAR(20),
   AGE INT,
   SEX CHAR(1),
   INCOME FLOAT
);
Query OK, 0 rows affected (0.36 sec)

```

如果我们使用 INSERT 语句插入 4 条记录：

```
mysql> INSERT INTO EMPLOYEE VALUES
   ('Krishna', 'Sharma', 19, 'M', 2000),
   ('Raj', 'Kandukuri', 20, 'M', 7000),
   ('Ramya', 'Ramapriya', 25, 'F', 5000),
   ('Mac', 'Mohan', 26, 'M', 2000);

```

以下 MySQL 语句删除 FIRST_NAME 为“Mac”的员工记录。

```
mysql> DELETE FROM EMPLOYEE WHERE FIRST_NAME = 'Mac';
Query OK, 1 row affected (0.12 sec)

```

如果你检索表的内容，你只能看到 3 条记录，因为我们已经删除了 1 条记录。

```
mysql> select * from EMPLOYEE;
+------------+-----------+------+------+--------+
| FIRST_NAME | LAST_NAME | AGE  | SEX  | INCOME |
+------------+-----------+------+------+--------+
| Krishna    | Sharma    | 20   | M    | 2000   |
| Raj        | Kandukuri | 21   | M    | 7000   |
| Ramya      | Ramapriya | 25   | F    | 5000   |
+------------+-----------+------+------+--------+
3 rows in set (0.00 sec)

```

如果执行不带 WHERE 子句的 DELETE 语句，则指定表中的所有记录都将被删除。

```
mysql> DELETE FROM EMPLOYEE;
Query OK, 3 rows affected (0.09 sec)

```

如果检索表的内容，您将得到一个空集，如下所示 -

```
mysql> select * from EMPLOYEE;
Empty set (0.00 sec)

```

## 使用python删除表的记录

当您想从数据库中删除某些记录时，需要执行 DELETE 操作。

删除表中的记录 -

*   导入***mysql.connector***包。

*   ***使用mysql.connector.connect()***方法创建一个连接对象，将用户名、密码、主机（可选默认值：localhost）和数据库（可选）作为参数传递给它。

*   通过对上面创建的连接对象调用***cursor()方法来创建游标对象。***

*   ***然后，通过将DELETE***语句作为参数传递给**execute()**方法来执行该语句。

### 例子

以下程序删除年龄超过 20 岁的 EMPLOYEE 的所有记录 -

```
import mysql.connector

#establishing the connection
conn = mysql.connector.connect(
   user='root', password='password', host='127.0.0.1', database='mydb')

#Creating a cursor object using the cursor() method
cursor = conn.cursor()

#Retrieving single row
print("Contents of the table: ")
cursor.execute("SELECT * from EMPLOYEE")
print(cursor.fetchall())

#Preparing the query to delete records
sql = "DELETE FROM EMPLOYEE WHERE AGE > '%d'" % (25)

try:
   # Execute the SQL command
   cursor.execute(sql)

   # Commit your changes in the database
   conn.commit()
except:
   # Roll back in case there is any error
   conn.rollback()

#Retrieving data
print("Contents of the table after delete operation ")
cursor.execute("SELECT * from EMPLOYEE")
print(cursor.fetchall())

#Closing the connection
conn.close()

```

### 输出

```
Contents of the table:
[('Krishna', 'Sharma', 22, 'M', 2000.0), 
   ('Raj', 'Kandukuri', 23, 'M', 7000.0), 
   ('Ramya', 'Ramapriya', 26, 'F', 5000.0), 
   ('Mac', 'Mohan', 20, 'M', 2000.0), 
   ('Ramya', 'Rama priya', 27, 'F', 9000.0)]

Contents of the table after delete operation:
[('Krishna', 'Sharma', 22, 'M', 2000.0), 
   ('Raj', 'Kandukuri', 23, 'M', 7000.0), 
   ('Mac', 'Mohan', 20, 'M', 2000.0)]

```