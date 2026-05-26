# Koa.js - 会话

HTTP 是无状态的，因此为了将一个请求与任何其他请求相关联，您需要一种在 HTTP 请求之间存储用户数据的方法。Cookie 和 URL 参数都是在客户端和服务器之间传输数据的合适方法。然而，它们在客户端都是可读的。Session 正好解决了这个问题。您为客户端分配一个 ID，它会使用该 ID 发出所有进一步的请求。与客户端关联的信息存储在与该 ID 链接的服务器上。

我们需要 `koa-session`，因此使用：

```bash
npm install --save koa-session
```

我们将放置 `koa-session` 中间件。在此示例中，我们将使用 RAM 来存储会话。切勿在生产环境中使用它。会话中间件处理所有事情，即创建会话、设置会话 cookie 以及在上下文对象中创建会话对象。

每当我们再次从同一个客户端发出请求时，我们都会存储他们的会话信息（假设服务器没有重新启动）。我们可以向这个会话对象添加更多属性。在下面的示例中，我们将为客户端创建一个查看计数器。

```javascript
var session = require('koa-session');
var koa = require('koa');
var app = koa();

app.keys = ['Shh, its a secret!'];
app.use(session(app));  // Include the session middleware

app.use(function *(){
   var n = this.session.views || 0;
   this.session.views = ++n;

if(n === 1)
      this.body = 'Welcome here for the first time!';
   else
      this.body = "You've visited this page " + n + " times!";
})

app.listen(3000);
```

上面代码的作用是，当用户访问该站点时，它会为该用户创建一个新会话并分配一个 cookie。下次用户访问时，将检查 cookie，并相应更新 `page_view` 会话变量。

现在，如果您运行该应用程序并转到 `localhost:3000`，您将收到以下响应。

![会话第一](img/e49b43d0d9607084ec4447a7bb876824.png)

如果您重新访问该页面，页面计数器将会增加。在本例中，页面刷新了 12 次。

![第12节](img/58bc61b6175d1abb3f0fc52ce752d694.png)