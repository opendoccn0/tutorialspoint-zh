# Symfony - Cookie 和会话管理

Symfony HttpFoundation 组件以面向对象的方式提供 cookie 和会话管理。`Cookie` 提供客户端数据存储，仅支持少量数据。通常，每个域为 2KB，具体取决于浏览器。`Session` 提供服务器端数据存储，支持大数据量。让我们看看如何在 Symfony Web 应用程序中创建 cookie 和会话。

## Cookie

Symfony 提供了 `Cookie` 类来创建 cookie 项。让我们创建一个名为 `color` 的 cookie，它会在 24 小时内过期，值为 `blue`。`Cookie` 类的构造函数参数如下：

*   `name`（类型：字符串）- cookie 名称
*   `value`（类型：字符串）- cookie 值
*   `expire`（类型：整数/字符串/日期时间）- 过期信息
*   `path`（类型：字符串）- cookie 可用的服务器路径
*   `domain`（类型：字符串）– cookie 可用的域地址
*   `secure`（类型：布尔值）- cookie 是否需要在 HTTPS 连接中传输
*   `httpOnly`（类型：布尔值）- cookie 是否仅在 HTTP 协议中可用

```php
use Symfony\Component\HttpFoundation\Cookie;
$cookie = new Cookie('color', 'green', strtotime('tomorrow'), '/',
   'somedomain.com', true, true);
```

Symfony 还提供以下基于字符串的 cookie 创建选项。

```php
$cookie = Cookie::fromString('color = green; expires = Web, 4-May-2017 18:00:00 +0100;
path=/; domain = somedomain.com; secure; httponly');
```

现在，创建的 cookie 需要附加到 HTTP 响应对象的标头，如下所示。

```php
$response->headers->setCookie($cookie);
```

要获取 cookie，我们可以使用 `Request` 对象，如下所示。

```php
$cookie = $request->cookie->get('color');
```

这里，`$request->cookie` 是 `ParameterBag` 类型，我们可以使用 `ParameterBag` 的方法来操作它。

## 会话

Symfony 提供了一个实现 `SessionInterface` 接口的 `Session` 类。重要的会话 API 如下：

**`start`** - 启动会话。

```php
$session = new Session();
$session->start();
```

**`invalidate`** - 清除所有会话数据并重新生成会话 ID。

**`set`** - 使用密钥在会话中存储数据。

```php
$session->set('key', 'value');
```

我们可以使用会话值中的任何数据，从简单整数到复杂对象。

**`get`** - 使用密钥从会话中获取数据。

```php
$val = $session->get('key');
```

**`remove`** - 从会话中删除密钥。

**`clear`** - 删除会话数据。

### FlashBag

`Session` 提供了另一个有用的功能，称为 `FlashBag`。它是会话内的一个特殊容器，仅在页面重定向期间保存数据。它在 HTTP 重定向中很有用。在重定向到页面之前，可以将数据保存在 `FlashBag` 中，而不是普通的会话容器中，并且保存的数据将在下一个请求（重定向页面）中可用。然后，该数据将自动失效。

```php
$session->getFlashBag()->add('key', 'value');
$session->getFlashBag()->get('key');
```