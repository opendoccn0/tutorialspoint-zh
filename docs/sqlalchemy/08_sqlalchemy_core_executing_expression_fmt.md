# SQLAlchemy 核心 - 执行表达式

在上一章中，我们学习了 SQL 表达式。在本章中，我们将研究这些表达式的执行。

## 连接数据库
为了执行生成的 SQL 表达式，我们必须**获取一个表示主动签出的 DBAPI 连接资源的连接对象**，然后**提供表达式对象，**如下面的代码所示。

```python
conn = engine.connect()
```

## 执行插入操作
以下 `insert()` 对象可用于 `execute()` 方法 -

```python
ins = students.insert().values(name = 'Ravi', lastname = 'Kapoor')
result = conn.execute(ins)
```

控制台显示 SQL 表达式的执行结果如下 -

```
INSERT INTO students (name, lastname) VALUES (?, ?)
('Ravi', 'Kapoor')
COMMIT
```

以下是显示使用 SQLAlchemy 核心技术执行 INSERT 查询的完整片段 -

```python
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String
engine = create_engine('sqlite:///college.db', echo = True)
meta = MetaData()

students = Table(
   'students', meta, 
   Column('id', Integer, primary_key = True), 
   Column('name', String), 
   Column('lastname', String), 
)

ins = students.insert()
ins = students.insert().values(name = 'Ravi', lastname = 'Kapoor')
conn = engine.connect()
result = conn.execute(ins)
```

可以通过使用 SQLite Studio 打开数据库来验证结果，如下图所示 -

![SQLite工作室](img/58fc3fecdac328a2e6d465a3ea86dc9f.png)

## 获取插入主键
结果变量称为 [`ResultProxy`](https://docs.sqlalchemy.org/en/latest/core/connections.html#sqlalchemy.engine.ResultProxy) **对象**。它类似于 DBAPI 游标对象。**我们可以使用ResultProxy.inserted_primary_key**获取有关从我们的语句生成的主键值的信息，如下所示 -

```python
result.inserted_primary_key
[1]
```

## 批量插入
要使用 DBAPI 的 `executeMany()` 方法发出多次插入，我们可以发送一个字典列表，每个字典包含一组不同的要插入的参数。

```python
conn.execute(students.insert(), [
   {'name':'Rajiv', 'lastname' : 'Khanna'},
   {'name':'Komal','lastname' : 'Bhandari'},
   {'name':'Abdul','lastname' : 'Sattar'},
   {'name':'Priya','lastname' : 'Rajhans'},
])
```

这反映在表格的数据视图中，如下图所示 -

![表数据视图](img/43931ec8c6559065361de7636b5137a0.png)