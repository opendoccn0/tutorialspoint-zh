# Python PostgreSQL - 删除数据

* * *

您可以使用PostgreSQL数据库的**DELETE FROM**语句删除现有表中的记录。要删除特定记录，您需要配合使用 WHERE 子句。

### 句法

以下是 PostgreSQL 中 DELETE 查询的语法 -

```
DELETE FROM table_name [WHERE Clause]

```

### 例子

假设我们使用以下查询创建了一个名为 CRICKETERS 的表 -

```
postgres=# CREATE TABLE CRICKETERS ( 
   First_Name VARCHAR(255), Last_Name VARCHAR(255), Age int, 
   Place_Of_Birth VARCHAR(255), Country VARCHAR(255)
);
CREATE TABLE
postgres=#

```

如果我们使用 INSERT 语句插入 5 条记录：

```
postgres=# insert into CRICKETERS values ('Shikhar', 'Dhawan', 33, 'Delhi', 'India');
INSERT 0 1
postgres=# insert into CRICKETERS values ('Jonathan', 'Trott', 38, 'CapeTown', 'SouthAfrica');
INSERT 0 1
postgres=# insert into CRICKETERS values ('Kumara', 'Sangakkara', 41, 'Matale', 'Srilanka');
INSERT 0 1
postgres=# insert into CRICKETERS values ('Virat', 'Kohli', 30, 'Delhi', 'India');
INSERT 0 1
postgres=# insert into CRICKETERS values ('Rohit', 'Sharma', 32, 'Nagpur', 'India');
INSERT 0 1

```

以下语句删除姓氏为“Sangakkara”的板球运动员的记录。

```
postgres=# DELETE FROM CRICKETERS WHERE LAST_NAME = 'Sangakkara';
DELETE 1

```

如果使用 SELECT 语句检索表的内容，您只能看到 4 条记录，因为我们已经删除了 1 条记录。

```
postgres=# SELECT * FROM CRICKETERS;
 first_name | last_name | age | place_of_birth | country
------------+-----------+-----+----------------+-------------
Jonathan    |     Trott |  39 | CapeTown       | SouthAfrica
Virat       |     Kohli |  31 | Delhi          | India
Rohit       |    Sharma |  33 | Nagpur         | India
Shikhar     |    Dhawan |  46 | Delhi          | India

(4 rows)

```

如果执行不带 WHERE 子句的 DELETE FROM 语句，则指定表中的所有记录都将被删除。

```
postgres=# DELETE FROM CRICKETERS;
DELETE 4

```

由于您已删除所有记录，因此如果您尝试检索 CRICKETERS 表的内容，使用 SELECT 语句您将得到一个空结果集，如下所示 -

```
postgres=# SELECT * FROM CRICKETERS;
 first_name | last_name | age | place_of_birth | country
------------+-----------+-----+----------------+---------
(0 rows)

```

## 使用Python删除数据

psycopg2的游标类提供了一个名为execute()方法的方法。此方法接受查询作为参数并执行它。

因此，要使用 python 将数据插入 PostgreSQL 中的表中 -

*   导入***psycopg2***包。

*   ***使用connect()***方法创建连接对象，将用户名、密码、主机（可选默认值：localhost）和数据库（可选）作为参数传递给它。

*   ***通过将属性autocommit***设置为 false 值来关闭自动提交模式。

*   psycopg2库的***Connection***类的cursor **()**方法返回一个游标对象。使用此方法创建游标对象。

**   然后，通过将 DELETE 语句作为参数传递给execute() 方法来执行该语句。* 

 *### 例子

以下 Python 代码删除 EMPLOYEE 表中年龄值大于 25 的记录 -

```
import psycopg2
#establishing the connection
conn = psycopg2.connect(
   database="mydb", user='postgres', password='password', host='127.0.0.1', port= '5432'
)

#Setting auto commit false
conn.autocommit = True

#Creating a cursor object using the cursor() method
cursor = conn.cursor()

#Retrieving contents of the table
print("Contents of the table: ")
cursor.execute('''SELECT * from EMPLOYEE''')
print(cursor.fetchall())

#Deleting records
cursor.execute('''DELETE FROM EMPLOYEE WHERE AGE > 25''')

#Retrieving data after delete
print("Contents of the table after delete operation ")
cursor.execute("SELECT * from EMPLOYEE")
print(cursor.fetchall())

#Commit your changes in the database
conn.commit()

#Closing the connection
conn.close()

```

### 输出

```
Contents of the table:
[
   ('Ramya', 'Rama priya', 27, 'F', 9000.0), 
   ('Sarmista', 'Sharma', 26, 'F', 10000.0), 
   ('Tripthi', 'Mishra', 24, 'F', 6000.0), 
   ('Vinay', 'Battacharya', 21, 'M', 6000.0), 
   ('Sharukh', 'Sheik', 26, 'M', 8300.0)
]
Contents of the table after delete operation:
[  
   ('Tripthi', 'Mishra', 24, 'F', 6000.0), 
   ('Vinay', 'Battacharya', 21, 'M', 6000.0)
]

```*