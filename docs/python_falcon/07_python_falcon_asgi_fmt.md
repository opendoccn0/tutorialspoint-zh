# Python Falcon - ASGI

ASGI 代表`异步服务器网关接口`（根据其官方文档，它是 WSGI 的精神继承者），它为 Python Web 服务器、应用程序和框架添加了异步功能。

为了运行异步 Web 应用程序，我们需要一个 ASGI 应用程序服务器。流行的选择包括 -
*   独角兽
*   芫
*   超级玉米

在本教程中，我们将使用`Uvicorn`服务器作为`异步`示例。

## 你好世界-ASGI

Falcon 的 ASGI 相关功能可在`falcon.asgi`模块中找到。因此，我们需要在一开始就导入它。

```python
import falcon
import falcon.asgi
```

虽然资源类与前面的示例相同，但`on_get()`方法必须使用`async`关键字声明。我们必须获取 Falson 的 ASGI 应用程序的实例。

```python
app = falcon.asgi.App()
```

## 例子

因此，ASGI 的`hellofalcon.py`将如下 -

```python
import falcon
import falcon.asgi
class HelloResource:
   async def on_get(self, req, resp):
      """Handles GET requests"""
      resp.status = falcon.HTTP_200
      resp.content_type = falcon.MEDIA_TEXT
      resp.text = (
         'Hello World'
      )
app = falcon.asgi.App()
hello = HelloResource()
app.add_route('/hello', hello)
```

要运行该应用程序，请从命令行启动`Uvicorn`服务器，如下所示 -

```bash
uvicorn hellofalcon:app –reload
```

## 输出

打开浏览器并访问`http://localhost:/8000/hello`。您将在浏览器窗口中看到响应。

![ASGI](img/e9dfeba44b8eed758249f729b8a6ff5a.png)