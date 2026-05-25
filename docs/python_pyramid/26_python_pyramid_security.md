# Python Pyramid - 安全

* * *

Pyramid 的声明式安全系统确定当前用户的身份并验证用户是否有权访问某些资源。安全策略可以阻止用户调用视图。在调用任何视图之前，授权系统使用请求中的凭据来确定是否允许访问。

安全策略被定义为一个类，它借助**Pyramid.安全**模块中定义的以下方法来控制用户访问 -

*   **forget(request)** - 此方法返回适合“忘记”当前经过身份验证的用户拥有的凭据集的标头元组。它通常用在视图函数体内。

*   **Remember(request, userid)** - 此方法返回请求响应的标头元组序列。它们适合使用当前安全策略“记住”一组凭据，例如用户 ID。在视图函数体内的常见用法可能如下所示。

**经过身份验证的用户的访问由该模块中的Allowed**和**Denied**类的对象控制。

为了实现身份、记住和忘记机制的功能，Pyramid 提供了在**pyramid.authentication**模块中定义的以下**辅助**类-

 ***   **SessionAuthenticationHelper** - 将用户 ID 存储在会话中。

*   **AuthTktCookieHelper** - 使用“auth Ticket”cookie 存储用户 ID。

我们还可以使用**extract_http_basic_credentials()**函数通过 HTTP 基本身份验证检索用户凭据。

要在 WSGI 环境中从 REMOTE_USER 检索用户 ID，可以使用**request.environ.get('REMOTE_USER') 。**

## 例子

现在让我们借助以下示例来学习如何实施安全策略。本例的“development.ini”如下 -

```
[app:main]
use = egg:tutorial
pyramid.reload_templates = true
pyramid.includes = pyramid_debugtoolbar
hello.secret = a12b

[server:main]
use = egg:waitress#main
listen = localhost:6543

```

然后，我们在以下保存为**security.py**的 Python 代码中编写安全策略类-

```
from pyramid.authentication import AuthTktCookieHelper
USERS = {'admin': 'admin', 'manager': 'manager'}
class SecurityPolicy:
   def __init__(self, secret):
      self.authtkt = AuthTktCookieHelper(secret=secret)
   def identity(self, request):
      identity = self.authtkt.identify(request)
      if identity is not None and identity['userid'] in USERS:
      return identity
   def authenticated_userid(self, request):
      identity = self.identity(request)
      if identity is not None:
         return identity['userid']
   def remember(self, request, userid, **kw):
      return self.authtkt.remember(request, userid, **kw)
   def forget(self, request, **kw):
      return self.authtkt.forget(request, **kw)

```

**我们的包文件夹中的__init__.py**文件定义了以下配置。上面定义的安全策略类是通过Configurator类的**set_security_policy()**方法添加到配置中的。三个路由 - 主页、登录和注销 - 已添加到配置中。

```
from pyramid.config import Configurator
from .security import SecurityPolicy

def main(global_config, **settings):
   config = Configurator(settings=settings)
   config.include('pyramid_chameleon')
   config.set_security_policy(
      SecurityPolicy(
         secret=settings['hello.secret'],
      ),
   )
   config.add_route('home', '/')
   config.add_route('login', '/login')
   config.add_route('logout', '/logout')
   config.scan('.views')
   return config.make_wsgi_app()

```

在views.py中定义了与上述路由对应的三个视图。

```
from pyramid.httpexceptions import HTTPFound
from pyramid.security import remember, forget

from pyramid.view import view_config, view_defaults
from .security import USERS

@view_defaults(renderer='home.pt')
class HelloViews:
   def __init__(self, request):
      self.request = request
      self.logged_in = request.authenticated_userid
   @view_config(route_name='home')
   def home(self):
      return {'name': 'Welcome'}
   @view_config(route_name='login', renderer='login.pt')
   def login(self):
      request = self.request
      login_url = request.route_url('login')
      referrer = request.url
      if referrer == login_url:
         referrer = '/'
      came_from = request.params.get('came_from', referrer)
      message = ''
      login = ''
      password = ''
      if 'form.submitted' in request.params:
         login = request.params['login']
         password = request.params['password']
         pw = USERS.get(login)
         if pw == password:
            headers = remember(request, login)
            return HTTPFound(location=came_from, headers=headers)
         message = 'Failed login'
         return dict(
            name='Login', message=message,
            url=request.application_url + '/login',
            came_from=came_from,
            login=login, password=password,)

   @view_config(route_name='logout')
   def logout(self):
      request = self.request
      headers = forget(request)
      url = request.route_url('home')
      return HTTPFound(location=url, headers=headers)

```

登录视图呈现登录表单。当根据用户列表验证用户输入的用户 ID 和密码时，详细信息将被“记住”。另一方面，注销视图通过“忘记”来释放这些详细信息。

主视图呈现以下变色龙模板 - **home.pt**

```
<!DOCTYPE html>
<html lang="en">
<body>
   <div>
      <a tal:condition="view.logged_in is None" href="${request.application_url}/login">Log In</a>
      <a tal:condition="view.logged_in is not None" href="${request.application_url}/logout">Logout</a>
   </div>
   <h1>Hello. ${name}</h1>
</body>
</html>

```

以下是用于登录视图的变色龙模板**login.pt 。**

```
<!DOCTYPE html>
<html lang="en">
<body>
   <h1>Login</h1>
   <span tal:replace="message"/>

   <form action="${url}" method="post">
      <input type="hidden" name="came_from" value="${came_from}"/>
      <label for="login">Username</label>
      <input type="text" id="login" name="login" value="${login}"/><br/>
      <label for="password">Password</label>
      <input type="password" id="password" name="password" value="${password}"/><br/>
      <input type="submit" name="form.submitted" value="Log In"/>
   </form>
</body>
</html>

```

development.ini 和 setup.py 放置在外部项目文件夹中，而 __init **__.py、views.py、security.py**和模板**home.pt**以及**login.pt**应保存在名为的包文件夹下你好。

使用以下命令安装包 -

```
Env\hello>pip3 install -e.

```

**使用pserve**实用程序启动服务器。

```
pserve development.ini

```

## 输出

打开浏览器并访问**http://localhost:6543/**链接。

![欢迎](img/a4efa5ea69bb16761673bf3ff47eafdb.png)

单击“登录”链接打开登录表单 -

![登录](img/e1598623158f0f0255f45346bdc10402.png)

由于记住了凭据，主页视图页面返回时链接已更改为注销。

![你好](img/0bfd8eb36d2ec0eda7a49c232740881f.png)

单击“注销”链接将导致忘记凭据，并且将显示默认主页。**