# Django - 发送电子邮件

Django 附带了一个现成且易于使用的轻引擎来发送电子邮件。与 Python 类似，您只需要导入 `smtplib`。在 Django 中，你只需要导入 `django.core.mail`。要开始发送电子邮件，请编辑项目 `settings.py` 文件并设置以下选项：

*   `EMAIL_HOST` - smtp 服务器。
*   `EMAIL_HOST_USER` - smtp 服务器的登录凭据。
*   `EMAIL_HOST_PASSWORD` - smtp 服务器的密码凭据。
*   `EMAIL_PORT` - smtp 服务器端口。
*   `EMAIL_USE_TLS` 或 `_SSL` - 如果安全连接则为 `True`。

## 发送简单的电子邮件

让我们创建一个 `sendSimpleEmail` 视图来发送简单的电子邮件。

```python
from django.core.mail import send_mail
from django.http import HttpResponse

def sendSimpleEmail(request,emailto):
   res = send_mail("hello paul", "comment tu vas?", "paul@polo.com", [emailto])
   return HttpResponse('%s'%res)
```

这是 `send_mail` 参数的详细信息：

*   `subject` - 电子邮件主题。
*   `message` - 电子邮件正文。
*   `from_email` - 来自的电子邮件。
*   `recipient_list` - 接收者的电子邮件地址列表。
*   `fail_silently` - Bool，如果 `False` `send_mail` 将在发生错误时引发异常。
*   `auth_user` - 如果未在 `settings.py` 中设置，则用户登录。
*   `auth_password` - 如果未在 `settings.py` 中设置，则为用户密码。
*   `connection` - 电子邮件后端。
*   `html_message` - （Django 1.7 中的新功能）如果存在，电子邮件将是多部分/替代的。

让我们创建一个 URL 来访问我们的视图：

```python
from django.conf.urls import patterns, url

urlpatterns = patterns('myapp.views', url(r'^simpleemail/(?P<emailto>
   [\w.%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,4})/', 
   'sendSimpleEmail' , name = 'sendSimpleEmail'),)
```

因此，当访问 `/myapp/simpleemail/polo@gmail.com` 时，您将看到以下页面：

![发送简单的电子邮件](img/7dcb1b629ff74046a4f7532afe666501.png)

## 使用 send_mass_mail 发送多封邮件

该方法返回成功发送的消息数。这与 `send_mail` 相同，但需要一个额外的参数；`datatuple`，我们的 `sendMassEmail` 视图将是：

```python
from django.core.mail import send_mass_mail
from django.http import HttpResponse

def sendMassEmail(request,emailto):
   msg1 = ('subject 1', 'message 1', 'polo@polo.com', [emailto1])
   msg2 = ('subject 2', 'message 2', 'polo@polo.com', [emailto2])
   res = send_mass_mail((msg1, msg2), fail_silently = False)
   return HttpResponse('%s'%res)
```

让我们创建一个 URL 来访问我们的视图：

```python
from django.conf.urls import patterns, url

urlpatterns = patterns('myapp.views', url(r'^massEmail/(?P<emailto1>
   [\w.%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,4})/(?P<emailto2>
   [\w.%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,4})', 'sendMassEmail' , name = 'sendMassEmail'),)
```

访问 `/myapp/massemail/polo@gmail.com/sorex@gmail.com/` 时，我们得到：

![发送多封邮件](img/7e9f7b839f35cce5cc39494d6806debc.png)

`send_mass_mail` 参数详细信息是：

*   `datatuple` - 每个元素类似于 `(subject, message, from_email, recipient_list)` 的元组。
*   `fail_silently` - Bool，如果 `False` `send_mail` 将在发生错误时引发异常。
*   `auth_user` - 如果未在 `settings.py` 中设置，则用户登录。
*   `auth_password` - 如果未在 `settings.py` 中设置，则为用户密码。
*   `connection` - 电子邮件后端。

如上图所示，两条消息已成功发送。

**注意** - 在此示例中，我们使用 Python smtp 调试服务器，您可以使用以下命令启动：

```bash
$python -m smtpd -n -c DebuggingServer localhost:1025
```

这意味着您发送的所有电子邮件都将打印在标准输出上，并且虚拟服务器在 `localhost:1025` 上运行。

## 使用 mail_admins 和 mail_managers 方法向管理员和经理发送电子邮件

这些方法将电子邮件发送给在 `settings.py` 文件的 `ADMINS` 选项中定义的站点管理员，以及在 `settings.py` 文件的 `MANAGERS` 选项中定义的站点管理员。让我们假设我们的 `ADMINS` 和 `MANAGERS` 选项如下所示：

`ADMINS` = (('polo', 'polo@polo.com'),)

`MANAGERS` = (('popoli', 'popoli@polo.com'),)

```python
from django.core.mail import mail_admins
from django.http import HttpResponse

def sendAdminsEmail(request):
   res = mail_admins('my subject', 'site is going down.')
   return HttpResponse('%s'%res)
```

上面的代码将向 `ADMINS` 部分中定义的每个管理员发送一封电子邮件。

```python
from django.core.mail import mail_managers
from django.http import HttpResponse

def sendManagersEmail(request):
   res = mail_managers('my subject 2', 'Change date on the site.')
   return HttpResponse('%s'%res)
```

上面的代码将向 `MANAGERS` 部分中定义的每个经理发送一封电子邮件。

参数详细信息：

*   `subject` - 电子邮件主题。
*   `message` - 电子邮件正文。
*   `fail_silently` - Bool，如果 `False` `send_mail` 将在发生错误时引发异常。
*   `connection` - 电子邮件后端。
*   `html_message` - （Django 1.7 中的新功能）如果存在，电子邮件将是多部分/替代的。

## 发送 HTML 电子邮件

在 Django >= 1.7 中发送 HTML 消息非常简单：

```python
from django.core.mail import send_mail
from django.http import HttpResponse

def sendHTMLEmail(request):
   res = send_mail("hello paul", "comment tu vas?", "paul@polo.com", 
         ["polo@gmail.com"], html_message="<strong>Comment tu vas?</strong>")
   return HttpResponse('%s'%res)
```

这将生成一封多部分/替代电子邮件。

但对于 Django < 1.7 来说，发送 HTML 消息是通过 `django.core.mail.EmailMessage` 类完成的，然后在对象上调用 `send`。

让我们创建一个 `sendHTMLEmail` 视图来发送 HTML 电子邮件。

```python
from django.core.mail import EmailMessage
from django.http import HttpResponse

def sendHTMLEmail(request , emailto):
   html_content = "<strong>Comment tu vas?</strong>"
   email = EmailMessage("my subject", html_content, "paul@polo.com", [emailto])
   email.content_subtype = "html"
   res = email.send()
   return HttpResponse('%s'%res)
```

`EmailMessage` 类创建的参数详细信息：

*   `subject` - 电子邮件主题。
*   `body` - HTML 格式的电子邮件正文。
*   `from_email` - 来自的电子邮件。
*   `to` - 接收者的电子邮件地址列表。
*   `bcc` - “密件抄送”接收者的电子邮件地址列表。
*   `connection` - 电子邮件后端。

让我们创建一个 URL 来访问我们的视图：

```python
from django.conf.urls import patterns, url

urlpatterns = patterns('myapp.views', url(r'^htmlemail/(?P<emailto>
   [\w.%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,4})/', 
   'sendHTMLEmail' , name = 'sendHTMLEmail'),)
```

当访问 `/myapp/htmlemail/polo@gmail.com` 时，我们得到：

![发送 HTML 电子邮件](img/9e010e14ca8311869814369dbfed8850.png)

## 发送带附件的电子邮件

这是通过使用 `EmailMessage` 对象上的 `attach` 方法来完成的。

发送带有附件的电子邮件的视图将是：

```python
from django.core.mail import EmailMessage
from django.http import HttpResponse

def sendEmailWithAttach(request, emailto):
   html_content = "Comment tu vas?"
   email = EmailMessage("my subject", html_content, "paul@polo.com", [emailto])
   email.content_subtype = "html"

   fd = open('manage.py', 'r')
   email.attach('manage.py', fd.read(), 'text/plain')

   res = email.send()
   return HttpResponse('%s'%res)
```

有关附加参数的详细信息：

*   `filename` - 要附加的文件的名称。
*   `content` - 要附加的文件的内容。
*   `mimetype` - 附件的内容 mime 类型。