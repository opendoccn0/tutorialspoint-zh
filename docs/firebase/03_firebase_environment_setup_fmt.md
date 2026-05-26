# Firebase - 环境设置

在本章中，我们将向您展示如何将 Firebase 添加到现有应用程序。我们需要`NodeJS`。如果您还没有下表中的链接，请检查该链接。

| 先生。 | 软件及说明 |
| :--- | :--- |
| 1 | `NodeJS 和 NPM` NodeJS 是 Firebase 开发所需的平台。查看我们的 [NodeJS 环境设置](/nodejs/nodejs_environment_setup.htm)。 |

## 第 1 步 - 创建 Firebase 帐户

[您可以在此处](https://www.firebase.com/)创建 Firebase 帐户。

## 第 2 步 - 创建 Firebase 应用程序

您可以从仪表板页面创建新应用程序。下图显示了我们创建的应用程序。我们可以点击`管理应用`按钮进入应用。

![Firebase 环境设置](img/b4e48d367f97175e49d312e41066a10a.png)

## 步骤 3a - 创建基本的 HTML/js 应用程序

您只需要创建一个文件夹来放置您的应用程序。在该文件夹中，我们将需要`index.html`和`index.js`文件。我们将把 Firebase 添加到应用程序的标题中。

### 索引.html

```html
<html>
   <head>
      <script src = "https://cdn.firebase.com/js/client/2.4.2/firebase.js"></script>
      <script type = "text/javascript" src = "index.js"></script>
   </head>

   <body>

   </body>
</html>
```

## 步骤 3b - 使用 NPM 或 Bower

如果您想使用现有应用程序，可以使用 Firebase `NPM` 或 `Bower` 软件包。从应用程序根文件夹运行以下命令之一。

```bash
npm install firebase --save
```

```bash
bower install firebase
```