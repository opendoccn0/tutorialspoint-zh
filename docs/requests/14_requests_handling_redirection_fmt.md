# 请求 - 处理重定向

* * *

本章将了解 `Request` 库如何处理 url 重定向情况。

### 例子

```python
import requests
getdata = requests.get('http://google.com/')
print(getdata.status_code)
print(getdata.history)
```

网址：[http://google.com](http://google.com)将使用状态代码 301（永久移动）重定向到[https://www.google.com/](https://www.google.com/)。重定向将保存在历史记录中。

### 输出

执行上述代码时，我们得到以下结果 -

```bash
E:\prequests>python makeRequest.py

[<Response [301]>]
```

您可以使用`allow_redirects = False`停止URL重定向。它可以通过使用 `GET`、`POST`、`OPTIONS`、`PUT`、`DELETE`、`PATCH` 方法来完成。

### 例子

这是一个相同的例子。

```python
import requests
getdata = requests.get('http://google.com/', allow_redirects=False)
print(getdata.status_code)
print(getdata.history)
print(getdata.text)
```

现在，如果您检查输出，将不允许重定向，并将获得状态代码 301。

### 输出

```bash
E:\prequests>python makeRequest.py

[]
<HTML><HEAD><meta http-equiv="content-type" content="text/html;charset=utf-8">
<TITLE>301 Moved</TITLE></HEAD><BODY>
<H1>301 Moved</H1>
The document has moved
<A HREF="http://www.google.com/">here</A>.
</BODY></HTML>
```