# Python PostgreSQL - 选择数据

您可以使用 `SELECT` 语句检索 PostgreSQL 中现有表的内容。在此语句中，您需要指定表的名称，并且它以表格格式返回其内容，称为结果集。

### 句法

以下是 PostgreSQL 中 `SELECT` 语句的语法 -

```sql
SELECT column1, column2, columnN FROM table_name;
```

### 例子

假设我们使用以下查询创建了一个名为 `CRICKETERS` 的表 -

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

以下 `SELECT` 查询从 `CRICKETERS` 表中检索 `FIRST_NAME`、`LAST_NAME` 和 `COUNTRY` 列的值。

```sql
postgres=# SELECT FIRST_NAME, LAST_NAME, COUNTRY FROM CRICKETERS;
first_name  | last_name  | country
------------+------------+-------------
Shikhar     | Dhawan     | India
Jonathan    | Trott      | SouthAfrica
Kumara      | Sangakkara | Srilanka
Virat       | Kohli      | India
Rohit       | Sharma     | India
(5 rows)
```

如果您想检索每条记录的所有列，您需要将列名替换为 `*`，如下所示 -

```sql
postgres=# SELECT * FROM CRICKETERS;
first_name  | last_name  | age | place_of_birth | country
------------+------------+-----+----------------+-------------
Shikhar     | Dhawan     | 33  | Delhi          | India
Jonathan    | Trott      | 38  | CapeTown       | SouthAfrica
Kumara      | Sangakkara | 41  | Matale         | Srilanka
Virat       | Kohli      | 30  | Delhi          | India
Rohit       | Sharma     | 32  | Nagpur         | India
(5 rows)
postgres=#
```

## 使用 python 检索数据

READ 对任何数据库的操作意味着从数据库中获取一些有用的信息。您可以使用 `psycopg2` 提供的 `fetch()` 方法从 PostgreSQL 获取数据。

`Cursor` 类提供了三种方法，即 `fetchall()`、`fetchmany()` 和 `fetchone()`，其中，

*   `fetchall()` 方法检索查询结果集中的所有行并将它们作为元组列表返回。（如果我们在检索几行后执行此操作，它将返回剩余的行）。
*   `fetchone()` 方法获取查询结果中的下一行并将其作为元组返回。
*   `fetchmany()` 方法与 `fetchone()` 类似，但它检索查询结果集中的下一组行，而不是单个行。

**注**- 结果集是使用游标对象查询表时返回的对象。

### 例子

以下Python程序连接到PostgreSQL的名为`mydb`的数据库并检索名为`EMPLOYEE`的表中的所有记录。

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

#Retrieving data
cursor.execute('''SELECT * from EMPLOYEE''')

#Fetching 1st row from the table
result = cursor.fetchone();
print(result)

#Fetching 1st row from the table
result = cursor.fetchall();
print(result)

#Commit your changes in the database
conn.commit()

#Closing the connection
conn.close()
```

### 输出

```python
('Ramya', 'Rama priya', 27, 'F', 9000.0)
[('Vinay', 'Battacharya', 20, 'M', 6000.0),
('Sharukh', 'Sheik', 25, 'M', 8300.0),
('Sarmista', 'Sharma', 26, 'F', 10000.0),
('Tripthi', 'Mishra', 24, 'F', 6000.0)]
```