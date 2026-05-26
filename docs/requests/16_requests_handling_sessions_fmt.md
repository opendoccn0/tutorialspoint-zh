# 请求 - 处理会话

* * *

要维护请求之间的数据，您需要会话。因此，如果同一主机被多次调用，您可以重用 TCP 连接，从而提高性能。现在让我们看看如何在使用会话发出的请求之间维护 cookie。

### 使用会话添加cookie

```python
import requests
req = requests.Session()
cookies = dict(test='test123')
getdata = req.get('https://httpbin.org/cookies',cookies=cookies)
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

使用会话，您可以跨请求保留 cookie 数据。还可以使用会话传递标头数据，如下所示 -

### 例子

```python
import requests
req = requests.Session()
req.headers.update({'x-user1': 'ABC'})
headers = {'x-user2': 'XYZ'}
getdata = req.get('https://httpbin.org/headers', headers=headers)    
print(getdata.headers)
```