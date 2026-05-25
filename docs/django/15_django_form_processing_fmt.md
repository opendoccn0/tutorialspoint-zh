# Django - 表单处理

在 Django 中创建表单与创建模型非常相似。同样，我们只需要继承 Django 类，类属性将是表单字段。让我们在 myapp 文件夹中添加一个`forms.py`文件来包含我们的应用程序表单。我们将创建一个登录表单。

**myapp/forms.py**

```python
#-*- coding: utf-8 -*-
from django import forms

class LoginForm(forms.Form):
   user = forms.CharField(max_length = 100)
   password = forms.CharField(widget = forms.PasswordInput())
```

如上所示，字段类型可以采用“widget”参数进行 html 渲染；在我们的例子中，我们希望隐藏而不是显示密码。Django 中还存在许多其他小部件：用于日期的`DateInput`、用于复选框的`CheckboxInput`等。

## 在视图中使用表单

HTTP 请求有两种：GET 和 POST。在 Django 中，作为参数传递给视图的请求对象有一个名为“method”的属性，其中设置了请求的类型，并且可以通过`request.POST`字典访问通过 POST 传递的所有数据。

让我们在 myapp/views.py 中创建一个登录视图 -

```python
#-*- coding: utf-8 -*-
from myapp.forms import LoginForm

def login(request):
   username = "not logged in"

   if request.method == "POST":
      #Get the posted form
      MyLoginForm = LoginForm(request.POST)

      if MyLoginForm.is_valid():
         username = MyLoginForm.cleaned_data['username']
   else:
      MyLoginForm = LoginForm()

   return render(request, 'loggedin.html', {"username" : username})
```

该视图将显示通过`loggedin.html`发布的登录表单的结果。为了测试它，我们首先需要登录表单模板。我们将其命名为`login.html`。

```html
<html>
   <body>

      <form name = "form" action = "{% url "myapp.views.login" %}" 
            method = "POST" >{% csrf_token %}

         <div style = "max-width:470px;">
            <center> 
               <input type = "text" style = "margin-left:20%;" 
                  placeholder = "Identifiant" name = "username" />
            </center>
         </div>

         <br>

         <div style = "max-width:470px;">
            <center>
               <input type = "password" style = "margin-left:20%;" 
                  placeholder = "password" name = "password" />
            </center>
         </div>

         <br>

         <div style = "max-width:470px;">
            <center>
               <button style = "border:0px; background-color:#4285F4; margin-top:8%;
                  height:35px; width:80%;margin-left:19%;" type = "submit" 
                  value = "Login" >
                  <strong>Login</strong>
               </button>
            </center>
         </div>

      </form>

   </body>
</html>
```

该模板将显示一个登录表单并将结果发布到上面的登录视图。您可能已经注意到模板中的标签，这只是为了防止您网站上的跨站请求伪造（CSRF）攻击。

```html
{% csrf_token %}
```

一旦我们有了登录模板，我们就需要在表单处理后呈现的`login.html`模板。

```html
<html>
   <body>
      You are : <strong>{{username}}</strong>
   </body>
</html>
```

现在，我们只需要一对 URL 即可开始：`myapp/urls.py`

```python
from django.conf.urls import patterns, url
from django.views.generic import TemplateView

urlpatterns = patterns('myapp.views',
   url(r'^connection/',TemplateView.as_view(template_name = 'login.html')),
   url(r'^login/', 'login', name = 'login'))
```

当访问“/myapp/connection”时，我们将得到以下呈现的`login.html`模板 -

![登录 HTML 模板](img/0e6ddf9c206c62b041e1dc77062f64d2.png)

在表格帖子上，表格有效。在我们的例子中，请确保填写这两个字段，您将得到 -

![表单验证](img/dd7399c83c59ed6255fc988e410dd87d.png)

如果您的用户名是 polo，并且您忘记了密码。您将收到以下消息 -

![表单无效消息](img/966c112d3444866e4bf51dfd7a474a97.png)

### 使用我们自己的表单验证

在上面的示例中，验证表单时 -

```python
MyLoginForm.is_valid()
```

我们只使用 Django 自表单验证引擎，在我们的例子中只是确保字段是必填的。现在让我们尝试确保尝试登录的用户作为 Dreamreal 条目出现在我们的数据库中。为此，将`myapp/forms.py`更改为 -

```python
#-*- coding: utf-8 -*-
from django import forms
from myapp.models import Dreamreal

class LoginForm(forms.Form):
   user = forms.CharField(max_length = 100)
   password = forms.CharField(widget = forms.PasswordInput())

   def clean_message(self):
      username = self.cleaned_data.get("username")
      dbuser = Dreamreal.objects.filter(name = username)

      if not dbuser:
         raise forms.ValidationError("User does not exist in our db!")
      return username
```

现在，在调用`is_valid`方法后，仅当用户位于我们的数据库中时，我们才会获得正确的输出。如果您想检查表单的字段，只需添加一个以“clean_”开头的方法，然后将您的字段名称添加到表单类中。引发`forms.ValidationError`很重要。