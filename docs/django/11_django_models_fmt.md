# Django - 模型

模型是表示数据库中的表或集合的类，该类的每个属性都是表或集合的字段。模型在`app/models.py`中定义（在我们的示例中：`myapp/models.py`）

## 创建模型

以下是作为示例创建的`Dreamreal`模型 -

```python
from django.db import models

class Dreamreal(models.Model):

   website = models.CharField(max_length = 50)
   mail = models.CharField(max_length = 50)
   name = models.CharField(max_length = 50)
   phonenumber = models.IntegerField()

   class Meta:
      db_table = "dreamreal"

```

每个模型都继承自`django.db.models.Model`。

我们的类有4个属性（3个`CharField`和1个`IntegerField`），这些属性将是表字段。

具有`db_table`属性的`Meta`类允许我们定义实际的表或集合名称。Django自动命名表或集合：`myapp_modelName`。这个类将让您强制将表的名称更改为您喜欢的名称。

`django.db.models`中有更多字段类型，您可以在[`https://docs.djangoproject.com/en/1.5/ref/models/fields/#field-types`](https://docs.djangoproject.com/en/1.5/ref/models/fields/#field-types)上了解更多信息。

创建模型后，您将需要Django来生成实际的数据库 -

```bash
$python manage.py syncdb
```

### 操作数据（CRUD）

让我们创建一个“crudops”视图来看看如何对模型进行CRUD操作。我们的`myapp/views.py`将看起来像 -

`myapp/views.py`

```python
from myapp.models import Dreamreal
from django.http import HttpResponse

def crudops(request):
   #Creating an entry

   dreamreal = Dreamreal(
      website = "www.polo.com", mail = "sorex@polo.com", 
      name = "sorex", phonenumber = "002376970"
   )

   dreamreal.save()

   #Read ALL entries
   objects = Dreamreal.objects.all()
   res ='Printing all Dreamreal entries in the DB : <br>'

   for elt in objects:
      res += elt.name+"<br>"

   #Read a specific entry:
   sorex = Dreamreal.objects.get(name = "sorex")
   res += 'Printing One entry <br>'
   res += sorex.name

   #Delete an entry
   res += '<br> Deleting an entry <br>'
   sorex.delete()

   #Update
   dreamreal = Dreamreal(
      website = "www.polo.com", mail = "sorex@polo.com", 
      name = "sorex", phonenumber = "002376970"
   )

   dreamreal.save()
   res += 'Updating entry<br>'

   dreamreal = Dreamreal.objects.get(name = 'sorex')
   dreamreal.name = 'thierry'
   dreamreal.save()

   return HttpResponse(res)

```

### 其他数据处理

让我们探索可以对模型进行的其他操作。请注意，CRUD操作是在模型的实例上完成的，现在我们将直接使用代表模型的类。

让我们在`myapp/views.py`中创建一个“datamanipulation”视图

```python
from myapp.models import Dreamreal
from django.http import HttpResponse

def datamanipulation(request):
   res = ''

   #Filtering data:
   qs = Dreamreal.objects.filter(name = "paul")
   res += "Found : %s results<br>"%len(qs)

   #Ordering results
   qs = Dreamreal.objects.order_by("name")

   for elt in qs:
      res += elt.name + '<br>'

   return HttpResponse(res)

```

## 连接模型

Django ORM提供了3种链接模型的方法 -

我们在这里看到的第一个案例是一对多关系。正如您在上面的示例中所看到的，`Dreamreal`公司可以拥有多个在线网站。定义该关系是通过使用`django.db.models.ForeignKey`来完成的 -

`myapp/models.py`

```python
from django.db import models

class Dreamreal(models.Model):
   website = models.CharField(max_length = 50)
   mail = models.CharField(max_length = 50)
   name = models.CharField(max_length = 50)
   phonenumber = models.IntegerField()
   online = models.ForeignKey('Online', default = 1)

   class Meta:
      db_table = "dreamreal"

class Online(models.Model):
      domain = models.CharField(max_length = 30)

   class Meta:
      db_table = "online"

```

正如您在更新后的`myapp/models.py`中看到的，我们添加了`Online`模型并将其链接到我们的`Dreamreal`模型。

让我们通过`manage.py shell`检查所有这些是如何工作的 -

首先让我们创建一些公司（`Dreamreal`条目）以在Django shell中进行测试 -

```bash
$python manage.py shell
```

```python
>>> from myapp.models import Dreamreal, Online
>>> dr1 = Dreamreal()
>>> dr1.website = 'company1.com'
>>> dr1.name = 'company1'
>>> dr1.mail = 'contact@company1'
>>> dr1.phonenumber = '12345'
>>> dr1.save()
>>> dr2 = Dreamreal()
>>> dr1.website = 'company2.com'
>>> dr2.website = 'company2.com'
>>> dr2.name = 'company2'
>>> dr2.mail = 'contact@company2'
>>> dr2.phonenumber = '56789'
>>> dr2.save()

```

现在一些托管域 -

```python
>>> on1 = Online()
>>> on1.company = dr1
>>> on1.domain = "site1.com"
>>> on2 = Online()
>>> on2.company = dr1
>>> on2.domain = "site2.com"
>>> on3 = Online()
>>> on3.domain = "site3.com"
>>> dr2 = Dreamreal.objects.all()[2]
>>> on3.company = dr2
>>> on1.save()
>>> on2.save()
>>> on3.save()

```

从在线域访问托管公司的属性（`Dreamreal`条目）很简单 -

```python
>>> on1.company.name
```

如果我们想知道`Dreamreal`中一家公司托管的所有在线域名，我们将使用以下代码 -

```python
>>> dr1.online_set.all()
```

要获取`QuerySet`，请注意我们之前见过的所有操作方法（`filter`、`all`、`exclude`、`order_by`...）

您还可以访问链接模型属性以进行过滤操作，假设您想要获取`Dreamreal`名称包含“company”的所有在线域 -

```python
>>> Online.objects.filter(company__name__contains = 'company')
```

**注意** - SQL DB仅支持这种查询。它不适用于不存在联接并且有两个“_”的非关系数据库。

但这并不是链接模型的唯一方法，您还可以使用`OneToOneField`，这种链接可以保证两个对象之间的关系是唯一的。如果我们在上面的示例中使用`OneToOneField`，则意味着对于每个`Dreamreal`条目，只能有一个`Online`条目，反之亦然。

最后一个是表之间多对多关系的`ManyToManyField`。请注意，这些与基于SQL的数据库相关。