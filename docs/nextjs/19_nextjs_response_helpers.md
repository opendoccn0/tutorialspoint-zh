# Next.js - 响应助手

* * *

**res**对象具有类似于express.js 的辅助方法，可以简化创建服务的开发。

以下是响应辅助方法

*   **res.status(code)** - 此方法设置响应的状态。传递的代码必须是有效的 HTTP 状态。

*   **req.json(json)** - 此方法返回 JSON 响应。传递的 json 必须是有效的 JSON 对象。

*   **req.send(body)** - 此方法发送 HTTP 响应。响应可以是字符串、对象或缓冲区。

让我们创建一个示例来演示这一点。

在此示例中，我们将更新**pages/api**目录中的user.js。

[让我们更新API 路由](/nextjs/nextjs_api_routes.htm)章节中使用的 nextjs 项目。

在pages/api目录中创建user.js文件，如下所示。

```
export default (req, res) => {
   res.status(200).json({ name: 'Robert' });
}

```

## 启动 Next.js 服务器

运行以下命令启动服务器 -。

```
npm run dev

> nextjs@1.0.0 dev D:\Node\nextjs
> next

ready - started server on http://localhost:3000
info  - Loaded env from D:\Node\nextjs\.env.local
event - compiled successfully
event - build page: /api/user
wait  - compiling...
event - compiled successfully
event - build page: /next/dist/pages/_error
wait  - compiling...
event - compiled successfully

```

## 验证输出

在浏览器中打开 http://localhost:3000/api/user，您将看到以下输出。

```
{ name: 'Robert' }

```