# Python MySQL - 创建表

`CREATE TABLE` 语句用于在 MYSQL 数据库中创建表。在这里，您需要指定表的名称以及每列的定义（名称和数据类型）。

### 句法

以下是在 MySQL 中创建表的语法 -

```sql
CREATE TABLE table_name(
   column1 datatype,
   column2 datatype,
   column3 datatype,
   .....
   columnN datatype,
);
```

### 例子

以下查询在 MySQL 中创建一个名为 `EMPLOYEE` 的表，其中包含五列，即 `FIRST_NAME`、`LAST_NAME`、`AGE`、`SEX` 和 `INCOME`。

```sql
mysql> CREATE TABLE EMPLOYEE(
   FIRST_NAME CHAR(20) NOT NULL,
   LAST_NAME CHAR(20),
   AGE INT,
   SEX CHAR(1),
   INCOME FLOAT
);
Query OK, 0 rows affected (0.42 sec)
```

`DESC` 语句给出指定表的描述。使用它，您可以验证表是否已创建，如下所示 -

```sql
mysql> Desc Employee;
+------------+----------+------+-----+---------+-------+
| Field      | Type     | Null | Key | Default | Extra |
+------------+----------+------+-----+---------+-------+
| FIRST_NAME | char(20) | NO   |     | NULL    |       |
| LAST_NAME  | char(20) | YES  |     | NULL    |       |
| AGE        | int(11)  | YES  |     | NULL    |       |
| SEX        | char(1)  | YES  |     | NULL    |       |
| INCOME     | float    | YES  |     | NULL    |       |
+------------+----------+------+-----+---------+-------+
5 rows in set (0.07 sec)
```

## 使用 python 在 MySQL 中创建表

名为 `execute()` 的方法（在游标对象上调用）接受两个变量 -
*   表示要执行的查询的字符串值。
*   可选的 `args` 参数，可以是元组或列表或字典，表示查询的参数（占位符的值）。

它返回一个整数值，表示受查询影响的行数。

建立数据库连接后，您可以通过将 `CREATE TABLE` 查询传递给 `execute()` 方法来创建表。

简而言之，使用 python 创建表的步骤如下：
*   导入 `mysql.connector` 包。
*   使用 `mysql.connector.connect()` 方法创建一个连接对象，将用户名、密码、主机（可选默认值：`localhost`）和数据库（可选）作为参数传递给它。
*   通过对上面创建的连接对象调用 `cursor()` 方法来创建游标对象。
*   然后，通过将 `CREATE TABLE` 语句作为参数传递给 `execute()` 方法来执行该语句。

### 例子

以下示例在数据库 `mydb` 中创建一个名为 `Employee` 的表。

```python
import mysql.connector

#establishing the connection
conn = mysql.connector.connect(
   user='root', password='password', host='127.0.0.1', database='mydb'
)

#Creating a cursor object using the cursor() method
cursor = conn.cursor()

#Dropping EMPLOYEE table if already exists.
cursor.execute("DROP TABLE IF EXISTS EMPLOYEE")

#Creating table as per requirement
sql ='''CREATE TABLE EMPLOYEE(
   FIRST_NAME CHAR(20) NOT NULL,
   LAST_NAME CHAR(20),
   AGE INT,
   SEX CHAR(1),
   INCOME FLOAT
)'''
cursor.execute(sql)

#Closing the connection
conn.close()
```