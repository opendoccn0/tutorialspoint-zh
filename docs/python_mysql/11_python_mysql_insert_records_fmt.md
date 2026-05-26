# PHP 和 MySQL - 插入记录示例

Python 使用`c.execute(q)`函数在表中插入一条记录，其中`c`是游标，`q`是要执行的插入查询。

## 句法

```
# execute SQL query using execute() method.
cursor.execute(sql)

# commit the record
db.commit()

# get the row id for inserted record
print("ID:", cursor.lastrowid)

# print the number of records inserted
print(mycursor.rowcount, "records inserted.")
```

| 先生。 | 参数及说明 |
| --- | --- |
| 1 | `$sql`必需 - 用于在表中插入记录的 SQL 查询。 |

## 例子

尝试以下示例在表中插入记录 - 将以下示例复制并粘贴为`mysql_example.ty`：

```
#!/usr/bin/python

import MySQLdb

# Open database connection
db = MySQLdb.connect("localhost","root","root@123", "TUTORIALS")

# prepare a cursor object using cursor() method
cursor = db.cursor()

sql = """INSERT INTO tutorials_tbl
         (tutorial_title,tutorial_author, submission_date) 
         VALUES ('HTML 5', 'Robert', '2010-02-10'),
         ('Java', 'Julie', '2020-12-10'),
         ('JQuery', 'Julie', '2020-05-10')
         """

# execute SQL query using execute() method.
cursor.execute(sql)

# commit the record
db.commit()

# get the row id for inserted record
print("ID:", cursor.lastrowid)

# print the number of records inserted
print(cursor.rowcount, "records inserted.")

# disconnect from server
db.close()
```

## 输出

使用`python`执行`mysql_example.py`脚本并验证输出。

```
ID: 5
3 records inserted.
```