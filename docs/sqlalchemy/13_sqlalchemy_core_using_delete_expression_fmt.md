# 使用 DELETE 表达式

在上一章中，我们已经了解了`Update`表达式的作用。我们要学习的下一个表达式是`Delete`。

删除操作可以通过在目标表对象上运行`delete()`方法来实现，如以下语句所示 -

```python
stmt = students.delete()
```

对于`students`表，上面的代码行构造一个 SQL 表达式，如下所示 -

```sql
'DELETE FROM students'
```

但是，这将删除`students`表中的所有行。通常`DELETE`查询与`WHERE`子句指定的逻辑表达式相关联。以下语句显示参数的位置 -

```python
stmt = students.delete().where(students.c.id > 2)
```

生成的 SQL 表达式将具有一个绑定参数，该参数将在运行时执行语句时被替换。

```sql
'DELETE FROM students WHERE students.id > :id_1'
```

以下代码示例将从`students`表中删除姓氏为“Khanna”的行 -

```python
from sqlalchemy.sql.expression import update
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String
engine = create_engine('sqlite:///college.db', echo = True)

meta = MetaData()

students = Table(
   'students', meta,
   Column('id', Integer, primary_key = True),
   Column('name', String),
   Column('lastname', String),
)

conn = engine.connect()
stmt = students.delete().where(students.c.lastname == 'Khanna')
conn.execute(stmt)
s = students.select()
conn.execute(s).fetchall()
```

要验证结果，请刷新 SQLiteStudio 中的`Students`表的数据视图。