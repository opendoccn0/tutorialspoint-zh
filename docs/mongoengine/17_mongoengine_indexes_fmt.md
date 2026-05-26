# MongoEngine - 索引

索引集合可以加快查询处理速度。默认情况下，每个集合都会自动在 `_id` 字段上建立索引。此外，您可以在一个或多个字段上创建索引。

使用 `Compass`，我们可以非常轻松地建立索引。单击“索引”选项卡上的“创建索引”按钮，如下图所示：

![索引](img/8ed98c3c599b5614907a2e78ebde8033.png)

将出现一个对话框，如图所示。选择索引名称、要索引的字段、索引顺序（升序或降序）和其他选项。

![创建索引](img/32de63694b14430e583bd5d5aa225cc9.png)

## 在 MongoEngine 中创建索引

使用 `MongoEngine` 时，通过在 `Document` 类定义的 `meta` 字典中指定 `indexes` 键来创建索引。

`indexes` 属性的值是字段列表。在下面的示例中，我们要求 `student` 集合中的文档根据 `name` 字段建立索引。

```python
from mongoengine import *
con=connect('mydata')
class student(Document):
   name=StringField(required=True)
   course=StringField()
   meta = {'indexes':['name']}

s1=student()
s1.name='Avinash'
s1.course='DataScience'
s1.save()
s2=student()
s2.name='Anita'
s2.course='WebDesign'
s2.save()
```

默认情况下，索引顺序为升序。可以通过在前面添加 `+`（表示升序）或 `-`（表示降序）来指定顺序。

## 创建复合索引

要创建复合索引，请使用字段名称元组，可以选择附加 `+` 或 `-` 符号来指示排序顺序。

在下面的示例中，`student` 文档类包含 `name` 和 `course` 的复合索引的定义（注意 `course` 字段前面的 `-` 符号，这意味着索引是按 `name` 升序和按 `course` 降序构建的）。

```python
from mongoengine import *
con=connect('mydata')

class student(Document):
   name=StringField(required=True)
   course=StringField()
   meta = {'indexes':[('name','-course')]}

s1=student()
s1.name='Avinash'
s1.course='DataScience'
s1.save()
s2=student()
s2.name='Anita'
s2.course='WebDesign'
s2.save()
```

`MongoDB Compass` 将显示索引如下：

![指数价值](img/8ba080558dbe8d81f85f77ff36eadc4b.png)

## 索引选项

`indexes` 的值可能是各种选项的字典，如下所示：

| 选项 | 说明 |
| :--- | :--- |
| `fields` | 要索引的字段。 |
| `cls` | 如果 `allow_inheritance` 打开，您可以配置索引是否应该自动添加 `_cls` 字段。 |
| `sparse` | 索引是否应该稀疏。 |
| `unique` | 索引是否应该是唯一的。 |
| `expireAfterSeconds` | 通过设置时间（以秒为单位）自动使集合中的数据过期。 |
| `name` | 允许您指定索引的名称。 |
| `collation` | 允许创建不区分大小写的索引。 |

以下示例在 `name` 字段上创建索引，该索引将在 3600 秒后过期。

```python
from mongoengine import *
con=connect('mydata')

class student(Document):
   name=StringField(required=True)
   course=StringField()
   meta = {'indexes':[{
            'fields': ['name'],
            'expireAfterSeconds': 3600
           }
    ]
}
```

要指定文本索引，请在字段名称前添加 `$` 符号，对于散列索引，请使用 `#` 作为前缀。

## 管理索引

当文档添加到集合中时，会自动创建如此指定的索引。要禁用自动创建，请在 `meta` 属性中将 `auto_create_index` 设置为 `False`。

`Document` 类的 `list_indexes()` 方法，用于显示可用索引的列表。

```python
print (student.list_indexes())

[[('name', 1)], [('_id', 1)]]
```

要在 `meta` 字典中没有的字段上创建索引，请使用 `create_index()` 方法。以下代码将在 `course` 字段上创建索引：

```python
class student(Document):
    name=StringField(required=True)
    course=StringField()
    meta = {'indexes':[{
              'fields': ['name'],
              'expireAfterSeconds': 3600
            }
    ]}
student.create_index(['course'])
```