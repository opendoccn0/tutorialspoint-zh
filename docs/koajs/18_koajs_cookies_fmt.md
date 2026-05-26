# Koa.js - Cookie

Cookie 是简单的小文件/数据，通过服务器请求发送到客户端并存储在客户端。每次用户重新加载网站时，此 cookie 都会随请求一起发送。这有助于跟踪用户的操作。HTTP Cookie 有多种用途。

*   会话管理
*   个性化（推荐系统）
*   用户追踪

要在 Koa 中使用 cookie，我们有以下函数：`ctx.cookies.set()`和`ctx.cookies.get()`。要设置新的 cookie，让我们在 Koa 应用程序中定义一个新的路由。

```javascript
var koa = require('koa');
var router = require('koa-router');
var app = koa();

_.get('/', setACookie);

function *setACookie() {
   this.cookies.set('foo', 'bar', {httpOnly: false});
}

var _ = router();

app.use(_.routes());
app.listen(3000);
```

要检查 cookie 是否已设置，只需转到浏览器，启动控制台，然后输入 -

```javascript
console.log(document.cookie);
```

这将产生以下输出（您可能由于浏览器中的扩展而设置了更多 cookie）。

```
"foo = bar"
```

这是上面的一个例子。

![曲奇饼](img/4931d468b6d0c0964024929919b0df30.png)

浏览器每次查询服务器时也会发回cookie。要查看服务器上的 cookie，请在服务器控制台的路由中将以下代码添加到该路由。

```javascript
console.log('Cookies: foo = ', this.cookies.get('foo'));
```

下次您向此路由发送请求时，您将获得以下输出。

```
Cookies: foo = bar
```

## 添加带有过期时间的 Cookie

您可以添加过期的 cookie。要添加过期的 cookie，只需传递一个对象，并将属性“expires”设置为您希望其过期的时间。例如，

```javascript
var koa = require('koa');
var router = require('koa-router');
var app = koa();

_.get('/', setACookie);

function *setACookie(){
   //Expires after 360000 ms from the time it is set.
	this.cookies.set('name', 'value', { 
      httpOnly: false, expires: 360000 + Date.now() });
}

var _ = router();

app.use(_.routes());
app.listen(3000);
```

## 删除现有的 Cookie

要取消设置 cookie，只需将 cookie 设置为空字符串即可。例如，如果您需要清除名为`foo`的 cookie ，请使用以下代码。

```javascript
var koa = require('koa');
var router = require('koa-router');
var app = koa();

_.get('/', setACookie);

function *setACookie(){
   //Expires after 360000 ms from the time it is set.
   this.cookies.set('name', '');
}

var _ = router();

app.use(_.routes());
app.listen(3000);
```

这将取消设置上述 cookie。请注意，当不在客户端代码中使用 cookie 时，应将`HttpOnly`选项保留为 `true`。