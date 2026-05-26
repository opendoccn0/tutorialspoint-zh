# FastAPI - Pydantic

## Pydantic 简介

`Pydantic`是一个用于数据解析和验证的 Python 库。它使用较新版本的 Python（版本 3.6 及以上）的类型提示机制，并在运行时验证类型。`Pydantic`定义了`BaseModel`类。它充当创建用户定义模型的基类。

## 基本用法

以下代码将`Student`类定义为基于`BaseModel`的模型。

```python
from typing import List
from pydantic import BaseModel
class Student(BaseModel):
   id: int
   name :str
   subjects: List[str] = []
```

`Student`类的属性是用类型提示声明的。请注意，`subjects`属性是`typing`模块中定义的列表类型和内置列表类型。

我们可以用具有匹配结构的字典填充`Student`类的对象，如下所示：

```python
>>> data = {
   'id': 1,
   'name': 'Ravikumar',
   'subjects': ["Eng", "Maths", "Sci"],
}
>>> s1=Student(**data)
>>> print (s1)
id=1 name='Ravikumar' subjects=['Eng', 'Maths', 'Sci']
>>> s1
Student(id=1, name='Ravikumar', subjects=['Eng', 'Maths', 'Sci'])
>>> s1.dict()
{'id': 1, 'name': 'Ravikumar', 'subjects': ['Eng', 'Maths', 'Sci']}
```

## 类型转换

`Pydantic`将尽可能自动转换数据类型。例如，即使字典中的`id`键被分配了数字的字符串表示形式（例如“123”），它也会将其强制转换为整数。但只要不可能，就会引发异常。

```python
>>> data = {
   'id': [1,2],
   'name': 'Ravikumar',
   'subjects': ["Eng", "Maths", "Sci"],
}
>>> s1=Student(**data)
Traceback (most recent call last):
   File "<pyshell#13>", line 1, in <module>
      s1=Student(**data)
   File "pydantic\main.py", line 406, in
pydantic.main.BaseModel.__init__
pydantic.error_wrappers.ValidationError: 1 validation error
for Student
id
   value is not a valid integer (type=type_error.integer)
```

## 使用 Field 进行验证

`Pydantic`还包含一个`Field`类来声明模型属性的元数据和验证规则。首先修改`Student`类以在“name”属性上应用字段类型，如下所示：

```python
from typing import List
from pydantic import BaseModel, Field
class Student(BaseModel):
   id: int
   name :str = Field(None, title="The description of the item", max_length=10)
   subjects: List[str] = []
```

填充数据，如下所示。这里的`name`超出了规定的`max_length`。`Pydantic`按预期抛出`ValidationError`。

```python
>>> data = {
   'id': 1,
   'name': 'Ravikumar Sharma',
   'subjects': ["Eng", "Maths", "Sci"],
}
>>> s1=Student(**data)
Traceback (most recent call last):
   File "<pyshell#28>", line 1, in <module>
      s1=Student(**data)
   File "pydantic\main.py", line 406, in
pydantic.main.BaseModel.__init__
pydantic.error_wrappers.ValidationError: 1 validation error for Student
name
   ensure this value has at most 10 characters
   (type=value_error.any_str.max_length; limit_value=10)
```

## 与其他库集成

`Pydantic`模型可用于与`SQLAlchemy`或`Peewee`等 ORM 模型进行映射。