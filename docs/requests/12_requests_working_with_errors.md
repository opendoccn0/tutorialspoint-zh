# 请求 - 处理错误

* * *

本章将讨论如何处理使用 Http 请求库时出现的错误。对所有可能的情况进行错误管理始终是一个好习惯。

## 错误异常

请求模块给出以下类型的错误异常 -

**ConnectionError** - 如果存在任何连接错误，则会引发此错误。例如，网络失败、DNS 错误等，Request 库会引发 ConnectionError 异常。

**Response.raise_for_status()** - 基于状态代码，即 401、404，它将针对请求的 url 引发 HTTPError。

**HTTPError** - 对于所发出的请求的无效响应将引发此错误。

**Timeout** - 因请求的 URL 超时而引发的错误。

**TooManyRedirects** - 如果超过最大重定向限制，则会引发 TooManyRedirects 错误。

### 例子

以下是超时错误的示例 -

```
import requests
getdata = 
requests.get('https://jsonplaceholder.typicode.com/users',timeout=0.001)
print(getdata.text)  

```

### 输出

```
raise ConnectTimeout(e, request=request)
requests.exceptions.ConnectTimeout:
HTTPSConnectionPool(host='jsonplaceholder.ty
picode.com', port=443): Max retries exceeded with url: /users (Caused
by Connect
TimeoutError(<urllib3.connection.VerifiedHTTPSConnection object at
0x000000B02AD
E76A0>, 'Connection to jsonplaceholder.typicode.com timed out. (connect 
timeout = 0.001)'))   

```