# Koa.js - 日志记录

* * *

在创建 Web 应用程序时，日志记录非常有用，因为它们可以告诉我们到底哪里出了问题。我们还可以了解出现问题的背景，并可以提出可能的解决方案。

为了在 Koa 中启用日志记录，我们需要中间件**koa-logger**。使用以下命令安装它。

```
$ npm install --save-dev koa-logger

```

现在，在您的应用程序中，添加以下代码以启用日志记录。

```
var logger = require('koa-logger')
var koa = require('koa')

var app = koa()
app.use(logger())

app.use(function*(){
   this.body = "Hello Logger";
})

app.listen(3000)

```

运行这个服务器并访问服务器上的任意路由。您应该看到如下日志 -

![记录](img/1cbef19fe10b57dafcc05a128dcaa693.png)

现在，如果您在特定路由或请求上遇到错误，这些日志应该可以帮助您找出每个路径或请求中出了什么问题。