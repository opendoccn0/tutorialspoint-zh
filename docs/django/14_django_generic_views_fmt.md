# Django - 通用视图

在某些情况下，正如我们之前所见，编写视图确实很繁重。想象一下您需要一个静态页面或列表页面。Django 提供了一种简单的方法来设置这些简单视图，称为通用视图。

与经典视图不同，通用视图是类而不是函数。Django 在 `django.views.generic` 中提供了一组通用视图类，每个通用视图都是这些类中的一个或从其中一个继承的类。

有 10 多个通用类 -

```python
>>> import django.views.generic
>>> dir(django.views.generic)

['ArchiveIndexView', 'CreateView', 'DateDetailView', 'DayArchiveView', 
   'DeleteView', 'DetailView', 'FormView', 'GenericViewError', 'ListView', 
   'MonthArchiveView', 'RedirectView', 'TemplateView', 'TodayArchiveView', 
   'UpdateView', 'View', 'WeekArchiveView', 'YearArchiveView', '__builtins__', 
   '__doc__', '__file__', '__name__', '__package__', '__path__', 'base', 'dates', 
   'detail', 'edit', 'list']
```

您可以将其用于通用视图。让我们看一些例子来看看它是如何工作的。

## 静态页面

让我们从 `static.html` 模板发布一个静态页面。

我们的 `static.html` -

```html
<html>
   <body> 
      This is a static page!!! 
   </body>
</html>
```

如果我们按照之前学过的方式这样做，我们就必须将 `myapp/views.py` 更改为 -

```python
from django.shortcuts import render

def static(request):
   return render(request, 'static.html', {})
```

和 `myapp/urls.py` 是 -

```python
from django.conf.urls import patterns, url

urlpatterns = patterns("myapp.views", url(r'^static/', 'static', name = 'static'),)
```

最好的方法是使用通用视图。为此，我们的 `myapp/views.py` 将变成 -

```python
from django.views.generic import TemplateView

class StaticView(TemplateView):
   template_name = "static.html"
```

我们的 `myapp/urls.py` 将是 -

```python
from myapp.views import StaticView
from django.conf.urls import patterns

urlpatterns = patterns("myapp.views", (r'^static/$', StaticView.as_view()),)
```

当访问 `/myapp/static` 时，你会得到 -

![静态页面](img/2863e88c3a744ba0243e9f489f74800f.png)

对于相同的结果，我们也可以执行以下操作 -

*   `views.py` 没有变化
*   将 `url.py` 文件更改为 -

```python
from django.views.generic import TemplateView
from django.conf.urls import patterns, url

urlpatterns = patterns("myapp.views",
   url(r'^static/',TemplateView.as_view(template_name = 'static.html')),)
```

可以看到，只需要更改第二种方法中的 `url.py` 文件即可。

### 列出并显示数据库中的数据

我们将列出 `Dreamreal` 模型中的所有条目。通过使用 `ListView` 通用视图类可以轻松完成此操作。编辑 `url.py` 文件并将其更新为 -

```python
from django.views.generic import ListView
from django.conf.urls import patterns, url

urlpatterns = patterns(
   "myapp.views", url(r'^dreamreals/', ListView.as_view(model = Dreamreal, 
      template_name = "dreamreal_list.html")),
)
```

此时需要注意的是，通用视图传递给模板的变量是 `object_list`。如果您想自己命名，则需要向 `as_view` 方法添加 `context_object_name` 参数。然后 `url.py` 将变成 -

```python
from django.views.generic import ListView
from django.conf.urls import patterns, url

urlpatterns = patterns("myapp.views",
   url(r'^dreamreals/', ListView.as_view(
      template_name = "dreamreal_list.html")),
      model = Dreamreal, context_object_name = ”dreamreals_objects” ,)
```

关联的模板将是 -

```html
{% extends "main_template.html" %}
{% block content %}
Dreamreals:<p>
{% for dr in object_list %}
{{dr.name}}</p>
{% endfor %}
{% endblock %}
```

访问 `/myapp/dreamreals/` 将产生以下页面 -

![列出并显示数据库中的数据](img/911251be6ca6e539b06596a143293337.png)