# ExpressJS - 错误处理

* * *

Express 中的错误处理是使用中间件完成的。但这个中间件有特殊的属性。错误处理中间件的定义方式与其他中间件函数相同，只是错误处理函数**必须有四个参数**而不是三个 - **err、req、res、next**。例如，要发送对任何错误的响应，我们可以使用 -

```
app.use(function(err, req, res, next) {
   console.error(err.stack);
   res.status(500).send('Something broke!');
});

```

到目前为止，我们一直在处理路由本身的错误。错误处理中间件允许我们分离错误逻辑并相应地发送响应。我们在中间件中讨论的 next() 方法将我们带到下一个**中​​间件/路由处理程序**。

对于错误处理，我们有**next(err)**函数。对此函数的调用会跳过所有中间件，并将我们匹配到该路由的下一个错误处理程序。让我们通过一个例子来理解这一点。

```
var express = require('express');
var app = express();

app.get('/', function(req, res){
   //Create an error and pass it to the next function
   var err = new Error("Something went wrong");
   next(err);
});

/*
 * other route handlers and middleware here
 * ....
 */

//An error handling middleware
app.use(function(err, req, res, next) {
   res.status(500);
   res.send("Oops, something went wrong.")
});

app.listen(3000);

```

该错误处理中间件可以策略性地放置在路由之后或包含条件来检测错误类型并相应地响应客户端。上述程序将显示以下输出。

![错误处理](img/1c2ab1b19f9ade55780515af0744a619.png)