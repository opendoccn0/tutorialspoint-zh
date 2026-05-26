# Next.js - 全球 CSS 支持

在 Next.js 中，让我们创建将应用于所有页面的全局样式。

在此示例中，我们将创建一个 `styles.css`，它将用于所有使用 `_app.js` 组件的组件。

[让我们更新CSS 支持](/nextjs/nextjs_css_support.htm)章节中使用的 nextjs 项目。

首先在根级别创建一个 `styles` 目录并添加文件 `styles.css`，如下所示：

```css
html,
body {
   padding: 0;
   margin: 0;
   line-height: 1.6;
   font-size: 18px;
   background-color: lime;
}

* {
   box-sizing: border-box;
}

a {
   color: #0070f3;
   text-decoration: none;
}

a:hover {
   text-decoration: underline;
}

img {
   max-width: 100%;
   display: block;
}
```

在 `pages` 目录下创建 `_app.js` 文件：

```javascript
import '../styles/styles.css'

export default function App({ Component, pageProps }) {
   return <Component {...pageProps} />
}
```

## 启动 Next.js 服务器

运行以下命令启动服务器：

```bash
npm run dev
```

```
> nextjs@1.0.0 dev \Node\nextjs
> next

ready - started server on http://localhost:3000
event - compiled successfully
event - build page: /
wait  - compiling...
event - compiled successfully
event - build page: /next/dist/pages/_error
wait  - compiling...
event - compiled successfully
```

## 验证输出

在浏览器中打开 `localhost:3000`，您将看到以下输出。

![风格主页](img/34aea8878c5a86a890fabed564a4aae2.png)

单击第一篇文章链接。

![设置首页样式](img/14231b40c753fbdd4374c3a39ce6daa6.png)