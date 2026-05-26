# Peewee - 约束

***

约束是对可以放入字段中的可能值施加的限制。其中一个约束就是主键。当字段定义中指定`primary_key=True`时，每行只能存储唯一值——相同的字段值不能在另一行中重复。

如果字段不是主键，仍然可以限制它在表中存储`唯一`值。字段构造函数也有`constraints`参数。

以下示例对年龄字段应用`CHECK`约束。

```python
class MyUser (Model):
   name=TextField()
   city=TextField()
   age=IntegerField(constraints=[Check('name<10')])
   class Meta:
      database=db
      db_table='MyUser'
```

这将生成以下数据定义语言（DDL）表达式 -

```sql
CREATE TABLE MyUser (
   id INTEGER NOT NULL
   PRIMARY KEY,
   name TEXT NOT NULL,
   city TEXT NOT NULL,
   age INTEGER NOT NULL
   CHECK (name < 10)
);
```

因此，如果年龄<10的新行将导致错误。

```python
MyUser.create(name="Rajesh", city="Mumbai",age=9)
peewee.IntegrityError: CHECK constraint failed: MyUser
```

在字段定义中，我们还可以使用`DEFAULT`约束，如以下城市字段定义所示。

```python
city=TextField(constraints=[SQL("DEFAULT 'Mumbai'")])
```

因此，可以在有或没有明确的城市值的情况下构建模型对象。如果不使用，城市字段将填充默认值 – 孟买。