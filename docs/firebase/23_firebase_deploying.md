# Firebase - 部署

* * *

在本章中，我们将向您展示如何在 Firebase 服务器上托管您的应用程序。

**在开始之前，让我们向index.html** body 标记添加一些文本。在此示例中，我们将添加以下文本。

```
<h1>WELCOME TO FIREBASE TUTORIALS APP</h1>

```

## 第 1 步 - 安装 Firebase 工具

我们需要在**命令提示符**窗口中全局安装 firebase 工具。

```
npm 安装-g firebase-tools

```

## 第 2 步 - 初始化 Firebase 应用程序

**首先我们需要在命令提示符**下登录 Firebase 。

```
firebase login

```

**在命令提示符**中打开应用程序的根文件夹并运行以下命令。

```
firebase初始化

```

此命令将初始化您的应用程序。

**注意**- 如果您使用了默认配置，则会创建**公共文件夹，并且该文件夹内的****index.html**将成为您的应用程序的起点。作为解决方法，您可以将应用程序文件复制到公共文件夹中。

## 第 3 步 - 部署 Firebase 应用程序

这是本章的最后一步。**从命令提示符**运行以下命令来部署您的应用程序。

```
firebase deploy

```

执行此步骤后，控制台将记录您的应用 Firebase URL。在我们的例子中，它被称为[https://tutorialsfirebase.firebaseapp.com](https://tutorialsfirebase.firebaseapp.com/)。我们可以在浏览器中运行此链接来查看我们的应用程序。

![Firebase 部署](img/0420b9f39e7ff8b79dcb75d4d71a8d86.png)