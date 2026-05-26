# Python 和 MySQL - Like 子句示例

***

Python 使用`c.execute(q)`函数使用 Like 语句有条件地从表中选择记录，其中`c`是游标，`q`是要执行的选择查询。

## 句法

```python
# execute SQL query using execute() method.
cursor.execute(sql)

result = cursor.fetchall()

for record in result:
   print(record)
```

| 先生。 | 参数及说明 |
| --- | --- |
| 1 | `$sql`必需 - 使用 Like 语句从表中选择记录的 SQL 查询。 |

## 例子

尝试以下示例，使用 Like 语句从表中选择记录 -

将以下示例复制并粘贴为`mysql_example.ty` -

```python
#!/usr/bin/python

import MySQLdb

# Open database connection
db = MySQLdb.connect("localhost","root","root@123", "TUTORIALS")

# prepare a cursor object using cursor() method
cursor = db.cursor()

sql = "Select * from tutorials_tbl Where tutorial_title like 'J%'"

# execute SQL query using execute() method.
cursor.execute(sql)

# fetch all records from cursor
result = cursor.fetchall()

# iterate result and print records
for record in result:
   print(record)

# disconnect from server
db.close()
```

## 输出

使用`python`执行`mysql_example.py`脚本并验证输出。

```
(6, 'Java', 'Julie', datetime.date(2020, 12, 10))
(7, 'JQuery', 'Julie', datetime.date(2020, 5, 10))
```