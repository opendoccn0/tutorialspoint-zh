# Python Pyramid - Hello World

* * *

## 例子

要检查 Pyramid 及其依赖项是否已正确安装，请使用任何支持 Python 的编辑器输入以下代码并将其另存为**hello.py 。**

```
from wsgiref.simple_server import make_server
from pyramid.config import Configurator
from pyramid.response import Response

def hello_world(request):
   return Response('Hello World!')

if __name__ == '__main__':
   with Configurator() as config:
      config.add_route('hello', '/')
      config.add_view(hello_world, route_name='hello')
      app = config.make_wsgi_app()
   server = make_server('0.0.0.0', 6543, app)
   server.serve_forever()

```

需要配置器对象来定义 URL 路由并将视图函数绑定到它**。**WSGI 应用程序对象是从此配置对象获取的，该对象是**make_server()**函数的参数以及本地主机的 IP 地址和端口。当调用**serve_forever()**方法时，服务器对象进入监听循环。

从命令终端运行该程序：

```
Python hello.py

```

## 输出

WSGI 服务器开始运行。打开浏览器，在地址栏输入http://localhost:6543/。当请求被接受时，**hello_world()**视图函数被执行。它返回 Hello world 消息。您将在浏览器窗口中看到 Hello world 消息。

![你好世界](img/aa20bde049a3f559d851ff551ab82689.png)

如前所述，**wsgiref**模块中的 make_server() 函数创建的开发服务器不适合生产环境。相反，我们将使用 Waitress 服务器。按照以下代码修改 hello.py -

```
from pyramid.config import Configurator
from pyramid.response import Response
from waitress import serve

def hello_world(request):
   return Response('Hello World!')

if __name__ == '__main__':
   with Configurator() as config:
      config.add_route('hello', '/')
      config.add_view(hello_world, route_name='hello')
      app = config.make_wsgi_app()
      serve(app, host='0.0.0.0', port=6543)

```

所有其他功能都是相同的，除了我们使用**waitress模块的****serve()**函数来启动 WSGI 服务器。运行程序后在浏览器中访问“/”路由时，Hello world 消息将像以前一样显示。

 **除了函数之外，可调用类也可以用作视图。可调用类是重写**__call__()**方法的类。

```
from pyramid.response import Response
class MyView(object):
   def __init__(self, request):
      self.request = request
   def __call__(self):
      return Response('hello world')

```**