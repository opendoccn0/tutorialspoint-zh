# Python 和 MySQL - 数据排序示例

Python 使用`c.execute(q)`函数使用 sort by 语句从表中按排序顺序选择记录，其中 `c` 是游标，`q` 是要执行的选择查询。

## 句法

```python
# execute SQL query using execute() method.
cursor.execute(sql)

result = cursor.fetchall()

for record in result:
   print(record)
```

| 序号 | 参数及说明 |
| :--- | :--- |
| 1 | `$sql` 必需 - SQL 查询从表中选择记录并使用 sort by 语句进行排序。 |

## 例子

尝试以下示例，使用 sort by 语句从表中选择排序记录 -

将以下示例复制并粘贴为 `mysql_example.py` -

```python
#!/usr/bin/python

import MySQLdb

# Open database connection
db = MySQLdb.connect("localhost","root","root@123", "TUTORIALS")

# prepare a cursor object using cursor() method
cursor = db.cursor()

sql = "Select * from tutorials_tbl order by tutorial_title asc"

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

使用 python 执行 `mysql_example.py` 脚本并验证输出。

```
(1, 'HTML 5', 'Robert', datetime.date(2010, 2, 10))
(2, 'Java', 'Julie', datetime.date(2020, 12, 10))
(3, 'JQuery', 'Julie', datetime.date(2020, 5, 10))
```