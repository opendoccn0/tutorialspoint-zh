# Python-HTTP 服务器

Python 标准库附带一个内置的 Web 服务器，可以调用它来进行简单的 Web 客户端服务器通信。可以通过编程方式分配端口号，并通过该端口访问 Web 服务器。虽然它不是一个可以解析多种文件的全功能 Web 服务器，但它可以解析简单的静态 html 文件并通过使用所需的响应代码响应它们来为它们提供服务。

下面的程序启动一个简单的 Web 服务器并在端口 `8001` 上打开它。如程序输出所示，响应代码 `200` 表明服务器成功运行。

```python
import SimpleHTTPServer
import SocketServer

PORT = 8001

Handler = SimpleHTTPServer.SimpleHTTPRequestHandler

httpd = SocketServer.TCPServer(("", PORT), Handler)

print "serving at port", PORT
httpd.serve_forever()
```

当我们运行上面的程序时，我们得到以下输出 -

```
serving at port 8001
127.0.0.1 - - [14/Jun/2018 08:34:22] "GET / HTTP/1.1" 200 -
```

## 服务本地主机

如果我们决定让 python 服务器作为本地主机只为本地主机提供服务，那么我们可以使用以下程序来做到这一点。

```python
import sys
import BaseHTTPServer
from SimpleHTTPServer import SimpleHTTPRequestHandler

HandlerClass = SimpleHTTPRequestHandler
ServerClass  = BaseHTTPServer.HTTPServer
Protocol     = "HTTP/1.0"

if sys.argv[1:]:
    port = int(sys.argv[1])
else:
    port = 8000
server_address = ('127.0.0.1', port)

HandlerClass.protocol_version = Protocol
httpd = ServerClass(server_address, HandlerClass)

sa = httpd.socket.getsockname()
print "Serving HTTP on", sa[0], "port", sa[1], "..."
httpd.serve_forever()
```

当我们运行上面的程序时，我们得到以下输出 -

```
Serving HTTP on 127.0.0.1 port 8000 ...
```