# TurboGears - 部署

要从开发环境切换到成熟的生产环境，需要将应用程序部署在真实的 Web 服务器上。根据您的情况，可以使用不同的选项来部署 TurboGears Web 应用程序。

## Apache 与 mod_wsgi

`mod_wsgi` 是由 Graham Dumpleton 开发的 Apache 模块。它允许使用 Apache Web 服务器来提供 WSGI 程序。

首先，为您的平台安装 Apache 2.X（如果尚未安装）。安装 Apache 后，安装 `mod_wsgi`。在服务器上创建并激活Python虚拟环境，并在其中安装TurboGears。

在应用程序控制器中安装您的应用程序，然后创建一个名为`app.wsgi`的脚本。

配置 Apache 安装如下：

```
<VirtualHost *:80>
   ServerName www.site1.com
   WSGIProcessGroup www.site1.com
   WSGIDaemonProcess www.site1.com user = <username> 
      group = www-data threads = 4 python-path = <pythonpath>
   WSGIScriptAlias myapp/app.wsgi

   #Serve static files directly without TurboGears
   Alias /images
   Alias /css
   Alias /js
   CustomLog
   ErrorLog
</VirtualHost>
```

重新启动阿帕奇，在浏览器中输入`http://www.site1.com/`以访问该应用程序。

## Circus 和 Chaussette 旗下的 TurboGears

Circus 是一个进程和套接字管理器。它可用于监视和控制进程和套接字。当与 Chaussette WSGI 服务器配合使用时，它可以成为部署应用程序和管理应用程序所需的任何相关流程的强大工具。

## TurboGears - GoogleAppEngine

从以下 URL 安装 Google AppEngine SDK for Python：[https://cloud.google.com/appengine/downloads](https://cloud.google.com/appengine/downloads)

在您的系统上安装 Google AppEngine。然后打开 Google 开发者控制台并使用您的 Google 帐户登录：[https://console.developers.google.com/start](https://console.developers.google.com/start)

创建一个名为`mytgapp`的新项目：

![Mytgapp 项目](img/bf899e2c111a019861c8b0f6048e796c.png)

使用 Google AppEngine Launcher 创建一个名为`mytgapp`的新应用程序：

![新申请](img/6cbd80bda5d5ddf22a7569ca6539707d.png)

![谷歌应用程序引擎启动器](img/6431f65e4a7349cecd5eab51e6d73334.png)

将在指定目录中创建以下文件：

*   `application.yaml`
*   `icon.ico`
*   `index.yaml`
*   `main.py`

默认情况下，创建的应用程序依赖于Webapp2框架。要删除此依赖项，请编辑`app.yaml`文件并删除以下部分：

```
libraries:
   - name: webapp2
   version: "2.5.2"
```

在名为`mytgapp`的目录中创建临时虚拟环境并安装 TurboGears。在其中创建 TurboGears 应用程序。现在我们可以继续编辑由 AppEngine 启动的`main.py`文件来运行我们的应用程序，并在其中实际编写 TurboGears 应用程序。

在`main.py`中添加以下内容：

```python
import os
import site
site.addsitedir(os.path.join(os.path.dirname(__file__), 'packages'))
from tg import expose, TGController, AppConfig

class RootController(TGController):
   @expose()
   def index(self):
      return "<h1>Hello World</h1>"

config = AppConfig(minimal = True, root_controller = RootController())
app = config.make_wsgi_app()
```

现在从 AppEngine Launcher 运行应用程序，然后单击浏览按钮以查看应用程序在本地主机上正常运行。

我们已经在开发者控制台中创建了一个名为`mytgapp`的项目。现在单击启动器中的部署按钮。部署过程结束后，访问`http://mytgapp.appspot.com/`在线查看我们的应用程序。

![mytgapp 应用程序点](img/9b7c0df067fff1af6836cf465fe33f66.png)