# 请求 - 代理

* * *

到目前为止，我们已经看到客户端直接连接服务器并与服务器通信。使用代理，交互发生如下 -

*   客户端向代理发送请求。
*   代理将请求发送到服务器。
*   服务器将响应发送回代理。
*   代理会将响应发送回客户端。

使用 Http 代理是为了管理客户端和服务器之间的数据交换而分配的附加安全性。请求库还可以通过使用代理参数来处理代理，如下所示 -

### 例子

```
import requests
proxies = {
'http': 'http://localhost:8080'
}
res = requests.get('http://httpbin.org/', proxies=proxies)
print(res.status_code) 

```

该请求将路由到[http://localhost](http://localhost:8080) :8080 URL。

## 输出

```
200

```