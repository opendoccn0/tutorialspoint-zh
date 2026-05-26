# Python Falcon - Waitress

开发服务器不建议用于生产环境。开发服务器效率不高、不稳定或不安全。

Waitress 是一个生产质量的纯 Python WSGI 服务器，具有非常可接受的性能。除了 Python 标准库中的依赖项之外，它没有任何依赖项。它在 Unix 和 Windows 上的 CPython 上运行。

确保工作环境中已安装 Waitress 服务器。该库包含服务类，其对象负责服务传入的请求。`serve` 类的构造函数需要三个参数。

```
serve(app, host, port)
```

Falcon 应用程序对象是 `app` 参数。`host` 和 `port` 默认值为 `localhost` 和 `8080`。`host` 参数是一个由主机：端口组合而成的字符串，默认为 `"0.0.0.0:8080"`。

## 例子

在 `hellofalcon.py` 代码中，我们导入 `serve` 类而不是 `simple_server` 并实例化其对象，如下所示：

```
from waitress import serve
import falcon

class HelloResource:
   def on_get(self, req, resp):
      """Handles GET requests"""
      resp.status = falcon.HTTP_200
      resp.content_type = falcon.MEDIA_TEXT
      resp.text = (
         'Hello World'
      )

app = falcon.App()
hello = HelloResource()
app.add_route('/hello', hello)

if __name__ == '__main__':
   serve(app, host='0.0.0.0', port=8000)
```

执行 `hellofalcon.py`，像之前一样在浏览器中访问 `http://localhost:8000/hello`。请注意，主机 `0.0.0.0` 使本地主机公开可见。

Waitress 服务器也可以从命令行启动，如下所示：

```
waitress-serve --port=8000 hellofalcon:app
```