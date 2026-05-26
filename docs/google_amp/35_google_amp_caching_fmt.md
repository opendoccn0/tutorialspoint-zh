# Google AMP - 缓存

Google AMP 提供缓存设施，它是基于代理的内容交付网络，用于服务纯 AMP 页面。默认情况下，所有有效的 AMP 页面都可以使用 AMP 缓存。与非 AMP 页面相比，它有助于更快地渲染页面。

目前，有 2 个 AMP 缓存提供商：`Google AMP Cache` 和 `Cloudflare AMP Cache`。如前所述，AMP 缓存可供所有有效的 AMP 页面使用。如果用户不想使用 AMP 缓存功能，您需要使您的 AMP 页面无效。AMP 缓存不适用于无效的 AMP 页面。

当 Google 搜索抓取并找到 HTML 内容的 `amp()` 时，它就会考虑缓存。

在本节中，我们将讨论 Google AMP 缓存 URL 的各个组件。

## 子域

Google AMP 将子域添加到请求的网址中。AMP 缓存子域 URL 遵循一些规则。它们显示在这里：

### 子域缓存 URL 规则

*   将 AMP 文档域从 IDN (Punycode) 转换为 UTF-8。
*   URL 中的破折号 (`-`) 替换为两个破折号 (`--`)。
*   URL 中的点 (`.`) 替换为破折号 (`-`)。
*   转换回 IDN (Punycode)。

例如，`pub.mypage` 将替换为 `pub-mypage.cdn.ampproject.com`。这里的 `cdn.ampproject.com` 是 Google AMP 添加的子域名。现在缓存的 URL 是 `pub-mypage.cdn.ampproject.com`。

### 内容类型

可用的内容类型是 `c`（代表 AMP HTML 文档）、`i`（代表图像）和 `r`（代表资源（例如字体））。如果内容类型与指定的不匹配，您将收到 404 错误。

### 可选的 's'

如果 `s` 存在，将从源 `https://` 获取内容；否则，它将从 `http://` 获取。

这里显示了从 `https` 和 `http` 向缓存图像发出请求的示例：

### 例子

```
https://pub-mypage-com.cdn.ampproject.org/i/s/examples/images/testimage.png
```

因此，在上面的示例中，URL 的 `i` 表示图像，`s` 表示 `https`。

### 例子

```
http://pub-mypage-com.cdn.ampproject.org/i/examples/images/testimage.png
```

因此，在上面的示例中，URL 带有 `i`（表示图像），并且没有 `s`，因此将从 `http` 中获取 URL。

对于字体缓存文件，URL 如下：

### 例子

```
https://pub-mypage-com.cdn.ampproject.org/r/s/examples/themes/lemon/fonts/Genericons.ttf
```

内容类型 `r` 用于字体等资源，`s` 用于安全 URL。

对于 HTML 文档，URL 如下：

### 例子

```
https://pub-mypage-com.cdn.ampproject.org/c/s/trends/main.html
```

URL 中的 `c` 代表 HTML 文档，后面跟着 `s` 代表 `https://`。

`Google AMP Cache` 使用 `Max-age` 等 HTTP 标头来决定内容缓存是陈旧还是新鲜，并自动发送新鲜请求并更新内容，以便下一个用户获取更新的内容。