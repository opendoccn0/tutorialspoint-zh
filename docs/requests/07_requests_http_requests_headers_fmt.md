# 请求 - HTTP 请求标头

在上一章中，我们已经了解了如何发出请求并获得响应。本章将进一步探讨 URL 的标头部分。因此，我们将研究以下内容：

*   了解请求标头
*   自定义标头
*   响应头

## 了解请求标头

点击浏览器中的任何 URL，检查它并检查开发人员工具网络选项卡。

您将获得响应标头、请求标头、有效负载等。

例如，考虑以下 URL：

[https://jsonplaceholder.typicode.com/users](https://jsonplaceholder.typicode.com/users)

![查看源代码](img/ed564c21296f730e64e8131fbf38b06f.png)

您可以获取标头详细信息，如下所示：

### 例子

```python
import requests
getdata = requests.get('https://jsonplaceholder.typicode.com/users', 
stream = True)
print(getdata.headers)
```

### 输出

```
E:\prequests>python makeRequest.py
{'Date': 'Sat, 30 Nov 2019 05:15:00 GMT', 'Content-Type': 'application/json; 
charset=utf-8', 'Transfer-Encoding': 'chunked', 'Connection': 'keep-alive', 
'Set-Cookie': '__cfduid=d2b84ccf43c40e18b95122b0b49f5cf091575090900; expires=Mon, 30-De
c-19 05:15:00 GMT; path=/; domain=.typicode.com; HttpOnly', 'X-Powered-By': 
'Express', 'Vary': 'Origin, Accept-Encoding', 'Access-Control-Allow-Credentials': 't
rue', 'Cache-Control': 'max-age=14400', 'Pragma': 'no-cache', 'Expires': '-1', '
X-Content-Type-Options': 'nosniff', 'Etag': 'W/"160d-1eMSsxeJRfnVLRBmYJSbCiJZ1qQ
"', 'Content-Encoding': 'gzip', 'Via': '1.1 vegur', 'CF-Cache-Status': 'HIT', 
'Age': '2271', 'Expect-CT': 'max-age=604800, 
report-uri="https://report-uri.cloudflare.com/cdn-cgi/beacon/expect-ct"', 'Server': 'cloudflare', 'CF-RAY': '53da574f
f99fc331-SIN'}
```

要读取任何 http 标头，您可以执行以下操作：

```python
getdata.headers["Content-Encoding"] // gzip
```

## 自定义标头

您还可以将标头发送到被调用的 URL，如下所示。

### 例子

```python
import requests
headers = {'x-user': 'test123'}
getdata = requests.get('https://jsonplaceholder.typicode.com/users', 
headers=headers)
```

传递的标头必须是字符串、字节串或 Unicode 格式。请求的Behave不会根据传递的自定义标头而改变。

## 响应头

当您在浏览器开发人员工具的“网络”选项卡中检查 URL 时，响应标头如下所示：

![查看源代码](img/58906633ede9a4e2ee99493b61e8c7b2.png)

要从请求模块中获取标头的详细信息，请使用`Response.headers`如下所示：

### 例子

```python
import requests
getdata = requests.get('https://jsonplaceholder.typicode.com/users')
print(getdata.headers)
```

### 输出

```
E:\prequests>python makeRequest.py
{'Date': 'Sat, 30 Nov 2019 06:08:10 GMT', 'Content-Type': 'application/json; 
charset=utf-8', 'Transfer-Encoding': 'chunked', 'Connection': 'keep-alive', 
'Set-Cookie': '__cfduid=de1158f1a5116f3754c2c353055694e0d1575094090; expires=Mon,
30-Dec-19 06:08:10 GMT; path=/; domain=.typicode.com; HttpOnly', 'X-Powered-By': 
'Express', 'Vary': 'Origin, Accept-Encoding', 'Access-Control-Allow-Credentials': 't
rue', 'Cache-Control': 'max-age=14400', 'Pragma': 'no-cache', 'Expires': '-1', '
X-Content-Type-Options': 'nosniff', 'Etag': 'W/"160d-1eMSsxeJRfnVLRBmYJSbCiJZ1qQ
"', 'Content-Encoding': 'gzip', 'Via': '1.1 vegur', 'CF-Cache-Status': 'HIT', 
'Age': '5461', 'Expect-CT': 'max-age=604800, report-uri="https://report-uri.cloudf
lare.com/cdn-cgi/beacon/expect-ct"', 'Server': 'cloudflare', 'CF-RAY': '53daa52f
3b7ec395-SIN'}
```

您可以获得任何您想要的特定标头，如下所示：

```python
print(getdata.headers["Expect-CT"])
```

### 输出

```
max-age=604800, report-uri="https://report-uri.cloudflare.com/cdn-cgi/beacon/exp
ect-ct
```

您还可以使用`get()`方法获取标头详细信息。

```python
print(getdata.headers.get("Expect-CT"))
```

### 输出

```
max-age=604800, report-uri="https://report-uri.cloudflare.com/cdn-cgi/beacon/exp
ect-ct
```