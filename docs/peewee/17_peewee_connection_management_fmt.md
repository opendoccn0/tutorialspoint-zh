# Peewee - 连接管理

默认情况下，使用设置为 `True` 的 `autoconnect` 参数创建数据库对象。相反，为了以编程方式管理数据库连接，它最初设置为 `False`。

```
db = SqliteDatabase("mydatabase", autoconnect=False)
```

数据库类具有 `connect()` 方法，可与服务器上存在的数据库建立连接。

```
db.connect()
```

始终建议在执行的操作结束时关闭连接。

```
db.close()
```

如果您尝试打开一个已经打开的连接，Peewee 会引发 `OperationError`。

```
>>> db.connect()
True
>>> db.connect()
Traceback (most recent call last):
   File "<stdin>", line 1, in <module>
   File "c:\peewee\lib\site-packages\peewee.py", line 3031, in connect
      raise OperationalError('Connection already opened.')
peewee.OperationalError: Connection already opened.
```

为了避免此错误，请使用 `reuse_if_open=True` 作为 `connect()` 方法的参数。

```
>>> db.connect(reuse_if_open=True)
False
```

在已经关闭的连接上调用 `close()` 不会导致错误。但是，您可以使用 `is_closed()` 方法检查连接是否已关闭。

```
>>> if db.is_closed() == True:
...     db.connect()
...
True
>>>
```

也可以使用数据库对象作为 `context_manager`，而不是最终显式调用 `db.close()`。

```
from peewee import *

db = SqliteDatabase('mydatabase.db', autoconnect=False)

class User(Model):
    user_id = TextField(primary_key=True)
    name = TextField()
    age = IntegerField()
    class Meta:
        database = db
        db_table = 'User'

with db:
    db.connect()
    db.create_tables([User])
```