# Python MySQL - 限制

在获取记录时，如果您想限制特定数量的记录，可以使用 MySQL 的 `LIMIT` 子句来实现。

### 例子

假设我们在 MySQL 中创建了一个名为 `EMPLOYEE` 的表：

```sql
mysql> CREATE TABLE EMPLOYEE(
   FIRST_NAME CHAR(20) NOT NULL,
   LAST_NAME CHAR(20),
   AGE INT,
   SEX CHAR(1),
   INCOME FLOAT
);
Query OK, 0 rows affected (0.36 sec)
```

如果我们使用 `INSERT` 语句插入 4 条记录：

```sql
mysql> INSERT INTO EMPLOYEE VALUES
   ('Krishna', 'Sharma', 19, 'M', 2000),
   ('Raj', 'Kandukuri', 20, 'M', 7000),
   ('Ramya', 'Ramapriya', 25, 'F', 5000),
   ('Mac', 'Mohan', 26, 'M', 2000);
```

以下 SQL 语句使用 `LIMIT` 子句检索 `EMPLOYEE` 表的前两条记录。

```sql
SELECT * FROM EMPLOYEE LIMIT 2;
+------------+-----------+------+------+--------+
| FIRST_NAME | LAST_NAME | AGE  | SEX  | INCOME |
+------------+-----------+------+------+--------+
| Krishna    | Sharma    | 19   | M    | 2000   |
| Raj        | Kandukuri | 20   | M    | 7000   |
+------------+-----------+------+------+--------+
2 rows in set (0.00 sec)
```

## 使用 Python 的限制子句

如果通过传递 `SELECT` 查询和 `LIMIT` 子句来调用游标对象上的 `execute()` 方法，则可以检索所需数量的记录。

要使用 Python 从 MySQL 数据库中删除表，请调用游标对象上的 `execute()` 方法，并将 `DROP` 语句作为参数传递给它。

### 例子

以下 Python 示例创建并填充名为 `EMPLOYEE` 的表，并使用 `LIMIT` 子句获取该表的前两条记录。

```python
import mysql.connector

#establishing the connection
conn = mysql.connector.connect(
   user='root', password='password', host='127.0.0.1', database='mydb')

#Creating a cursor object using the cursor() method
cursor = conn.cursor()

#Retrieving single row
sql = '''SELECT * from EMPLOYEE LIMIT 2'''

#Executing the query
cursor.execute(sql)

#Fetching the data
result = cursor.fetchall();
print(result)

#Closing the connection
conn.close()
```

### 输出

```python
[('Krishna', 'Sharma', 26, 'M', 2000.0), ('Raj', 'Kandukuri', 20, 'M', 7000.0)]
```

### 带偏移的限制

如果需要限制从第 n 条记录（不是第 1 条）开始的记录，可以使用 `OFFSET` 和 `LIMIT` 来实现。

```python
import mysql.connector

#establishing the connection
conn = mysql.connector.connect(
   user='root', password='password', host='127.0.0.1', database='mydb')

#Creating a cursor object using the cursor() method
cursor = conn.cursor()

#Retrieving single row
sql = '''SELECT * from EMPLOYEE LIMIT 2 OFFSET 2'''

#Executing the query
cursor.execute(sql)

#Fetching the data
result = cursor.fetchall();
print(result)

#Closing the connection
conn.close()
```

### 输出

```python
[('Ramya', 'Ramapriya', 29, 'F', 5000.0), ('Mac', 'Mohan', 26, 'M', 2000.0)]
```