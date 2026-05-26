# Python MySQL - 排序依据

## ORDER BY 子句

使用 `SELECT` 查询获取数据时，您可以使用 `OrderBy` 子句按所需顺序（升序或降序）对结果进行排序。默认情况下，该子句按升序对结果进行排序，如果需要按降序排列，则需要显式使用 `DESC`。

### 句法

以下是 `SELECT` 列列表的语法：

```sql
SELECT column1, column2,.. columnN
FROM table_name
[WHERE condition]
[ORDER BY column1, column2,.. columnN] [ASC | DESC];
```

### 例子

假设我们在 MySQL 中创建了一个名为 `EMPLOYEES` 的表：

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

以下语句按年龄升序检索 `EMPLOYEE` 表的内容。

```sql
mysql> SELECT * FROM EMPLOYEE ORDER BY AGE;
+------------+-----------+------+------+--------+
| FIRST_NAME | LAST_NAME | AGE  | SEX  | INCOME |
+------------+-----------+------+------+--------+
| Krishna    | Sharma    |   19 | M    |   2000 |
| Raj        | Kandukuri |   20 | M    |   7000 |
| Ramya      | Ramapriya |   25 | F    |   5000 |
| Mac        | Mohan     |   26 | M    |   2000 |
+------------+-----------+------+------+--------+
4 rows in set (0.04 sec)
```

您还可以使用 `DESC` 按降序检索数据：

```sql
mysql> SELECT * FROM EMPLOYEE ORDER BY FIRST_NAME, INCOME DESC;
+------------+-----------+------+------+--------+
| FIRST_NAME | LAST_NAME | AGE  | SEX  | INCOME |
+------------+-----------+------+------+--------+
| Krishna    | Sharma    |   19 | M    |   2000 |
| Mac        | Mohan     |   26 | M    |   2000 |
| Raj        | Kandukuri |   20 | M    |   7000 |
| Ramya      | Ramapriya |   25 | F    |   5000 |
+------------+-----------+------+------+--------+
4 rows in set (0.00 sec)
```

## 使用 Python 的 ORDER BY 子句

要按特定顺序检索表的内容，请对游标对象调用 `execute()` 方法，并将 `SELECT` 语句和 `ORDER BY` 子句作为参数传递给它。

### 例子

在下面的示例中，我们将创建一个包含 `name` 和 `Employee` 的表，填充该表，并使用 `ORDER BY` 子句按年龄（升序）顺序检索其记录。

```python
import mysql.connector

# establishing the connection
conn = mysql.connector.connect(
   user='root', password='password', host='127.0.0.1', database='mydb')

# Creating a cursor object using the cursor() method
cursor = conn.cursor()

# Doping EMPLOYEE table if already exists.
cursor.execute("DROP TABLE IF EXISTS EMPLOYEE")
sql = '''CREATE TABLE EMPLOYEE(
   FIRST_NAME CHAR(20) NOT NULL,
   LAST_NAME CHAR(20),
   AGE INT,
   SEX CHAR(1),
   INCOME FLOAT
)'''
cursor.execute(sql)

# Populating the table
insert_stmt = "INSERT INTO EMPLOYEE (FIRST_NAME, LAST_NAME, AGE, SEX, INCOME) VALUES (%s, %s, %s, %s, %s)"

data = [('Krishna', 'Sharma', 26, 'M', 2000),
   ('Raj', 'Kandukuri', 20, 'M', 7000),
   ('Ramya', 'Ramapriya', 29, 'F', 5000),
   ('Mac', 'Mohan', 26, 'M', 2000)]
cursor.executemany(insert_stmt, data)
conn.commit()

# Retrieving specific records using the ORDER BY clause
cursor.execute("SELECT * from EMPLOYEE ORDER BY AGE")
print(cursor.fetchall())

# Closing the connection
conn.close()
```

### 输出

```python
[('Raj', 'Kandukuri', 20, 'M', 7000.0),
 ('Krishna', 'Sharma', 26, 'M', 2000.0),
 ('Mac', 'Mohan', 26, 'M', 2000.0),
 ('Ramya', 'Ramapriya', 29, 'F', 5000.0)]
```

以同样的方式，您可以使用 `ORDER BY` 子句按降序从表中检索数据。

### 例子

```python
import mysql.connector

# establishing the connection
conn = mysql.connector.connect(
   user='root', password='password', host='127.0.0.1', database='mydb')

# Creating a cursor object using the cursor() method
cursor = conn.cursor()

# Retrieving specific records using the ORDER BY clause
cursor.execute("SELECT * from EMPLOYEE ORDER BY INCOME DESC")
print(cursor.fetchall())

# Closing the connection
conn.close()
```

### 输出

```python
[('Raj', 'Kandukuri', 20, 'M', 7000.0),
 ('Ramya', 'Ramapriya', 29, 'F', 5000.0),
 ('Krishna', 'Sharma', 26, 'M', 2000.0),
 ('Mac', 'Mohan', 26, 'M', 2000.0)]
```