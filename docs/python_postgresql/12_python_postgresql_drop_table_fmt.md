# Python PostgreSQL - 删除表

您可以使用 `DROP TABLE` 语句从 PostgreSQL 数据库中删除表。

### 句法

以下是 PostgreSQL 中 `DROP TABLE` 语句的语法 -

```
DROP TABLE table_name;
```

### 例子

假设我们使用以下查询创建了两个名为 `CRICKETERS` 和 `EMPLOYEES` 的表 -

```
postgres=# CREATE TABLE CRICKETERS (
   First_Name VARCHAR(255), Last_Name VARCHAR(255), Age int,
   Place_Of_Birth VARCHAR(255), Country VARCHAR(255)
);
CREATE TABLE
postgres=#
postgres=# CREATE TABLE EMPLOYEE(
   FIRST_NAME CHAR(20) NOT NULL, LAST_NAME CHAR(20),
   AGE INT, SEX CHAR(1), INCOME FLOAT
);
CREATE TABLE
postgres=#
```

现在，如果您使用 `\dt` 命令验证表列表，您可以看到上面创建的表为 -

```
postgres=# \dt;
            List of relations
 Schema | Name       | Type  | Owner
--------+------------+-------+----------
 public | cricketers | table | postgres
 public | employee   | table | postgres
(2 rows)
postgres=#
```

以下语句从数据库中删除名为 `Employee` 的表 -

```
postgres=# DROP table employee;
DROP TABLE
```

由于您已经删除了 `Employee` 表，因此如果您再次检索表列表，您只能观察到其中的一张表。

```
postgres=# \dt;
            List of relations
Schema  | Name       | Type  | Owner
--------+------------+-------+----------
public  | cricketers | table | postgres
(1 row)

postgres=#
```

如果您尝试再次删除 `Employee` 表，因为您已经删除了它，您将收到一条错误消息“表不存在”，如下所示 -

```
postgres=# DROP table employee;
ERROR: table "employee" does not exist
postgres=#
```

要解决此问题，您可以将 `IF EXISTS` 子句与 `DELTE` 语句一起使用。如果表存在，则删除该表，否则跳过 `DLETE` 操作。

```
postgres=# DROP table IF EXISTS employee;
NOTICE: table "employee" does not exist, skipping
DROP TABLE
postgres=#
```

## 使用 Python 删除整个表

您可以在需要时使用 `DROP` 语句删除表。但删除任何现有表时需要非常小心，因为删除表后丢失的数据将无法恢复。

```
import psycopg2
#establishing the connection
conn = psycopg2.connect(database="mydb", user='postgres', password='password', host='127.0.0.1', port= '5432')

#Setting auto commit false
conn.autocommit = True

#Creating a cursor object using the cursor() method
cursor = conn.cursor()

#Doping EMPLOYEE table if already exists
cursor.execute("DROP TABLE emp")
print("Table dropped... ")

#Commit your changes in the database
conn.commit()

#Closing the connection
conn.close()
```

### 输出

```
#Table dropped...
```