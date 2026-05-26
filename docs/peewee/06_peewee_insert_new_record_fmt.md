# Peewee - 插入新记录

在 Peewee 中，有多个命令可以在表中添加新记录。我们已经使用了 `Model` 实例的 `save()` 方法。

```python
rec1=User(name="Rajesh", age=21)
rec1.save()
```

`Peewee.Model` 类还有一个 `create()` 方法，用于创建一个新实例并将其数据添加到表中。

```python
User.create(name="Kiran", age=19)
```

除此之外，`Model` 还具有 `insert()` 作为构造 SQL 插入查询对象的类方法。`Query` 对象的 `execute()` 方法执行在基础表中添加一行。

```python
q = User.insert(name='Lata', age=20)
q.execute()
```

查询对象是一个等效的 INSERT query。`q.sql()` 返回查询字符串。

```python
print (q.sql())
('INSERT INTO "User" ("name", "age") VALUES (?, ?)', ['Lata', 20])
```

这是演示上述插入记录方式的使用的完整代码。

```python
from peewee import *
db = SqliteDatabase('mydatabase.db')
class User (Model):
   name=TextField()
   age=IntegerField()
   class Meta:
      database=db
      db_table='User'

db.create_tables([User])
rec1=User(name="Rajesh", age=21)
rec1.save()
a=User(name="Amar", age=20)
a.save()
User.create(name="Kiran", age=19)
q = User.insert(name='Lata', age=20)
q.execute()
db.close()
```

我们可以在 SQLiteStudio GUI 中验证结果。

![SQLite Studio 图形用户界面](img/a365f87adadc877533e168fba4cde217.png)

## 批量插入

为了一次使用表中的多行，Peewee 提供了两种方法：`bulk_create` 和 `insert_many`。

### insert_many()

`insert_many()` 方法使用字典对象列表生成等效的 INSERT 查询，每个字典对象都具有一个对象的字段值对。

```python
rows=[{"name":"Rajesh", "age":21}, {"name":"Amar", "age":20}]
q=User.insert_many(rows)
q.execute()
```

在这里，`q.sql()` 也返回 INSERT 查询字符串，如下所示：

```python
print (q.sql())
('INSERT INTO "User" ("name", "age") VALUES (?, ?), (?, ?)', ['Rajesh', 21, 'Amar', 20])
```

### bulk_create()

此方法采用一个列表参数，其中包含映射到表的模型的一个或多个未保存的实例。

```python
a=User(name="Kiran", age=19)
b=User(name='Lata', age=20)
User.bulk_create([a,b])
```

以下代码使用这两种方法来执行批量插入操作。

```python
from peewee import *
db = SqliteDatabase('mydatabase.db')
class User (Model):
   name=TextField()
   age=IntegerField()
   class Meta:
      database=db
      db_table='User'

db.create_tables([User])
rows=[{"name":"Rajesh", "age":21}, {"name":"Amar", "age":20}]
q=User.insert_many(rows)
q.execute()
a=User(name="Kiran", age=19)
b=User(name='Lata', age=20)
User.bulk_create([a,b])
db.close()
```