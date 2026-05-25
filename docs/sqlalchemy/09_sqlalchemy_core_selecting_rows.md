# SQLAlchemy 核心 - 选择行

* * *

在本章中，我们将讨论在表对象中选择行的概念。

表对象的 select() 方法使我们能够**构造 SELECT 表达式**。

```
s = students.select()

```

选择对象**通过 str(s) 函数转换为 SELECT 查询，**如下所示 -

```
'SELECT students.id, students.name, students.lastname FROM students'

```

我们可以使用这个选择对象作为连接对象的execute()方法的参数，如下面的代码所示 -

```
result = conn.execute(s)

```

当执行上述语句时，Python shell 会回显以下等效的 SQL 表达式 -

```
SELECT students.id, students.name, students.lastname
FROM students

```

结果变量相当于 DBAPI 中的游标。**我们现在可以使用fetchone() 方法**获取记录。

```
row = result.fetchone()

```

表中所有选定的行都可以通过**for 循环**打印，如下所示 -

```
for row in result:
   print (row)

```

打印学生表中所有行的完整代码如下所示 -

```
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String
engine = create_engine('sqlite:///college.db', echo = True)
meta = MetaData()

students = Table(
   'students', meta, 
   Column('id', Integer, primary_key = True), 
   Column('name', String), 
   Column('lastname', String), 
)

s = students.select()
conn = engine.connect()
result = conn.execute(s)

for row in result:
   print (row)

```

Python shell 中显示的输出如下 -

```
(1, 'Ravi', 'Kapoor')
(2, 'Rajiv', 'Khanna')
(3, 'Komal', 'Bhandari')
(4, 'Abdul', 'Sattar')
(5, 'Priya', 'Rajhans')

```

**SELECT 查询的 WHERE 子句可以通过使用Select.where()**来应用。例如，如果我们想显示 id >2 的行

```
s = students.select().where(students.c.id>2)
result = conn.execute(s)

for row in result:
   print (row)

```

这里的**c 属性是 column 的别名**。以下输出将显示在 shell 上 -

```
(3, 'Komal', 'Bhandari')
(4, 'Abdul', 'Sattar')
(5, 'Priya', 'Rajhans')

```

这里，我们要注意的是，select对象也可以通过sqlalchemy.sql模块中的select()函数来获取。select() 函数需要表对象作为参数。

```
from sqlalchemy.sql import select
s = select([users])
result = conn.execute(s)

```