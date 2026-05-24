# MEAN.JS - 构建静态路由节点 Express

* * *

本章演示使用**Node**和**Express**为应用程序构建路由。

在上一章中，我们创建了一个node-express应用程序。*导航到名为mean-demo 的*项目目录。使用以下命令转到目录 -

```
$ cd 平均演示

```

## 设置路线

通过使用传入请求的 URL，将路由用作映射服务。打开**server.js**文件并设置路由，如下所示 -

```
// 模块 ================================================= ==
const express = require('express');
常量应用程序 = Express();

// 设置我们的端口
常量端口= 3000；
app.get('/', (req, res) ⇒ res.send('欢迎来到Tutorialspoint！'));

//定义路线
app.get('/tproute', function (req, res) {
   res.send('这是使用 Node 和 Express 开发的应用程序的路由...');
});

// 在 http://localhost:3000 启动我们的应用程序
app.listen(port, () ⇒ console.log(`在端口 ${port} 上侦听的示例应用程序！`));

```

## 运行应用程序

接下来，使用以下命令运行应用程序 -

```
$ npm 开始

```

您将收到如下图所示的确认信息 -

![运行应用程序](img/282ea55e5d77fd9702de25009fea2393.png)

现在，转到浏览器并输入**http://localhost:3000/myroute**。您将看到如下图所示的页面 -

![节点快车](img/6b251acf90e700e6ebf25e64364d9a85.png)