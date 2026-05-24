# Next.js - 部署

* * *

到目前为止，我们已经在开发模式下开发并运行了示例 NEXT.JS 应用程序，现在我们将使用以下步骤在本地进行生产就绪部署。

*   **npm run build** - 构建生产就绪、高度优化的构建。

*   **npm run start** - 启动服务器。

与开发模式相比，生产就绪构建缺少源映射和热代码重新加载，因为这些功能主要用于调试。

## 准备构建

运行以下命令来准备生产就绪构建 -。

```
npm run build

> nextjs@1.0.0 build \Node\nextjs
> next build

info  - Loaded env from \Node\nextjs\.env.local
Creating an optimized production build

Compiled successfully.

Automatically optimizing pages

Page                                                           Size     First Load JS
+ ? /                                                          2.25 kB        60.3 kB
+   /_app                                                      288 B          58.1 kB
+        /404                                                       3.25 kB   61.3 kB
+ ? /api/user
+ ? /posts/[id]                                                312 B          61.6 kB
+   + /posts/one
+   + /posts/two
+ ? /posts/env                                                 2.71 kB        60.8 kB
+ ? /posts/first                                               374 B          61.7 kB
+ First Load JS shared by all                                  58.1 kB
  + static/pages/_app.js                                       288 B
  + chunks/3458401054237127135bcd3ee8eb2a19d67af299.a1a019.js  10.5 kB
  + chunks/framework.c6faae.js                                 40 kB
  + runtime/main.60464f.js                                     6.54 kB
  + runtime/webpack.c21266.js                                  746 B
  + css/9706b5b8ed8e82c0fba0.css                               175 B

?  (Server)  server-side renders at runtime (uses getInitialProps or getServerSideProps)
          (Static)  automatically rendered as static HTML (uses no initial props)
?  (SSG)     automatically generated as static HTML + JSON (uses getStaticProps)

```

## 启动服务器

运行以下命令启动生产服务器-。

```
npm run start

> nextjs@1.0.0 start \Node\nextjs
> next start

info  - Loaded env from \Node\nextjs\.env.local
ready - started server on http://localhost:3000

```

## 验证输出

在浏览器中打开 localhost:3000/api/user，您将看到以下输出。

```
{"name":"Robert"}

```