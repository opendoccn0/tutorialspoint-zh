# TinyDB - 默认表

TinyDB提供了一个默认表，在其中自动保存和修改数据。我们还可以设置一个表作为默认表。基本查询、方法和操作将在该默认表上运行。在本章中，让我们看看如何查看数据库中的表以及如何将我们选择的表设置为默认表。

## 显示数据库中的表

要获取数据库中所有表的列表，请使用以下代码：

```python
from tinydb import TinyDB, Query
db = TinyDB("student.json")
db.tables()
```

它将产生以下输出：我们在“student.json”中有两个表，因此它将显示这两个表的名称：

```python
{'Student_Detail', '_default'}
```

输出显示我们的数据库中有两个表，一个是“Student_Detail”，另一个是“_default”。

## 显示默认表的值

如果您使用`all()`查询，它将显示默认表的内容：

```python
from tinydb import TinyDB
db = TinyDB("student.json")
db.all()
```

要显示“Student_Detail”表的内容，请使用以下查询：

```python
from tinydb import TinyDB
db = TinyDB("student.json")
print(db.table("Student_Detail").all())
```

它将显示“Student_Detail”表的内容：

```python
[{
   'roll_number': 1,
   'st_name': 'elen',
   'mark': 250,
   'subject': 'TinyDB',
   'address': 'delhi'
}]
```

## 设置默认表

您可以将您选择的表格设置为默认表格。为此，您需要使用以下代码：

```python
from tinydb import TinyDB
db = TinyDB("student.json")
db.default_table_name = "Student_Detail"
```

它将把“Student_Detail”表设置为我们数据库的默认表。