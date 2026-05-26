# Python PostgreSQL - 更新表

您可以使用 `UPDATE` 语句修改 PostgreSQL 中表的现有记录的内容。要更新特定行，您需要同时使用 `WHERE` 子句。

## 句法

以下是 PostgreSQL 中 `UPDATE` 语句的语法：

```sql
UPDATE table_name
SET column1 = value1, column2 = value2...., columnN = valueN
WHERE [condition];
```

## 例子

假设我们使用以下查询创建了一个名为 `CRICKETERS` 的表：

```sql
postgres=# CREATE TABLE CRICKETERS ( 
   First_Name VARCHAR(255), Last_Name VARCHAR(255), 
   Age int, Place_Of_Birth VARCHAR(255), Country VARCHAR(255)
);
CREATE TABLE
postgres=#
```

如果我们使用 `INSERT` 语句插入 5 条记录：

```sql
postgres=# insert into CRICKETERS values('Shikhar', 'Dhawan', 33, 'Delhi', 'India');
INSERT 0 1
postgres=# insert into CRICKETERS values('Jonathan', 'Trott', 38, 'CapeTown', 'SouthAfrica');
INSERT 0 1
postgres=# insert into CRICKETERS values('Kumara', 'Sangakkara', 41, 'Matale', 'Srilanka');
INSERT 0 1
postgres=# insert into CRICKETERS values('Virat', 'Kohli', 30, 'Delhi', 'India');
INSERT 0 1
postgres=# insert into CRICKETERS values('Rohit', 'Sharma', 32, 'Nagpur', 'India');
INSERT 0 1
```

以下语句修改了名字为 `Shikhar` 的板球运动员的年龄：

```sql
postgres=# UPDATE CRICKETERS SET AGE = 45 WHERE FIRST_NAME = 'Shikhar' ;
UPDATE 1
postgres=#
```

如果您检索 `FIRST_NAME` 为 `Shikhar` 的记录，您会发现年龄值已更改为 45：

```sql
postgres=# SELECT * FROM CRICKETERS WHERE FIRST_NAME = 'Shikhar';
first_name  | last_name | age | place_of_birth | country
------------+-----------+-----+----------------+---------
Shikhar     | Dhawan    | 45  | Delhi          | India
(1 row)
postgres=#
```

如果您没有使用 `WHERE` 子句，则所有记录的值都将被更新。以下 `UPDATE` 语句将 `CRICKETERS` 表中所有记录的年龄增加 1：

```sql
postgres=# UPDATE CRICKETERS SET AGE = AGE+1;
UPDATE 5
```

如果您使用 `SELECT` 命令检索表的内容，您可以看到更新的值如下：

```sql
postgres=# SELECT * FROM CRICKETERS;
first_name  | last_name  | age | place_of_birth | country
------------+------------+-----+----------------+-------------
Jonathan    | Trott      | 39  | CapeTown       | SouthAfrica
Kumara      | Sangakkara | 42  | Matale         | Srilanka
Virat       | Kohli      | 31  | Delhi          | India
Rohit       | Sharma     | 33  | Nagpur         | India
Shikhar     | Dhawan     | 46  | Delhi          | India
(5 rows)
```

## 使用 Python 更新记录

`psycopg2` 的游标类提供了一个名为 `execute()` 的方法。此方法接受查询作为参数并执行它。

因此，要使用 Python 将数据更新到 PostgreSQL 中的表中：

*   导入 `psycopg2` 包。
*   使用 `connect()` 方法创建连接对象，将用户名、密码、主机（可选默认值：`localhost`）和数据库（可选）作为参数传递给它。
*   通过将属性 `autocommit` 设置为 `True` 值来开启自动提交模式。
*   `psycopg2` 库的 `Connection` 类的 `cursor()` 方法返回一个游标对象。使用此方法创建游标对象。
*   然后，通过将 `UPDATE` 语句作为参数传递给 `execute()` 方法来执行它。

### 例子

以下 Python 代码更新 `Employee` 表的内容并检索结果：

```python
import psycopg2

#establishing the connection
conn = psycopg2.connect(
   database="mydb", user='postgres', password='password', host='127.0.0.1', port= '5432'
)

#Setting auto commit false
conn.autocommit = True

#Creating a cursor object using the cursor() method
cursor = conn.cursor()

#Fetching all the rows before the update
print("Contents of the Employee table: ")
sql = '''SELECT * from EMPLOYEE'''
cursor.execute(sql)
print(cursor.fetchall())

#Updating the records
sql = "UPDATE EMPLOYEE SET AGE = AGE + 1 WHERE SEX = 'M'"
cursor.execute(sql)
print("Table updated...... ")

#Fetching all the rows after the update
print("Contents of the Employee table after the update operation: ")
sql = '''SELECT * from EMPLOYEE'''
cursor.execute(sql)
print(cursor.fetchall())

#Commit your changes in the database
conn.commit()

#Closing the connection
conn.close()
```

### 输出

```
Contents of the Employee table:
[('Ramya', 'Rama priya', 27, 'F', 9000.0), 
   ('Vinay', 'Battacharya', 20, 'M', 6000.0), 
   ('Sharukh', 'Sheik', 25, 'M', 8300.0), 
   ('Sarmista', 'Sharma', 26, 'F', 10000.0), 
   ('Tripthi', 'Mishra', 24, 'F', 6000.0)]
Table updated......
Contents of the Employee table after the update operation:
[('Ramya', 'Rama priya', 27, 'F', 9000.0), 
   ('Sarmista', 'Sharma', 26, 'F', 10000.0), 
   ('Tripthi', 'Mishra', 24, 'F', 6000.0), 
   ('Vinay', 'Battacharya', 21, 'M', 6000.0), 
   ('Sharukh', 'Sheik', 26, 'M', 8300.0)]
```