# TurboGears – 创建模型

## 添加学生模型

让我们添加一个学生模型，它将在我们的`sqlite`数据库中设置一个学生表。

## 编写模型文件

在路径`你好\你好\模型\学生.py`中，创建如下模型：

```python
from sqlalchemy import *
from sqlalchemy.orm import mapper, relation, relation, backref
from sqlalchemy import Table, ForeignKey, Column
from sqlalchemy.types import Integer, Unicode, DateTime

from hello.model import DeclarativeBase, metadata, DBSession
from datetime import datetime

class student(DeclarativeBase):
   __tablename__ = 'student'

   uid = Column(Integer, primary_key = True)
   name = Column(Unicode(20), nullable = False, default = '')
   city = Column(Unicode(20), nullable = False, default = '')
   address = Column(Unicode(100), nullable = False, default = '')
   pincode = Column(Unicode(10), nullable = False, default = '')
```

## 在应用中注册模型

现在将此模型添加到`__init__.py`内的`init_model()`函数中。该函数中已经包含了`auth`模型。在其下方添加我们的学生模型。

```python
# Import your model modules here.
from hello.model.auth import User, Group, Permission
from hello.model.student import student
```

## 初始化数据（可选）

如果您希望在设置模型时使用一些数据初始化表，请将其添加到`websetup`包中的`bootstrap.py`中。在`bootstrap()`函数中添加以下语句。

```python
s1 = model.student()
s1.name = 'M.V.Lathkar'
s1.city = 'Nanded'
s1.address = 'Shivaji Nagar'
s1.pincode = '431602'

model.DBSession.add(s1)
model.DBSession.flush()
transaction.commit()
```

## 运行初始化命令

通过运行`gearbox`的`setup-app`命令来初始化模型：

```bash
gearbox setup-app
```

`SQLAlchemy`的`Session`对象管理`ORM`对象的所有持久化操作。