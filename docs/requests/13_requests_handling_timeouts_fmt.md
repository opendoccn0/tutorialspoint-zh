# 请求 - 处理超时

可以轻松地将超时添加到您请求的 URL 中。碰巧，您正在使用第三方 URL 并等待响应。在 URL 上设置超时始终是一个好习惯，因为我们可能希望 URL 在某个时间跨度内做出响应或出现错误。如果不这样做，可能会导致无限期地等待该请求。

我们可以使用`timeout`参数给 URL 设置超时时间，并且值以秒为单位传递，如下例所示。

#### 例子

```python
import requests
getdata = requests.get('https://jsonplaceholder.typicode.com/users',timeout=0.001)
print(getdata.text)
```

#### 输出

```text
raise ConnectTimeout(e, request=request)
requests.exceptions.ConnectTimeout:
HTTPSConnectionPool(host='jsonplaceholder.typicode.com', 
port=443): Max retries exceeded with url: /users (Caused 
by Connect
TimeoutError(<urllib3.connection.VerifiedHTTPSConnection object at 
0x000000B02AD
E76A0>, 'Connection to jsonplaceholder.typicode.com timed out. (connect 
timeout = 0.001)'))
```

给出的超时如下：

```python
getdata = requests.get('https://jsonplaceholder.typicode.com/users',timeout=0.001)
```

执行会引发连接超时错误，如输出所示。给定的超时时间为`0.001`，这使得请求无法取回响应并引发错误。现在，我们将增加超时并检查。

#### 例子

```python
import requests
getdata = requests.get('https://jsonplaceholder.typicode.com/users',timeout=1.000)
print(getdata.text)
```

#### 输出

```text
E:\prequests>python makeRequest.py
[
   {
      "id": 1,
      "name": "Leanne Graham",
      "username": "Bret",
      "email": "Sincere@april.biz",
      "address": {
         "street": "Kulas Light",
         "suite": "Apt. 556",
         "city": "Gwenborough",
         "zipcode": "92998-3874",
         "geo": {
            "lat": "-37.3159",
            "lng": "81.1496"
         }
      },
      "phone": "1-770-736-8031 x56442",
      "website": "hildegard.org",
      "company": {
         "name": "Romaguera-Crona",
         "catchPhrase": "Multi-layered client-server neural-net",
         "bs": "harness real-time e-markets"
      }
   }
]
```

超时`1`秒后，我们可以获得所请求 URL 的响应。