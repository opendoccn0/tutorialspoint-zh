# Peewee - 用户定义的运算符

* * *

Peewee 有**Expression**类，借助它我们可以在 Peewee 的运算符列表中添加任何自定义运算符。表达式的构造函数需要三个参数：左操作数、运算符和右操作数。

```
op=Expression(left, operator, right)

```

使用 Expression 类，我们定义一个**mod()**函数，它接受左和右参数以及“%”作为运算符。

```
from peewee import Expression # the building block for expressions

def mod(lhs, rhs):
   return Expression(lhs, '%', rhs)

```

## 例子

我们可以在 SELECT 查询中使用它来获取 Contacts 表中具有偶数 id 的记录列表。

```
from peewee import *
db = SqliteDatabase('mydatabase.db')

class BaseModel(Model):
   class Meta:
      database = db

class Contacts(BaseModel):
   RollNo = IntegerField()
   Name = TextField()
   City = TextField()

db.create_tables([Contacts])

from peewee import Expression # the building block for expressions

def mod(lhs, rhs):
   return Expression(lhs,'%', rhs)
qry=Contacts.select().where (mod(Contacts.id,2)==0)
print (qry.sql())
for q in qry:
   print (q.id, q.Name, q.City)

```

此代码将发出以下由字符串表示的 SQL 查询 -

```
('SELECT "t1"."id", "t1"."RollNo", "t1"."Name", "t1"."City" FROM "contacts" AS "t1" WHERE (("t1"."id" % ?) = ?)', [2, 0])

```

## 输出

因此，输出如下 -

```
2  Amar Delhi
4  Leena Nasik
6  Hema Nagpur
8  John Delhi
10 Raja Nasik

```