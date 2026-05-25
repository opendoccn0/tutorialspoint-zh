# CherryPy - 一个有效的应用程序

***

全栈应用程序提供了通过某些命令或文件执行来创建新应用程序的工具。

考虑像 web2py 框架这样的 Python 应用程序；整个项目/应用程序是根据 MVC 框架创建的。同样，CherryPy 允许用户根据自己的要求设置和配置代码布局。

在本章中，我们将详细学习如何创建 CherryPy 应用程序并执行它。

## 文件系统

应用程序的文件系统如下图所示 -

![文件系统](img/816c2f01f418b85bc3f46ecc6423645d.png)

以下是文件系统中各种文件的简要描述 -

*   `config.py` - 每个应用程序都需要一个配置文件和加载它的方法。该功能可以在`config.py`中定义。
*   `controllers.py` - MVC 是用户遵循的流行设计模式。`controllers.py`是实现所有将安装在`cherrypy.tree`上的对象的地方。
*   `models.py` - 该文件直接与数据库交互以提供某些服务或存储持久数据。
*   `server.py` - 该文件与生产就绪的 Web 服务器交互，该服务器与负载平衡代理一起正常工作。
*   `静态` - 它包括所有 CSS 和图像文件。
*   `视图` - 它包括给定应用程序的所有模板文件。

## 例子

让我们详细了解创建 CherryPy 应用程序的步骤。

**步骤 1** - 创建一个应包含该应用程序的应用程序。

**步骤 2** - 在目录中，创建与项目对应的 python 包。创建 gedit 目录并在其中包含`_init_.py`文件。

**步骤 3** - 在包内，包含包含以下内容的`controllers.py`文件 -

```python
#!/usr/bin/env python

import cherrypy

class Root(object):

    def __init__(self, data):
        self.data = data

    @cherrypy.expose
    def index(self):
        return 'Hi! Welcome to your application'

def main(filename):
    data = {} # will be replaced with proper functionality later

    # configuration file
    cherrypy.config.update({
        'tools.encode.on': True, 'tools.encode.encoding': 'utf-8',
        'tools.decode.on': True,
        'tools.trailing_slash.on': True,
        'tools.staticdir.root': os.path.abspath(os.path.dirname(__file__)),
    })

    cherrypy.quickstart(Root(data), '/', {
        '/media': {
            'tools.staticdir.on': True,
            'tools.staticdir.dir': 'static'
        }
    })

if __name__ == '__main__':
    main(sys.argv[1])
```

**步骤 4** - 考虑一个用户通过表单输入值的应用程序。让我们在应用程序中包含两个表单：`index.html`和`submit.html`。

**步骤 5** - 在上面的控制器代码中，我们有`index()`，它是一个默认函数，如果调用特定控制器，它会首先加载。

**步骤 6** - `index()`方法的实现可以通过以下方式更改 -

```python
@cherrypy.expose
def index(self):
    tmpl = loader.load('index.html')
    return tmpl.generate(title='Sample').render('html', doctype='html')
```

**步骤 7** - 这将在启动给定应用程序时加载`index.html`并将其定向到给定输出流。`index.html`文件如下 -

### 索引.html

```html
<!DOCTYPE html >
<html>
   <head>
      <title>Sample</title>
   </head>
   <body class = "index">
      <div id = "header">
         <h1>Sample Application</h1>
      </div>
      <p>Welcome!</p>
      <div id = "footer">
         <hr>
      </div>
   </body>
</html>
```

**步骤 8** - 如果您想创建一个接受名称和标题等值的表单，那么向`controller.py`中的`Root`类添加一个方法非常重要。

```python
@cherrypy.expose
def submit(self, cancel = False, **value):
    if cherrypy.request.method == 'POST':
        if cancel:
            raise cherrypy.HTTPRedirect('/') # to cancel the action
        link = Link(**value)
        self.data[link.id] = link
        raise cherrypy.HTTPRedirect('/')
    tmp = loader.load('submit.html')
    streamValue = tmp.generate()
    return streamValue.render('html', doctype='html')
```

**步骤 9** - `Submit.html`中包含的代码如下 -

```html
<!DOCTYPE html>
   <head>
      <title>Input the new link</title>
   </head>
   <body class = "submit">
      <div id = " header">
         <h1>Submit new link</h1>
      </div>
      <form action = "" method = "post">
         <table summary = "">
            <tr>
               <th><label for = " username">Your name:</label></th>
               <td><input type = " text" id = " username" name = " username" /></td>
            </tr>
            <tr>
               <th><label for = " url">Link URL:</label></th>
               <td><input type = " text" id=" url" name= " url" /></td>
            </tr>
            <tr>
               <th><label for = " title">Title:</label></th>
               <td><input type = " text" name = " title" /></td>
            </tr>
            <tr>
               <td></td>
               <td>
                  <input type = " submit" value = " Submit" />
                  <input type = " submit" name = " cancel" value = "Cancel" />
               </td>
            </tr>
         </table>
      </form>
      <div id = "footer">
      </div>
   </body>
</html>
```

**步骤 10** - 您将收到以下输出 -

![文件系统输出](img/2f362531d77cfd12c31d032b9ba2c0b0.png)

这里，方法名称被定义为“POST”。交叉验证文件中指定的方法始终很重要。如果该方法包括“POST”方法，则应在数据库中的适当字段中重新检查这些值。

如果方法包含“GET”方法，则要保存的值将在 URL 中可见。