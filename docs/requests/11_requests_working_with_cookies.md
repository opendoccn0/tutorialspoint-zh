# 请求 - 使用 Cookie

* * *

本章将讨论如何处理cookie。您可以在使用 requests 库调用 URL 时获取 cookie 并发送 cookie。

当在浏览器中点击URL [https://jsonplaceholder.typicode.com/users](https://jsonplaceholder.typicode.com/users)时，我们可以获得 cookie 的详细信息，如下所示 -

![打字代码源代码](img/527d325f2dad75c8a4421199c562dbea.png)

您可以读取 cookie，如下所示 -

### 例子

```
import requests
getdata = requests.get('https://jsonplaceholder.typicode.com/users')
print(getdata.cookies["__cfduid"])

```

### 输出

```
E:\prequests>python makeRequest.py
d1733467caa1e3431fb7f768fa79ed3741575094848

```

您也可以在我们提出请求时发送 cookie。

### 例子

```
import requests
cookies = dict(test='test123')
getdata = requests.get('https://httpbin.org/cookies',cookies=cookies)
print(getdata.text)

```

### 输出

```
E:\prequests>python makeRequest.py
{
   "cookies": {
      "test": "test123"
   }
}

```