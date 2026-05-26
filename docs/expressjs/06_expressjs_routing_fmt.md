# ExpressJS - 路由

Web 框架以不同的路径提供 HTML 页面、脚本、图像等资源。

以下函数用于定义 Express 应用程序中的路由 -

## `app.method`（路径，处理程序）

此方法可以应用于任何一个 HTTP 动词 – `get`、`set`、`put`、`delete`。还存在一种替代方法，该方法的执行与请求类型无关。

`Path` 是请求运行的路径。

`Handler` 是一个回调函数，当在相关路由上找到匹配的请求类型时执行。例如，

```javascript
var express = require('express');
var app = express();

app.get('/hello', function(req, res){
   res.send("Hello World!");
});

app.listen(3000);
```

如果我们运行应用程序并转到 `localhost:3000/hello`，服务器会在路由 `/hello` 处收到 `get` 请求，我们的 Express 应用程序会执行附加到该路由的回调函数并发送 "Hello World!" 作为回应。

![你好](img/e2b94595041f4ebe55d8cd2607ed4375.png)

我们还可以在同一条路线上有多种不同的方法。例如，

```javascript
var express = require('express');
var app = express();

app.get('/hello', function(req, res){
   res.send("Hello World!");
});

app.post('/hello', function(req, res){
   res.send("You just called the post method at '/hello'!\n");
});

app.listen(3000);
```

要测试此请求，请打开终端并使用 `cURL` 执行以下请求 -

```bash
curl -X POST "http://localhost:3000/hello"
```

![卷曲请求](img/2ec0360f94d81dbca599e707168709c0.png)

Express 提供了一种特殊方法 `all`，用于使用相同的函数处理特定路由上的所有类型的 `http` 方法。要使用此方法，请尝试以下操作。

```javascript
app.all('/test', function(req, res){
   res.send("HTTP method doesn't have any effect on this route!");
});
```

该方法通常用于定义中间件，我们将在中间件章节中讨论。

## 路由器

像上面这样定义路由维护起来非常繁琐。为了将路由与我们的主 `index.js` 文件分开，我们将使用 `Express.Router`。创建一个名为 `things.js` 的新文件并在其中键入以下内容。

```javascript
var express = require('express');
var router = express.Router();

router.get('/', function(req, res){
   res.send('GET route on things.');
});
router.post('/', function(req, res){
   res.send('POST route on things.');
});

//export this router to use in our index.js
module.exports = router;
```

现在要在我们的 `index.js` 中使用此路由器，请在 `app.listen` 函数调用之前输入以下内容。

```javascript
var express = require('Express');
var app = express();

var things = require('./things.js');

//both index.js and things.js should be in same directory
app.use('/things', things);

app.listen(3000);
```

路由 `/things` 上的 `app.use` 函数调用将 `Things` 路由器附加到此路由。现在，我们的应用程序在 `/things` 处收到的任何请求都将由我们的 `things.js` 路由器处理。`things.js` 中的 `/` 路由实际上是 `/things` 的子路由。访问 `localhost:3000/things/` 您将看到以下输出。

![路由器的东西](img/6a2bea3246e9125016f9e6dd1ace04be.png)

路由器对于分离关注点并将代码的相关部分保持在一起非常有帮助。它们有助于构建可维护的代码。您应该在单个文件中定义与实体相关的路由，并使用上述方法将其包含在您的 `index.js` 文件中。