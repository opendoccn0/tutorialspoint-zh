# Python 和 MySQL - 创建表

Python 使用`c.execute(q)`函数创建一个表，其中`c`是光标，`q`是要执行的查询。

## 句法

```sql
# execute SQL query using execute() method.
cursor.execute(sql)
```

| 序号 | 参数及说明 |
| :--- | :--- |
| 1 | `$sql`必需 - 用于创建表的 SQL 查询。 |

## 例子

尝试以下示例来创建一个表 -

将以下示例复制并粘贴为`mysql_example.py` -

```python
#!/usr/bin/python

import MySQLdb

# Open database connection
db = MySQLdb.connect("localhost","root","root@123", "TUTORIALS")

# prepare a cursor object using cursor() method
cursor = db.cursor()

sql = """CREATE TABLE tutorials_tbl( 
            tutorial_id INT NOT NULL AUTO_INCREMENT,
            tutorial_title VARCHAR(100) NOT NULL,
            tutorial_author VARCHAR(40) NOT NULL,
            submission_date DATE,
            PRIMARY KEY ( tutorial_id )); """;

# execute SQL query using execute() method.
cursor.execute(sql)

print('tutorials_tbl created')

# disconnect from server
db.close()
```

## 输出

使用 python 执行`mysql_example.py`脚本并验证输出。

```
tutorials_tbl created
```