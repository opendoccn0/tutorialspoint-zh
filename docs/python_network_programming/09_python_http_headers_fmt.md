# Python - HTTP 标头

客户端和服务器之间的请求和响应涉及消息中的标头和正文。标头包含出现在通过 TCP 连接发送的原始消息开头的协议特定信息。邮件正文与标题之间使用空行分隔。

## 标头示例

http 响应中的标头可分为以下类型。下面是标题的描述和示例。

### 缓存控制

`Cache-Control` 通用标头字段用于指定所有缓存系统必须遵守的指令。语法如下：

```
Cache-Control : cache-request-directive|cache-response-directive
```

HTTP 客户端或服务器可以使用 `Cache-control` 通用标头来指定缓存的参数或从缓存中请求某些类型的文档。缓存指令在逗号分隔的列表中指定。例如：

```
Cache-control: no-cache
```

### 联系

连接通用标头字段允许发送方指定该特定连接所需的选项，并且不得由代理通过其他连接进行通信。以下是使用连接标头的简单语法：

```
Connection : "Connection"
```

HTTP/1.1 为发送方定义了“关闭”连接选项，以表明连接将在响应完成后关闭。例如：

```
Connection: close
```

默认情况下，HTTP 1.1 使用持久连接，其中连接在事务处理后不会自动关闭。另一方面，HTTP 1.0 默认情况下没有持久连接。如果 1.0 客户端希望使用持久连接，它会使用 `keep-alive` 参数，如下所示：

```
Connection: keep-alive
```

### 日期

所有 HTTP 日期/时间戳必须以格林威治标准时间 (GMT) 表示，无一例外。HTTP 应用程序可以使用以下三种日期/时间戳表示形式中的任何一种：

```
Sun, 06 Nov 1994 08:49:37 GMT  ; RFC 822, updated by RFC 1123
Sunday, 06-Nov-94 08:49:37 GMT ; RFC 850, obsoleted by RFC 1036
Sun Nov  6 08:49:37 1994       ; ANSI C's asctime() format
```

### 传输编码

`Transfer-Encoding` 通用标头字段指示已对消息正文应用什么类型的转换，以便在发送方和接收方之间安全地传输消息正文。这与内容编码不同，因为传输编码是消息的属性，而不是实体主体的属性。`Transfer-Encoding` 头域的语法如下：

```
Transfer-Encoding: chunked
```

所有传输编码值都不区分大小写。

### 升级

`Upgrade` 通用标头允许客户端指定它支持哪些附加通信协议，并且在服务器发现适合切换协议时想要使用哪些附加通信协议。例如：

```
Upgrade: HTTP/2.0, SHTTP/1.3, IRC/6.9, RTA/x11
```

`Upgrade` 标头字段旨在提供一种简单的机制，用于从 HTTP/1.1 转换到某些其他不兼容的协议。

### 通过

网关和代理必须使用 `Via` 通用标头来指示中间协议和接收者。例如，请求消息可以从 HTTP/1.0 用户代理发送到代码名为“fred”的内部代理，该代理使用 HTTP/1.1 将请求转发到 nowhere.com 上的公共代理，该代理通过以下方式完成请求：将其转发到位于 www.ics.uci.edu 的原始服务器。www.ics.uci.edu 收到的请求将具有以下 `Via` 标头字段：

```
Via: 1.0 fred, 1.1 nowhere.com (Apache/1.1)
```

`Upgrade` 标头字段旨在提供一种简单的机制，用于从 HTTP/1.1 转换到某些其他不兼容的协议。

### 警告

`Warning` 通用标头用于携带有关消息状态或转换的附加信息，这些信息可能不会反映在消息中。一个响应可以携带多个警告标头。

```
Warning : warn-code SP warn-agent SP warn-text SP warn-date
```

## 例子

在下面的示例中，我们使用 `urllib2` 模块通过 `urlopen` 获取响应。接下来，我们应用 `info()` 方法来获取该响应的标头信息。

```
import urllib2
response = urllib2.urlopen('http://www.tutorialspoint.com/python')
html = response.info()
print html
```

当我们运行上面的程序时，我们得到以下输出 -

```
Access-Control-Allow-Headers: X-Requested-With
Access-Control-Allow-Origin: *
Cache-Control: max-age=2592000
Content-Type: text/html; charset=UTF-8
Date: Mon, 02 Jul 2018 11:06:07 GMT
Expires: Wed, 01 Aug 2018 11:06:07 GMT
Last-Modified: Sun, 01 Jul 2018 21:05:38 GMT
Server: ECS (tir/CDD1)
Vary: Accept-Encoding
X-Cache: HIT
Content-Length: 22063
Connection: close
```