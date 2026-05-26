# 创建索引

通过使用 Peewee ORM，可以定义一个模型，该模型将创建一个在单列以及多列上有索引的表。

根据 `Field` 属性定义，将唯一约束设置为 `True` 将在映射字段上创建索引。类似地，将 `index=True` 参数传递给字段构造函数也会在指定字段上创建索引。

在下面的示例中，我们在 `MyUser` 模型中有两个字段，其中 `username` 字段的唯一参数设置为 `True`，而 `email` 字段的 `index=True`。

```python
class MyUser(Model):
   username = CharField(unique=True)
   email = CharField(index=True)
   class Meta:
      database=db
      db_table='MyUser'
```

因此，SQLiteStudio 图形用户界面 (GUI) 显示创建的索引，如下所示 -

![SQLiteStudio图形用户界面](img/bd29b8cfc70061127976f07b81604a3a.png)

为了定义多列索引，我们需要在模型类定义内的 `Meta` 类中添加 `indexes` 属性。它是一个由 2 项元组组成的元组，一个元组对应一个索引定义。在每个 2 元素元组中，第一部分是字段名称的元组，第二部分设置为 `True` 以使其唯一，否则为 `False`。

我们使用两列唯一索引定义 `MyUser` 模型，如下所示 -

```python
class MyUser (Model):
   name=TextField()
   city=TextField()
   age=IntegerField()
   class Meta:
      database=db
      db_table='MyUser'
      indexes=(
         (('name', 'city'), True),
      )
```

因此，SQLiteStudio 显示索引定义如下图所示 -

![SQLite Studio 我的用户](img/c06d7011d973b64b87b75c3a78c20e88.png)

索引也可以在模型定义之外构建。

您还可以通过手动提供 SQL 帮助程序语句作为 `add_index()` 方法的参数来创建索引。

```python
MyUser.add_index(SQL('CREATE INDEX idx on MyUser(name);'))
```

使用 SQLite 时尤其需要上述方法。对于 MySQL 和 PostgreSQL，我们可以获取 `Index` 对象并通过 `add_index()` 方法使用它。

```python
ind=MyUser.index(MyUser.name)
MyUser.add_index(ind)
```