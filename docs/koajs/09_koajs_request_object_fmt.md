# Koa.js - 请求对象

Koa Request 对象是 Node 的普通请求对象之上的抽象，提供对日常 HTTP 服务器开发有用的附加功能。Koa 请求对象嵌入在上下文对象`this`中。每当收到请求时，我们就注销请求对象。

```javascript
var koa = require('koa');
var router = require('koa-router');
var app = koa();

var _ = router();

_.get('/hello', getMessage);

function *getMessage(){
   console.log(this.request);
   this.body = 'Your request has been logged.';
}
app.use(_.routes());
app.listen(3000);
```

当您运行此代码并导航到`https://localhost:3000/hello`时，您将收到以下响应。

![请求对象](img/d46f7a59a5142ee68d6e693ba53d8f8b.png)

在您的控制台上，您将注销请求对象。

```javascript
{ 
   method: 'GET',
   url: '/hello/',
   header: 
   { 
      host: 'localhost:3000',
      connection: 'keep-alive',
      'upgrade-insecure-requests': '1',
      'user-agent': 'Mozilla/5.0 (X11; Linux x86_64) 
         AppleWebKit/537.36 (KHTML, like Gecko) Chrome/52.0.2743.116 Safari/537.36',
      accept: 'text/html,application/xhtml+xml,
         application/xml;q = 0.9,image/webp,*/*;q = 0.8',
      dnt: '1',
      'accept-encoding': 'gzip, deflate, sdch',
      'accept-language': 'en-US,en;q = 0.8' 
   }
}
```

我们可以使用该对象访问请求的许多有用属性。让我们看一些例子。

## 请求头

提供所有请求标头。

## 请求方法

提供请求方法（GET、POST等）

## 请求.href

提供完整的请求 URL。

## 请求路径

提供请求的路径。没有查询字符串和基本 url。

## 请求.查询

给出已解析的查询字符串。例如，如果我们将其记录在`https://localhost:3000/hello/?name=Ayush&age=20&country=India`等请求上，那么我们将获得以下对象。

```javascript
{
   name: 'Ayush',
   age: '20',
   country: 'India'
}
```

## 请求.接受(类型)

该函数根据请求的资源是否接受给定的请求类型返回 true 或 false。

您可以在[Request](http://koajs.com/#request)文档中阅读有关请求对象的更多信息。