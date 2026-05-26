# Python SQLite - 插入数据

您可以使用 `INSERT INTO` 语句将新行添加到 SQLite 的现有表中。在此，您需要指定表名、列名和值（与列名的顺序相同）。

### 句法

以下是 `INSERT` 语句的推荐语法：

```sql
INSERT INTO TABLE_NAME (column1, column2, column3,...columnN)
VALUES (value1, value2, value3,...valueN);
```

其中，`column1`、`column2`、`column3`... 是表的列名称，`value1`、`value2`、`value3`... 是需要插入表中的值。

### 例子

假设我们使用 `CREATE TABLE` 语句创建了一个名为 `CRICKETERS` 的表，如下所示：

```sql
sqlite> CREATE TABLE CRICKETERS (
   First_Name VARCHAR(255),
   Last_Name VARCHAR(255),
   Age int,
   Place_Of_Birth VARCHAR(255),
   Country VARCHAR(255)
);
sqlite>
```

以下 PostgreSQL 语句在上面创建的表中插入一行。

```sql
sqlite> insert into CRICKETERS 
   (First_Name, Last_Name, Age, Place_Of_Birth, Country) values
   ('Shikhar', 'Dhawan', 33, 'Delhi', 'India');
sqlite>
```

使用 `INSERT INTO` 语句插入记录时，如果您跳过任何列名称，则将插入该记录，并在您跳过的列处留下空格。

```sql
sqlite> insert into CRICKETERS 
   (First_Name, Last_Name, Country) values 
   ('Jonathan', 'Trott', 'SouthAfrica');
sqlite>
```

如果您传递的值的顺序与其在表中各自的列名称相同，您还可以将记录插入到表中而不指定列名称。

```sql
sqlite> insert into CRICKETERS values('Kumara', 'Sangakkara', 41, 'Matale', 'Srilanka');
sqlite> insert into CRICKETERS values('Virat', 'Kohli', 30, 'Delhi', 'India');
sqlite> insert into CRICKETERS values('Rohit', 'Sharma', 32, 'Nagpur', 'India');
sqlite>
```

将记录插入表后，您可以使用 `SELECT` 语句验证其内容，如下所示：

```sql
sqlite> select * from cricketers;
Shikhar  | Dhawan     | 33 | Delhi  | India
Jonathan | Trott      |    |        | SouthAfrica
Kumara   | Sangakkara | 41 | Matale | Srilanka
Virat    | Kohli      | 30 | Delhi  | India
Rohit    | Sharma     | 32 | Nagpur | India
sqlite>
```

## 使用python插入数据

将记录添加到 SQLite 数据库中的现有表：

*   导入 `sqlite3` 包。
*   通过将数据库名称作为参数传递给它，使用 `connect()` 方法创建连接对象。
*   `cursor()` 方法返回一个游标对象，您可以使用它与 SQLite3 进行通信。通过在（上面创建的）Connection 对象上调用 `cursor()` 方法来创建游标对象。
*   然后，通过将 `INSERT` 语句作为参数传递给游标对象，调用它的 `execute()` 方法。

### 例子

以下 python 示例将记录插入到名为 `EMPLOYEE` 的表中：

```python
import sqlite3

#Connecting to sqlite
conn = sqlite3.connect('example.db')

#Creating a cursor object using the cursor() method
cursor = conn.cursor()

# Preparing SQL queries to INSERT a record into the database.
cursor.execute('''INSERT INTO EMPLOYEE(
   FIRST_NAME, LAST_NAME, AGE, SEX, INCOME) VALUES 
   ('Ramya', 'Rama Priya', 27, 'F', 9000)''')

cursor.execute('''INSERT INTO EMPLOYEE(
   FIRST_NAME, LAST_NAME, AGE, SEX, INCOME) VALUES 
   ('Vinay', 'Battacharya', 20, 'M', 6000)''')

cursor.execute('''INSERT INTO EMPLOYEE(
   FIRST_NAME, LAST_NAME, AGE, SEX, INCOME) VALUES 
   ('Sharukh', 'Sheik', 25, 'M', 8300)''')

cursor.execute('''INSERT INTO EMPLOYEE(
   FIRST_NAME, LAST_NAME, AGE, SEX, INCOME) VALUES 
   ('Sarmista', 'Sharma', 26, 'F', 10000)''')

cursor.execute('''INSERT INTO EMPLOYEE(
   FIRST_NAME, LAST_NAME, AGE, SEX, INCOME) VALUES 
   ('Tripthi', 'Mishra', 24, 'F', 6000)''')

# Commit your changes in the database
conn.commit()
print("Records inserted........")

# Closing the connection
conn.close()
```

### 输出

```
Records inserted........
```