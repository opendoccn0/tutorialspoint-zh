# TurboGears – 脚手架

* * *

Gearbox工具包包含scaffold命令，这对于快速创建TurboGears应用程序的新组件非常有用。通过变速箱的快速启动命令生成的应用程序在模型文件夹（model.py.template）中具有骨架模板，模板文件夹（template.html.template）和控制器文件夹（controller.py.template）。这些“.template”文件用作为应用程序创建新支架的基础

例如，为了创建一个名为 mymodel 的新模型，只需运行以下命令 -

```
gearbox scaffold model mymodel

```

此命令将生成 model/mymodel.py 并在其中定义 newmodel 类。

```
# -*- coding: utf-8 -*-
"""Mymodel model module."""
from sqlalchemy import *
from sqlalchemy import Table, ForeignKey, Column
from sqlalchemy.types import Integer, Unicode, DateTime, LargeBinary
from sqlalchemy.orm import relationship, backref
from hello.model import DeclarativeBase, metadata, DBSession

class Mymodel(DeclarativeBase):
   __tablename__ = 'mymodels'

   uid = Column(Integer, primary_key = True)
   data = Column(Unicode(255), nullable = False)

   user_id = Column(Integer, ForeignKey('tg_user.user_id'), index = True)
   user = relationship('User', uselist = False,
      backref = backref('mymodels',cascade = 'all, delete-orphan'))
   __all__ = ['Mymodel']

```

用户现在可以根据自己的要求对表结构进行修改，然后将其导入到**model/__init__.py**中，以使模型在应用程序中可用。

为了创建模型，可以通过以下命令同时创建一个处理模型的控制器类和一个索引页，所有这三个组件都可以创建。

```
gearbox scaffold model controller template mymodel

```

该命令将生成controllers\mymodel.py，其中正式定义了MymodelController 类。

```
# -*- coding: utf-8 -*-
"""Mymodel controller module"""

from tg import expose, redirect, validate, flash, url
# from tg.i18n import ugettext as _
# from tg import predicates

from hello.lib.base import BaseController
# from hello.model import DBSession

class MymodelController(BaseController):
   # Uncomment this line if your controller requires an authenticated user
   # allow_only = predicates.not_anonymous()

   @expose('hello.templates.mymodel')
   def index(self, **kw):
      return dict(page = 'mymodel-index')

```

要开始使用此控制器，请将其安装到应用程序 RootController 中以定义 MymodelController 的实例。在controllers\root.py 中添加这些行 -

```
From hello.controller.mymodel import MymodelController

class RootController(BaseController): mymodel = MymodelController()

```

还将在 templates 文件夹中创建模板脚手架 templates\mymodel.html。它将充当“/mymodel”URL 的索引页面。

模板文件夹中生成的**mymodel.html 文件**如下 -

```
<html xmlns = "http://www.w3.org/1999/xhtml"
   xmlns:py = "http://genshi.edgewall.org/"
   xmlns:xi = "http://www.w3.org/2001/XInclude">

   <xi:include href = "master.html" />

   <head>
      <title>Mymodel</title>
   </head>

   <body>
      <div class = "row">
         <div class = "col-md-12">
            <h2>Mymodel</h2>
            <p>Template page for Mymodel</p>
         </div>
      </div>
   </body>

</html>

```