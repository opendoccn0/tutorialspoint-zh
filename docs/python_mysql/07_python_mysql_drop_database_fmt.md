# Python 和 MySQL - 删除数据库示例

Python 使用`c.execute(q)`函数创建或删除 MySQL 数据库，其中`c`是游标，`q`是要执行的查询。

## 句法

```sql
# execute SQL query using execute() method.
cursor.execute(sql)
```

| 序号 | 参数及说明 |
| :--- | :--- |
| 1 | `$sql`必需 - 用于删除 MySQL 数据库的 SQL 查询。 |

## 例子

尝试以下示例来删除数据库 -

将以下示例复制并粘贴为`mysql_example.ty` -

```python
#!/usr/bin/python

import MySQLdb

# Open database connection
db = MySQLdb.connect("localhost","root","root@123")

# prepare a cursor object using cursor() method
cursor = db.cursor()

# execute SQL query using execute() method.
cursor.execute("DROP DATABASE TUTORIALS")

print('Database dropped');

# disconnect from server
db.close()
```

## 输出

使用 python 执行`mysql_example.py`脚本并验证输出。

```
Database dropped
```