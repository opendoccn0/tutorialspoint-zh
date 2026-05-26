# Python Falcon - Hello World(WSGI)

要创建一个简单的 Hello World Falcon 应用程序，请首先导入库并声明 `App` 对象的实例。

```python
import falcon
app = falcon.App()
```

Falcon遵循REST架构风格。声明一个资源类，其中包含一个或多个表示标准 HTTP 动词的方法。以下 `HelloResource` 类包含 `on_get()` 方法，预计在服务器收到 `GET` 请求时调用该方法。该方法返回 Hello World 响应。

```python
class HelloResource:
   def on_get(self, req, resp):
   """Handles GET requests"""
   resp.status = falcon.HTTP_200
   resp.content_type = falcon.MEDIA_TEXT
   resp.text = (
      'Hello World'
   )
```

要调用此方法，我们需要将其注册到路由或 URL。Falcon 应用程序对象通过 `add_rule` 方法将处理程序方法分配给相应的 URL 来处理传入的请求。

```python
hello = HelloResource()
app.add_route('/hello', hello)
```

Falcon 应用程序对象只不过是一个 WSGI 应用程序。我们可以使用Python标准库的 `wsgiref` 模块中内置的WSGI服务器。

```python
from wsgiref.simple_server import make_server

if __name__ == '__main__':
   with make_server('', 8000, app) as httpd:
   print('Serving on port 8000...')
# Serve until process is killed
httpd.serve_forever()
```

## 例子

让我们把所有这些代码片段放在 `hellofalcon.py` 中。

```python
from wsgiref.simple_server import make_server

import falcon

app = falcon.App()

class HelloResource:
   def on_get(self, req, resp):
      """Handles GET requests"""
      resp.status = falcon.HTTP_200
      resp.content_type = falcon.MEDIA_TEXT
      resp.text = (
         'Hello World'
      )
hello = HelloResource()

app.add_route('/hello', hello)

if __name__ == '__main__':
   with make_server('', 8000, app) as httpd:
   print('Serving on port 8000...')
# Serve until process is killed
httpd.serve_forever()
```

从命令提示符运行此代码。

```
(falconenv) E:\falconenv>python hellofalcon.py
Serving on port 8000...
```

## 输出

在另一个终端中，运行 Curl 命令，如下所示 -

```
C:\Users\user>curl localhost:8000/hello
Hello World
```

您还可以打开浏览器窗口并输入上述 URL 来获取“Hello World”响应。

![Python Falcon你好世界](img/d837d5d3b21f99b9940ca6825fc2ab1e.png)